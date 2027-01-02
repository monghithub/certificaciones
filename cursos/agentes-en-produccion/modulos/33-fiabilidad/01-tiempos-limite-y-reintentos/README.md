# Tiempos límite y reintentos

## Objetivos de aprendizaje

- **3.3.1** Aplicar tiempos límite y reintentos con espera exponencial y variación aleatoria.

## Un agente encadena dependencias

Cada vuelta de Nara llama a un modelo externo y a una o varias herramientas, que a su vez llaman a otros servicios. Si cada llamada sale bien el 99 % de las veces, una ejecución con ocho llamadas sale bien el 0,99⁸ = 92 %. Sin protección, ocho de cada cien clientes verían un error con dependencias que parecen fiables.

Muchos de esos fallos son transitorios: el proveedor está saturado un momento, se corta una conexión. Repetir la llamada los resuelve. Hecho sin cuidado, repetir también puede tumbar el servicio.

Informática Básica explica por qué [una llamada remota puede fallar a medias](/c/informatica-basica/modulo/15-sistemas-distribuidos/01-fallos-parciales). Aquí vemos qué hace con ello un agente.

## Primero, un tiempo límite

Sin **tiempo límite** (*timeout*), una llamada colgada bloquea la ejecución y ocupa recursos. En un agente hacen falta en tres niveles:

| Nivel | Qué limita | Cómo elegirlo |
|---|---|---|
| **Llamada** | Una petición al modelo o a una herramienta | Algo por encima del p99 medido; distinto para el modelo y para una base de datos |
| **Paso** | Todos los intentos de una misma llamada | Lo que aguanta la ejecución sin perder su sentido |
| **Ejecución** | Todo el trabajo del agente | Lo que espera el cliente. Es el plazo que manda |

El plazo de la ejecución debe llegar a los niveles de abajo. Si quedan 4 segundos, no tiene sentido empezar una llamada que puede durar 30. El libro de SRE de Google lo llama **propagar el plazo** (*deadline propagation*): cada servicio recibe el tiempo que queda y no inventa el suyo.

Un tiempo límite agotado **no dice si la operación se hizo**. En una lectura da igual. En una escritura, la devolución puede existir aunque nadie haya contestado. Lo resuelve la lección 3.

## Después, reintentar lo que se puede reintentar

Hay dos clases de fallo, y en un agente cada una tiene un responsable distinto:

```mermaid
flowchart TB
    F["⚠️ <b>Falla una llamada</b>"] --> Q1{"❓ <b>¿Es transitorio?</b><br/>saturación, corte, tiempo agotado"}
    Q1 -->|"no: dato no válido,<br/>regla de negocio"| MOD["🧠 <b>Se lo devuelves al modelo</b><br/>él corrige la petición"]
    Q1 -->|"no: sin permiso,<br/>sin saldo"| PAR["🛑 <b>Paras y avisas</b><br/>repetir no lo arregla"]
    Q1 -->|"sí"| Q2{"🔁 <b>¿Se puede repetir<br/>sin duplicar?</b>"}
    Q2 -->|"no"| EST["🔍 <b>Consultas el estado</b><br/>antes de repetir"]
    Q2 -->|"sí"| Q3{"⏱️ <b>¿Quedan intentos<br/>y plazo?</b>"}
    Q3 -->|"sí"| R["⏳ <b>Esperas y repites</b><br/>exponencial con variación"]
    Q3 -->|"no"| D["🪂 <b>Servicio reducido</b>"]
    class F aviso
    class Q1,Q2,Q3 decision
    class MOD gen
    class PAR aviso
    class EST,R proceso
    class D accion
```

```nodos
F:
  titulo: Falla una llamada
  texto: Al modelo o a una herramienta. Lo primero es saber qué clase de error es, no repetir.
Q1:
  titulo: Transitorio o permanente
  texto: El código de error lo indica. Un servicio propio debería devolver códigos que distingan los dos casos.
MOD:
  titulo: Error que corrige el modelo
  texto: «No existe el pedido 1001» no se arregla repitiendo la misma llamada, pero sí con otro argumento.
PAR:
  titulo: Error que corrige una persona
  texto: Credenciales caducadas o límite de gasto alcanzado. Ni el código ni el modelo pueden resolverlo.
Q2:
  concepto: idempotencia
EST:
  titulo: Consultar antes de repetir
  texto: Si la operación no es idempotente, mira si ya se hizo. La solución de fondo es una clave de idempotencia.
Q3:
  titulo: Intentos y plazo
  texto: Dos límites distintos. El plazo de la ejecución manda sobre el número de intentos.
R:
  concepto: reintento
D:
  concepto: degradacion
```

Mezclarlos sale caro. Si el agente devuelve al modelo un «servicio saturado», el modelo gasta una vuelta entera en decidir que hay que repetir. Y si el código repite cuatro veces una petición mal formada, obtiene cuatro veces el mismo error.

## Cuánto esperar

La **espera exponencial** (*exponential backoff*) dobla la pausa en cada intento, hasta un tope. Con una base de 0,5 segundos y un tope de 8: 0,5, 1, 2, 4, 8, 8…

Falta un detalle. Si el proveedor cae y 300 ejecuciones fallan a la vez, las 300 esperan lo mismo y vuelven a la vez. La **variación aleatoria** (*jitter*) las separa: cada una espera un tiempo al azar entre cero y el máximo que le toca. En la práctica, el pico baja de 300 a 93 peticiones en la misma décima de segundo.

El libro de SRE recomienda usar siempre la espera exponencial con variación, además de:

- **Limitar los intentos** por petición.
- **Poner un presupuesto de reintentos** a todo el proceso. Si se agota, se falla sin repetir. Evita que una caída multiplique el tráfico.
- **Reintentar en un solo nivel.** Con tres reintentos en cada una de tres capas son 4 × 4 × 4 = 64 intentos sobre el servicio que ya estaba saturado.

Ese último punto pasa en los agentes sin que nadie lo escriba. El SDK de Anthropic, por ejemplo, reintenta por defecto dos veces los errores transitorios (consultado el 2027-01-02). Si tu bucle repite la llamada cuatro veces y la cola de trabajos repite la ejecución tres, son 3 × 4 × 3 = 36 llamadas posibles. Decide qué capa reintenta y apaga las demás.

Si la respuesta trae la cabecera `retry-after`, respétala: el proveedor sabe mejor que tú cuándo podrá atenderte.

## Qué política usar

| Llamada | Política |
|---|---|
| Modelo, saturado o con error interno | 2–3 reintentos con espera y variación, en una sola capa |
| Herramienta que lee | Igual, con tiempos más cortos |
| Herramienta que escribe, con clave de idempotencia | Igual, con la **misma clave** en todos los intentos |
| Herramienta que escribe, sin clave | No se repite a ciegas: se consulta si ya se hizo |
| Cualquiera, con argumentos no válidos | Sin reintento: el error vuelve al modelo |
| El modelo responde, pero con una salida que no cumple el esquema | Una o dos correcciones con el error de validación; no es un fallo de red |

## Error típico: reintentar la ejecución entera

Falla la cuarta vuelta y el trabajo se relanza desde el principio. Se pagan otra vez las tres primeras, se repiten sus escrituras y, como el modelo no es determinista, puede que siga otro camino: la primera vez pidió una devolución y la segunda, un cambio. Reintenta la llamada que falló. Si ha caído todo el proceso, reanuda desde un punto de control.

## Puntos clave

- Pon tiempos límite en la llamada, el paso y la ejecución, y pasa hacia abajo el tiempo que queda.
- Repite solo errores transitorios. Los de datos vuelven al modelo; los de permisos, a una persona.
- Espera exponencial con tope y variación aleatoria, con un máximo de intentos y un plazo total.
- Reintenta en una sola capa: los intentos de cada capa se multiplican.
- Una escritura solo se repite con la misma clave de idempotencia.
- No reintentes la ejecución entera: el modelo puede tomar otro camino.

## Referencias

- Google SRE Book, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), apartados sobre reintentos y plazos.
- Google SRE Book, [Handling Overload](https://sre.google/sre-book/handling-overload/), presupuesto de reintentos.
- Anthropic, [Errors](https://docs.anthropic.com/en/api/errors) (consultado el 2027-01-02).
- En «Informática Básica»: [Comunicación resiliente](/c/informatica-basica/modulo/14-microservicios/03-comunicacion-resiliente) y [Fallos parciales](/c/informatica-basica/modulo/15-sistemas-distribuidos/01-fallos-parciales).
