# Llamada única, flujo de trabajo o agente

## Objetivos de aprendizaje

- **1.1.1** Distinguir una llamada única, un flujo de trabajo y un agente por quién decide los pasos.

## La pregunta que los separa

Un cliente de Tienda Alameda escribe: «¿Puedo devolver la cafetera del pedido A-1003?». Para contestar hay que mirar el pedido, leer la política de devoluciones y comparar los días transcurridos con el plazo. Un modelo de lenguaje puede participar de tres maneras. Lo que cambia entre ellas no es el modelo ni las herramientas, sino **quién decide qué se hace a continuación**.

- **Llamada única** (*single call*): el código prepara el contexto, llama una vez al modelo y usa su respuesta. No hay pasos que decidir.
- **Flujo de trabajo** (*workflow*): hay varios pasos, y su orden está escrito en el código. El modelo resuelve partes concretas, como clasificar o redactar, y el programa sabe siempre qué toca después.
- **Agente** (*agent*): el modelo elige el siguiente paso en cada vuelta, a la vista de lo que ha obtenido, y también decide cuándo ha terminado. El código pone las herramientas y los límites.

La distinción entre flujo y agente es la que propone Anthropic en *Building effective agents*: en el flujo, el modelo y las herramientas siguen caminos predefinidos en el código; en el agente, el modelo dirige su propio proceso. Los patrones básicos están en [Patrones de agentes](/c/informatica-basica/modulo/40-agentes-y-mcp/01-patrones-de-agentes), de Informática Básica. Aquí interesa qué supone cada opción para quien la opera.

```mermaid
flowchart LR
    Q["💬 <b>Consulta</b><br/>¿puedo devolver A-1003?"]
    subgraph U["📨 <b>Llamada única</b>"]
        U1["✨ <b>Modelo</b><br/>responde con lo que recibe"]
    end
    subgraph F["🛤️ <b>Flujo</b>: decide el código"]
        F1["✨ <b>Clasificar</b>"] --> F2["🔎 <b>Consultar</b><br/>pedido y política"] --> F3["✨ <b>Redactar</b>"]
    end
    subgraph A["🤖 <b>Agente</b>: decide el modelo"]
        A1["✨ <b>Elegir paso</b>"] --> A2["🔧 <b>Herramienta</b>"] --> A1
    end
    Q --> U1
    Q --> F1
    Q --> A1
    class Q dato
    class U1,F1,F3,A1 gen
    class F2 proceso
    class A2 accion
    class U,F,A ia
```

```nodos
Q:
  titulo: La consulta
  texto: La misma petición se puede resolver de tres formas. Cambia quién decide los pasos.
U:
  concepto: llamada-unica
U1:
  titulo: El modelo responde
  texto: Solo dispone de lo que el código haya puesto en el contexto. Si falta el pedido, no puede ir a buscarlo.
F:
  concepto: flujo-de-trabajo
F1:
  titulo: Clasificar
  texto: El modelo asigna un tipo a la consulta. Es una decisión acotada, con una lista cerrada de respuestas.
F2:
  titulo: Consultar
  texto: Código normal. Para una devolución, lee siempre el pedido y la política, en ese orden.
F3:
  titulo: Redactar
  texto: El modelo escribe la respuesta a partir de los datos que ha reunido el código.
A:
  concepto: agente
A1:
  titulo: Elegir el siguiente paso
  texto: El modelo pide una herramienta o da la tarea por terminada. Se repite hasta una condición de parada.
  seccion: 12-bucle-del-agente/01-el-bucle#las-cuatro-fases-de-cada-vuelta
A2:
  concepto: herramienta
```

## La misma consulta, de tres maneras

**Con una llamada única**, el código mete las políticas en las instrucciones y envía la pregunta. Nara puede explicar que el plazo es de 30 días, pero no sabe cuándo se entregó la cafetera. Sirve para dudas generales. Para esta pregunta no basta, salvo que el código añada antes los datos del pedido.

**Con un flujo**, el código clasifica el mensaje como «devolución», extrae el código, consulta el pedido, lee la política y pide al modelo que redacte. La consulta de la política no se puede olvidar, porque es una línea del programa.

**Con un agente**, Nara recibe las herramientas y decide. Lo normal es que consulte el pedido y después la política, pero también puede saltarse la segunda consulta. En la [práctica del módulo 12](/c/agentes-en-produccion/modulo/12-bucle-del-agente/04-practica) verás a un modelo real hacer exactamente eso. A cambio, si el cliente añade «y si no, ¿me cubre la garantía?», el agente puede consultar otra política sin que nadie haya programado ese camino.

## Qué cambia al operarlo

| | Llamada única | Flujo de trabajo | Agente |
|---|---|---|---|
| Quién decide los pasos | No hay | El código | El modelo |
| Número de llamadas | Una | Conocido de antemano | Variable; hay que limitarlo |
| Cómo se prueba | Entrada y salida | Cada paso por separado | El resultado y el camino seguido |
| Cuando falla | Se revisa el contexto | Se sabe en qué paso | Hay que reconstruir la trayectoria |
| Caso no previsto | Responde sin datos | No tiene ruta | Puede encontrar un camino |

La columna del agente explica el resto del curso. Como el camino varía, hacen falta límites (módulo 12), evaluaciones de la trayectoria (bloque 2), trazas (bloque 3) y permisos (bloque 4). Una llamada única necesita mucho menos.

## Cómo elegir

Empieza por la primera fila que describa tu caso:

| Situación | Opción |
|---|---|
| Todo lo necesario cabe en el contexto y lo puede reunir el código | Llamada única |
| Los pasos se pueden escribir de antemano, aunque haya varias rutas | Flujo de trabajo |
| No se puede prever cuántos pasos ni cuáles, y cada resultado cambia el siguiente | Agente |
| La mayoría de casos tiene ruta fija y unos pocos no | Flujo, con un agente o una persona para el resto |

Las categorías se combinan. Un flujo puede llamar a un agente en uno de sus pasos, y un agente puede disponer de una herramienta que por dentro es un flujo. La pregunta se hace **por cada decisión**, no una vez para todo el sistema: que Nara elija libremente qué política consultar no obliga a que también decida si aprueba un reembolso.

## Error típico

**Llamar agente a todo lo que usa un modelo con herramientas.** Si el código siempre consulta el pedido y luego redacta, es un flujo, aunque el modelo participe dos veces. Importa porque lleva a montar controles que no hacen falta o, al revés, a tratar como previsible algo que no lo es.

El error contrario también existe: escribir unas instrucciones con veinte pasos obligatorios («primero consulta…, después comprueba…, nunca…») para que un agente se comporte como un flujo. Si el orden es fijo, no se lo pidas al modelo: **prográmalo**, y deja al modelo las partes que requieren interpretar lenguaje.

## Puntos clave

- Lo que separa las tres opciones es quién decide el siguiente paso: nadie, el código o el modelo.
- En una llamada única, el modelo solo cuenta con lo que el código haya puesto en el contexto.
- Un flujo no puede olvidar un paso programado, pero tampoco resuelve un caso sin ruta.
- Un agente se adapta a lo imprevisto a cambio de un número variable de llamadas y de un camino que hay que vigilar.
- La decisión se toma para cada parte del sistema; las tres formas se combinan.
- Si el orden es fijo, prográmalo en lugar de pedirlo en las instrucciones.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), publicado en diciembre de 2024 y consultado el 2027-01-02. La propia página avisa de que parte de las herramientas que describe ha cambiado desde entonces.
- En «Informática Básica»: [Patrones de agentes](/c/informatica-basica/modulo/40-agentes-y-mcp/01-patrones-de-agentes) y [Herramientas y agentes](/c/informatica-basica/modulo/35-llm-rag-y-agentes/04-herramientas-y-agentes).
