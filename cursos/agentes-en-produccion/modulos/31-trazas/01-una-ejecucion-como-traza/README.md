# Una ejecución como traza

## Objetivos de aprendizaje

- **3.1.1** Modelar una ejecución como una traza con spans de agente, modelo y herramienta.

## Qué pregunta responde

Un cliente se queja: Nara tardó mucho y le creó una devolución que no había pedido. El registro dice «200 OK, 11 segundos». No basta. Hay que saber qué leyó el modelo, qué herramientas pidió, en qué orden y qué recibió de cada una.

Una **traza** (*trace*) guarda ese recorrido como un árbol de **spans**: unidades de trabajo con nombre, inicio, fin, atributos, estado y un padre. El módulo de observabilidad de Informática Básica explica [cómo funcionan las trazas](/c/informatica-basica/modulo/32-observabilidad/04-trazas-distribuidas) entre servicios. Aquí nos centramos en lo que cambia con un agente.

Cambian tres cosas:

- **El camino no está en el código.** En un servicio clásico, el código dice qué pasos hay. En un agente los decide el modelo, y dos ejecuciones con la misma petición pueden seguir caminos distintos. La traza es el único sitio donde queda escrito cuál siguió esta.
- **Un fallo no siempre es un error.** La respuesta puede ser correcta para HTTP y falsa para el cliente. El span termina bien y, aun así, la ejecución está mal.
- **El consumo es un dato de primer orden.** Cada llamada al modelo gasta tokens, y el gasto crece con el historial.

Anthropic cuenta, sobre su sistema de investigación con varios agentes, que no conseguían explicar por qué los agentes «no encontraban información obvia» hasta que añadieron trazas completas en producción.

## Los tres tipos de span

| Span | Qué cubre | Qué conviene anotar |
|---|---|---|
| **Agente** | Toda la ejecución, desde que llega la petición hasta la respuesta final | Nombre del agente, conversación, tokens totales, motivo de parada |
| **Modelo** | Una llamada al modelo: una vuelta del bucle | Modelo, tokens de entrada y de salida, tokens leídos de la caché |
| **Herramienta** | Una ejecución de una herramienta | Nombre, si falló y, con cuidado, argumentos y resultado |

El span del agente es el padre, y los demás cuelgan de él en el orden en que ocurrieron. Si Nara llamara a otro agente, el span de ese segundo agente colgaría del paso que lo invocó, con sus propias llamadas debajo.

```mermaid
flowchart TB
    T["🧵 <b>Traza</b><br/>una petición"] --> A["🤖 <b>Agente Nara</b><br/>3720 ms, 1792 tokens"]
    A --> M1["🧠 <b>Modelo</b><br/>pide el pedido «1001»"]
    A --> H1["⚠️ <b>consultar_pedido</b><br/>error: no existe"]
    A --> M2["🧠 <b>Modelo</b><br/>se corrige: «A-1001»"]
    A --> H2["🔧 <b>consultar_pedido</b><br/>entregado hace 5 días"]
    A --> M3["🧠 <b>Modelo</b><br/>pide la devolución"]
    A --> H3["🔧 <b>crear_devolucion</b><br/>DEV-001"]
    A --> M4["🧠 <b>Modelo</b><br/>respuesta final"]
    class T dato
    class A ia
    class M1,M2,M3,M4 gen
    class H1 aviso
    class H2,H3 accion
```

```nodos
T:
  concepto: traza
A:
  titulo: Span del agente
  texto: Cubre toda la ejecución. Su duración es lo que espera el cliente y sus tokens son la suma de sus llamadas al modelo.
M1:
  titulo: Primera llamada al modelo
  texto: El modelo copia el código tal como lo escribió el cliente, sin la letra y el guion.
H1:
  titulo: Herramienta con error
  texto: El span se marca con error.type. La ejecución continúa, porque el error vuelve al modelo como un dato.
M2:
  titulo: Segunda llamada al modelo
  texto: Lee el mensaje de error y repite la consulta con el formato correcto. Este rodeo cuesta una vuelta más.
H2:
  titulo: Herramienta correcta
  texto: Devuelve el estado del pedido y los días desde la entrega.
M3:
  titulo: Tercera llamada al modelo
  texto: Con los datos del pedido decide crear la devolución.
H3:
  titulo: Herramienta que escribe
  texto: Es el paso con efecto fuera del agente. En una queja, es el primer span que hay que mirar.
M4:
  titulo: Última llamada al modelo
  texto: No pide herramientas. El texto que devuelve es la respuesta al cliente.
```

## Leer una traza

Esta es la ejecución del diagrama, sacada de la práctica de este módulo (modelo y tiempos simulados):

- El agente tarda 3720 ms. Las cuatro llamadas al modelo suman 4 × 900 = 3600 ms, el 97 %. Las tres herramientas suman 3 × 40 = 120 ms. Hacer más rápida la base de datos de pedidos no se notaría; quitar una vuelta del bucle, sí.
- Los tokens de entrada suben en cada vuelta: 326, 392, 484 y 590. El historial se reenvía entero, así que los pasos del final son los más caros.
- La primera consulta falló. El cliente no lo vio, pero el error costó una vuelta: 940 ms y 392 tokens de entrada. Si aparece en muchas trazas, conviene que la herramienta admita el código sin guion o que su descripción muestre el formato.

Este último punto es propio de los agentes: **los errores que el agente corrige solo no llegan a ninguna alarma**, pero se pagan en coste y latencia.

## Dónde mirar según la pregunta

| Pregunta | Dónde se mira |
|---|---|
| ¿Por qué hizo esto? | El orden de los spans de herramienta y lo que había recibido el modelo justo antes |
| ¿Por qué tardó tanto? | Los spans más largos y los huecos entre spans |
| ¿Por qué costó tanto? | Los tokens de entrada de cada span de modelo y el número de vueltas |
| ¿Cuántas ejecuciones fallan hoy? | En una métrica, no en las trazas: si se muestrean, el recuento sale mal |
| ¿Está bien la respuesta? | En un evaluador; la traza aporta la evidencia, no el veredicto |

## Conversaciones y esperas

Una conversación tiene varias peticiones. Una traza por petición, con el identificador de la conversación como atributo en todos los spans, mantiene las trazas pequeñas y permite reunirlas con un filtro.

Cuando una devolución espera la aprobación de una persona, mantener el span abierto durante horas da duraciones sin sentido. En ese caso, termina la traza al pedir la aprobación y empieza otra al recibirla, unidas con un enlace entre spans (*span link*), que OpenTelemetry define para asociar spans que no son padre e hijo.

## Error típico: trazar solo la petición HTTP

La instrumentación automática de un servidor crea un span por petición y otro por cada llamada al proveedor del modelo. Parece suficiente, pero no dice qué herramienta se pidió ni a qué vuelta del bucle pertenece cada llamada. El span del agente y los de sus herramientas hay que crearlos en el código del agente, o usar una instrumentación que conozca tu biblioteca de agentes.

## Puntos clave

- Una traza guarda el camino que siguió una ejecución concreta. En un agente ese camino lo decide el modelo y no se puede leer en el código.
- Hay tres tipos de span: agente (la ejecución), modelo (cada vuelta) y herramienta (cada acción).
- Los errores que el agente corrige solo se ven en la traza y en la factura, no en las alarmas.
- Para tendencias y recuentos, usa métricas; para explicar un caso, trazas.
- Una traza por petición y un identificador de conversación común. Para esperas largas, trazas separadas y enlazadas.

## Referencias

- OpenTelemetry, [Traces](https://opentelemetry.io/docs/concepts/signals/traces/), con la definición de span y de enlace entre spans.
- OpenTelemetry, [Ejemplos de llamadas de agentes](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/non-normative/examples-agent-calls.md) (en desarrollo; consultado el 2027-01-02).
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), sección sobre fiabilidad en producción.
- En «Informática Básica»: [Trazas distribuidas](/c/informatica-basica/modulo/32-observabilidad/04-trazas-distribuidas) y [Métricas](/c/informatica-basica/modulo/32-observabilidad/03-metricas).
