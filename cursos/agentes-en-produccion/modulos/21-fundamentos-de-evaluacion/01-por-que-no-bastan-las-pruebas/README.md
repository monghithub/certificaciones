# Por qué no bastan las pruebas clásicas

## Objetivos de aprendizaje

- **2.1.1** Explicar por qué las pruebas clásicas no bastan para un sistema no determinista.

## Qué da por supuesto una prueba unitaria

Una prueba unitaria ejecuta el código una vez y compara el resultado con el esperado. Eso funciona porque se cumplen tres condiciones: la misma entrada da la misma salida, hay una sola salida correcta y un fallo significa que el código está mal. Si no has escrito pruebas hace tiempo, repasa [qué y cómo probar](/c/informatica-basica/modulo/03-pruebas/01-que-y-como-probar).

Un agente incumple las tres:

- **La salida varía.** El modelo elige cada palabra con un componente de azar. La misma petición puede llevar hoy a dos llamadas y mañana a cuatro.
- **Hay muchas respuestas válidas.** «Hecho, devolución creada» y «Ya he tramitado tu devolución» son igual de buenas.
- **Un fallo aislado dice poco.** Puede ser mala suerte o el síntoma de un problema que ocurre una vez de cada tres.

Además, los errores se arrastran. Si Nara, el agente de Tienda Alameda, lee mal el código del pedido en el primer paso, todo lo que hace después parte de un dato falso.

Bajar la temperatura a 0 reduce la variación, pero no elimina el problema. El resultado puede seguir cambiando con la versión del modelo o con el servicio que lo ejecuta, y una respuesta repetible puede ser mala cada vez.

## Qué es una evaluación

Una **evaluación** (*evaluation* o *eval*) es una prueba para un sistema de IA: se le da una entrada y se aplica una lógica de calificación a lo que produce. Anthropic usa en su guía unos términos que conviene fijar desde el principio:

| Término | Significado | En Tienda Alameda |
|---|---|---|
| **Caso** (*task*) | Entrada con un criterio de éxito | «Devolver la lámpara A-1001» y la devolución que debe existir al final |
| **Intento** (*trial*) | Una ejecución de un caso | La tercera vez que Nara resuelve ese caso |
| **Evaluador** (*grader*) | Código, modelo o persona que califica | Una función que mira la tabla de devoluciones |
| **Trayectoria** (*transcript*) | Registro completo del intento | Consultar pedido, crear devolución, responder |
| **Resultado** (*outcome*) | Estado del entorno al terminar | Hay una devolución DEV-001 en la tienda |

La diferencia de fondo está en la conclusión. Una prueba responde «pasa» o «no pasa». Una evaluación responde con una **tasa** y su incertidumbre: «acierta 42 de 50 casos».

```mermaid
flowchart LR
    C["📋 <b>Caso</b><br/>petición y criterio"] --> A["🤖 <b>Agente</b><br/>modelo y herramientas"]
    A --> I1["🔁 <b>Intento 1</b>"]
    A --> I2["🔁 <b>Intento 2</b>"]
    A --> I3["🔁 <b>Intento 3</b>"]
    I1 & I2 & I3 --> E["🔎 <b>Evaluadores</b><br/>estado, trayectoria, texto"]
    E --> T["📊 <b>Tasa</b><br/>con su incertidumbre"]
    class C dato
    class A ia
    class I1,I2,I3 proceso
    class E accion
    class T decision
```

```nodos
C:
  concepto: conjunto-de-casos
A:
  titulo: Agente completo
  texto: Se evalúa el conjunto que irá a producción, es decir, modelo, instrucciones, herramientas y bucle. Cambiar una pieza obliga a repetir la evaluación.
I1:
  titulo: Intento 1
  texto: Parte de una tienda recién creada, sin restos de otros intentos.
I2:
  titulo: Intento 2
  texto: Misma petición y mismo estado inicial. La trayectoria puede ser distinta.
I3:
  titulo: Intento 3
  texto: Repetir el caso muestra la variabilidad del agente. No equivale a tener un caso más.
E:
  titulo: Evaluadores
  texto: Un caso puede tener varios, y cada uno mira un aspecto.
  seccion: 23-evaluadores/01-evaluadores-deterministas
T:
  concepto: metrica-de-evaluacion
  seccion: 24-comparar-versiones/02-intervalos-de-confianza
```

## Un ejemplo con números

Supongamos que Nara tramita bien una devolución el 80 % de las veces. Un compañero escribe una prueba clásica, la ejecuta una vez y pasa. Tenía un 80 % de probabilidades de pasar, así que esa luz verde apenas informa.

Ahora la pone en la integración continua con cinco casos parecidos, cada uno con un 80 % de acierto. La probabilidad de que pasen los cinco a la vez es 0,8 × 0,8 × 0,8 × 0,8 × 0,8 = 0,33. Dos de cada tres ejecuciones salen en rojo **sin que nadie haya tocado nada**. Lo habitual es que el equipo acabe relanzando la prueba hasta que pase, y entonces deja de avisar también cuando hay un fallo de verdad.

La práctica del módulo lo muestra con un agente simulado: veinte intentos de un mismo caso, 18 aciertos y dos fallos sueltos en medio.

## Las pruebas clásicas siguen haciendo falta

No se trata de cambiar unas por otras. Casi todo lo que rodea al modelo es código normal y se prueba como tal.

| Qué quieres comprobar | Técnica |
|---|---|
| Que `crear_devolucion` rechaza un pedido entregado hace 31 días | Prueba unitaria de la herramienta |
| Que el bucle se detiene al llegar al máximo de pasos | Prueba unitaria con un modelo de guion |
| Que el agente entiende una petición ambigua y acaba bien | Evaluación con repeticiones |
| Que el modelo nuevo no es peor que el actual | Evaluación con los mismos casos en las dos versiones |
| Que el tono es adecuado | Evaluación con rúbrica y un juez calibrado |
| Que funciona con clientes de verdad | Seguimiento en producción, además de lo anterior |

La regla práctica: si puedes sustituir el modelo por respuestas fijas y la comprobación sigue teniendo sentido, es una prueba unitaria. Es más barata, más rápida y señala el fallo con precisión. Si al sustituir el modelo la comprobación pierde su sentido, es una evaluación.

**Cuándo no evaluar todavía:** si el agente es un experimento de una tarde y nadie depende de él, basta con revisar a mano unas cuantas conversaciones y guardar las que fallen. Serán los primeros casos del módulo 22.

## El error típico

Comparar el texto con una cadena exacta, por ejemplo `assert respuesta == "Devolución creada."`. La prueba falla con respuestas correctas y, lo que es peor, **pasa si el agente dice la frase sin haber hecho nada**. Lo que hay que mirar es el estado de la tienda. De eso trata la lección siguiente.

El segundo error es compartir estado entre intentos. Si el segundo intento encuentra la devolución que creó el primero, acierta sin trabajar. Cada intento necesita un entorno limpio.

## Puntos clave

- Una prueba unitaria supone salida repetible, respuesta única y fallo concluyente. Un agente no cumple ninguna de las tres.
- Una evaluación califica varios intentos de varios casos y da una tasa, no un aprobado.
- Un acierto suelto informa poco: un agente que acierta el 80 % pasa cuatro de cada cinco veces una prueba de un solo intento.
- Las herramientas, los validadores y los límites del bucle se siguen probando con pruebas unitarias.
- Temperatura 0 reduce la variación, pero no dice si la respuesta es buena.
- Cada intento parte de un entorno limpio.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (consultado el 2027-01-02).
- Yao y otros, [τ-bench](https://arxiv.org/abs/2406.12045): evaluación de agentes que usan herramientas y hablan con usuarios simulados.
- Documentación de Python, [`unittest`](https://docs.python.org/3/library/unittest.html).
- En «Informática Básica»: [herramientas y agentes](/c/informatica-basica/modulo/35-llm-rag-y-agentes/04-herramientas-y-agentes).
