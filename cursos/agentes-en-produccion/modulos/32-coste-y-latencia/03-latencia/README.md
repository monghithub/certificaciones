# Medir y acortar la latencia

## Objetivos de aprendizaje

- **3.2.3** Analizar la latencia por percentiles y acortar el camino crítico.

## La media no la espera nadie

Diez clientes han esperado a Nara, en segundos: 6, 7, 7, 8, 8, 8, 9, 9, 10 y 48. La media es 12 segundos. Nueve de los diez esperaron menos que eso y uno, cuatro veces más. El número no describe a ninguno.

Un **percentil** dice qué valor no supera una parte de los datos. Se ordenan y se cuenta:

- **p50** (la mediana): 8 s. La mitad espera eso o menos. Es la experiencia habitual.
- **p90**: 10 s. Nueve de cada diez esperan eso o menos.
- **p95**: 48 s. Con solo diez datos ya es el máximo, lo que avisa de otra cosa: un percentil alto necesita muchos datos.

El libro de SRE de Google prefiere los percentiles a la media porque los tiempos no se reparten de forma simétrica: hay un mínimo por debajo del cual no se puede bajar y una cola larga por arriba. Un percentil alto muestra un caso malo verosímil; el p50, el caso típico.

Otras tres reglas:

- **Los percentiles no se suman ni se promedian.** El p95 de la ejecución no es la suma de los p95 de sus pasos, porque rara vez van mal todos a la vez. Y la media de los p95 de siete días no es el p95 de la semana. Calcula siempre sobre los datos originales o sobre histogramas.
- **Separa las ejecuciones fallidas.** Un error inmediato baja la media y parece una mejora.
- **Separa por tipo de tarea.** Una consulta de una vuelta y una devolución de cinco no forman una sola distribución.

## Por qué un agente tiene tanta cola

Una ejecución encadena varias llamadas. Si cada llamada al modelo tiene un 5 % de probabilidad de ser lenta, la de que al menos una de cuatro lo sea es 1 − 0,95⁴ = 18,5 %. Lo raro en una llamada es habitual en una ejecución.

A eso se añade que el número de vueltas varía. El p99 de un agente suele contener sus ejecuciones más torpes: las que se corrigen tres veces o llegan al límite de pasos. En esos casos, el problema de latencia es un problema de calidad.

## El camino crítico

El **camino crítico** es la cadena de pasos en la que cada uno espera al anterior. Su duración es la de la ejecución. Acortar algo que no está en él no cambia nada.

```mermaid
flowchart LR
    P["💬 <b>Petición</b>"] --> M1["🧠 <b>Modelo</b><br/>900 ms, pide dos datos"]
    subgraph PAR["⚡ <b>Lecturas a la vez</b>"]
        H1["📦 <b>consultar_pedido</b><br/>600 ms"]
        H2["📜 <b>buscar_politica</b><br/>200 ms, fuera del camino"]
    end
    M1 ==> H1
    M1 --> H2
    H1 ==> M2["🧠 <b>Modelo</b><br/>1100 ms, responde"]
    H2 --> M2
    M2 ==> R["✅ <b>Respuesta</b><br/>2600 ms"]
    class P dato
    class M1,M2 gen
    class H1 accion
    class H2 proceso
    class R dato
```

```nodos
P:
  titulo: Petición del cliente
  texto: El reloj empieza aquí, no cuando el modelo recibe la primera llamada.
M1:
  titulo: Primera vuelta
  texto: Pide las dos herramientas en la misma respuesta, porque ninguna necesita el resultado de la otra.
PAR:
  titulo: Herramientas en paralelo
  texto: Solo para lecturas independientes. Duran lo que dure la más lenta.
H1:
  concepto: camino-critico
  titulo: Consulta en el camino crítico
  texto: Es la más lenta de las dos, así que marca cuándo puede seguir el modelo. Aquí sí compensa optimizar.
H2:
  titulo: Consulta fuera del camino
  texto: Le sobran 400 ms. Hacerla el doble de rápida no adelanta la respuesta.
M2:
  titulo: Segunda vuelta
  texto: Espera a las dos herramientas. Lo que tarda depende sobre todo de cuántos tokens escribe.
R:
  titulo: Respuesta
  texto: 900 + 600 + 1100 = 2600 ms. En serie habrían sido 2800.
```

## Cómo acortarlo

| Medida | Qué acorta | Coste o riesgo |
|---|---|---|
| **Menos vueltas:** herramientas que devuelven lo que hará falta después | Una llamada entera al modelo | Resultados más largos |
| **Lecturas en paralelo** | De la suma al máximo | Solo si son independientes; no para escrituras que dependen una de otra |
| **Caché de prefijo** | El proceso de la entrada | Ninguno para la calidad; exige ordenar el prefijo |
| **Respuestas más cortas** | La generación, que va token a token | Pedir brevedad sin perder lo necesario |
| **Modelo más rápido** en los pasos sencillos | Cada llamada | Puede fallar más o dar más vueltas |
| **Límites de tiempo** | La cola | Hay que tener preparada una alternativa (módulo 33) |

Hacer a la vez dos lecturas es lo más fácil de ver. En la práctica, con tiempos inventados, el p50 baja de 0,89 a 0,58 segundos y el p95, de 1,84 a 1,33. Anthropic cuenta que, en su sistema de investigación, lanzar en paralelo subagentes y herramientas redujo el tiempo hasta un 90 % en consultas complejas. Es su caso, con muchas búsquedas independientes; una devolución tiene pocas.

### La latencia que se percibe

Si la respuesta se muestra mientras se genera (*streaming*), al usuario le importa el **tiempo hasta el primer token** (*time to first token*, TTFT). En un agente hay un matiz: el primer texto útil llega tras las herramientas, en la última vuelta. Un aviso honesto, como «Estoy consultando tu pedido», cubre ese hueco. La espera total no cambia, así que no lo presentes como una mejora de latencia.

## Fijar un objetivo

Un objetivo útil dice el percentil, el límite, la población y el periodo: «el 95 % de las consultas de estado de pedido terminan en menos de 8 segundos, medido cada semana». «Que Nara sea rápida» no se puede comprobar.

Elige el límite por lo que necesita el usuario y no por lo que mides hoy. Y pon al lado el objetivo de calidad: el agente más rápido es el que responde sin consultar nada.

## Error típico: optimizar lo que se sabe optimizar

El equipo conoce bien la base de datos y dedica dos semanas a bajar una consulta de 40 a 10 ms. En la traza del módulo 31, las herramientas eran 120 de 3720 ms: el cliente no nota nada. Mira primero la traza, busca los spans del camino crítico y empieza por el más largo.

## Puntos clave

- Usa p50 para lo habitual y p95 o p99 para la cola. La media no describe a nadie.
- Los percentiles no se suman ni se promedian; se recalculan sobre los datos.
- Encadenar llamadas multiplica la probabilidad de encontrar una lenta: 5 % por llamada es 18,5 % en cuatro.
- Solo acorta la espera lo que está en el camino crítico. Lo primero suele ser quitar vueltas.
- Las lecturas independientes, a la vez. Las escrituras, con cuidado.
- Un objetivo de latencia va siempre junto a uno de calidad.

## Referencias

- Google SRE Book, [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/), apartado sobre agregación y percentiles.
- Google SRE Book, [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/): separar la latencia de los aciertos y la de los errores.
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), llamadas en paralelo.
- Anthropic, [Reducing latency](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-latency) (consultado el 2027-01-02).
- En «Informática Básica»: [Medir antes de optimizar](/c/informatica-basica/modulo/18-cache-y-rendimiento/01-medir-antes-de-optimizar).
