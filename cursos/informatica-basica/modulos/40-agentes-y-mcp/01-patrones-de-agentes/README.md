# Patrones de agentes

## Objetivos de aprendizaje

- **1.1** Distinguir un flujo de trabajo de un agente.
- **1.2** Reconocer los cinco patrones de flujos de trabajo con LLM.
- **1.3** Elegir el patrón más sencillo que resuelve un problema.
- **1.4** Aplicar los principios de diseño de las herramientas de un agente.

> **Los cinco patrones de flujos de trabajo**
>
> | Patrón | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [Encadenar](#encadenar) | Una tarea que se divide en pasos fijos | Cada llamada trabaja con la salida de la anterior |
> | [Enrutar](#enrutar) | Entradas de tipos distintos | Clasificar y dirigir a un tratamiento especializado |
> | [Paralelizar](#paralelizar) | Trabajo divisible o que pide varias opiniones | Varias llamadas a la vez y se combinan los resultados |
> | [Orquestador y trabajadores](#orquestador-y-trabajadores) | No se sabe de antemano en qué subtareas se divide | Un LLM reparte el trabajo y otro lo hace |
> | [Evaluador y optimizador](#evaluador-y-optimizador) | Hay un criterio claro para mejorar | Uno genera y otro critica, en bucle |

## Flujo de trabajo o agente

Los dos combinan LLM y herramientas. La diferencia está en **quién decide el camino**:

- **Flujo de trabajo**: los pasos están fijados en el código. Predecible y fácil de probar.
- **Agente**: el LLM decide sus pasos y herramientas hasta terminar. Flexible, pero más caro y menos predecible.

La recomendación de Anthropic en *Building effective agents* es buscar la solución más sencilla posible y añadir complejidad solo cuando mejora los resultados de forma demostrable. A menudo basta una llamada con buen contexto.

## Encadenar

La tarea se parte en pasos y cada llamada procesa la salida de la anterior. Entre pasos puede ir una comprobación en código que pare la cadena si algo no cumple.

- **Cuándo**: la tarea se divide de forma limpia en subtareas fijas (redactar un esquema, comprobarlo, escribir el texto).
- **Cuándo no**: si los pasos dependen de cada caso.

## Enrutar

Se clasifica la entrada y se envía a un tratamiento especializado, con su propio *prompt*, sus herramientas o un modelo más barato.

- **Cuándo**: hay categorías distintas que conviene tratar por separado (consultas, devoluciones, soporte técnico).
- **Cuándo no**: si la clasificación no es fiable.

## Paralelizar

Varias llamadas a la vez y un programa combina los resultados. Tiene dos formas:

- **Por secciones**: subtareas independientes.
- **Por votación**: la misma tarea varias veces, para ganar confianza.

## Orquestador y trabajadores

Un LLM central divide la tarea, reparte las subtareas a otros y sintetiza los resultados. Se parece a paralelizar, pero las subtareas **no están fijadas de antemano**: las decide el orquestador según la entrada.

- **Cuándo**: no se puede predecir qué hay que hacer (por ejemplo, cambios en un número variable de ficheros).

## Evaluador y optimizador

Un LLM genera una respuesta y otro la evalúa y da comentarios, en bucle, hasta cumplir el criterio o agotar los intentos.

- **Cuándo**: hay criterios claros de evaluación y la mejora es medible.

```mermaid
flowchart LR
    Q["<b>Tarea</b>"]
    D{"<b>¿Pasos fijos?</b>"}
    W["<b>Flujo de trabajo</b><br/>encadenar, enrutar, paralelizar"]
    A["<b>Agente</b><br/>el LLM decide los pasos"]
    S["<b>Solución más sencilla</b><br/>una llamada con buen contexto"]
    Q --> S
    S -->|"no basta"| D
    D -->|"sí"| W
    D -->|"no"| A
    class Q idea
    class S foco
    class D decision
    class W proceso
    class A componente
    class S accion
```

```nodos
Q:
  titulo: La tarea
  texto: Antes de elegir un patrón, se prueba la solución más sencilla.
S:
  titulo: La solución más sencilla
  texto: Una sola llamada con buen contexto resuelve muchas tareas; solo se añade complejidad si mejora los resultados de forma medible.
D:
  titulo: ¿Se pueden fijar los pasos?
  texto: Si el camino se puede escribir en código, es un flujo de trabajo; si depende de cada caso, un agente.
W:
  concepto: flujo-de-trabajo
A:
  concepto: agente-autonomo
```

## Diseñar las herramientas

Un agente depende de la calidad de sus herramientas tanto como del modelo. Los principios de la misma guía:

- **Sencillez**: cuantas menos piezas, más fácil de depurar. Los marcos de trabajo aceleran el arranque, pero pueden ocultar el *prompt* y la respuesta reales.
- **Transparencia**: mostrar los pasos de planificación del agente.
- **Cuidar la interfaz con el agente**: documentar cada herramienta como si fuera para una persona nueva, probarlas y diseñar los argumentos para que sea difícil usarlos mal (*poka-yoke*; por ejemplo, exigir rutas absolutas).

| Situación | Qué elegir |
|---|---|
| Pasos conocidos y fijos | Encadenar |
| Entradas de varios tipos | Enrutar |
| Subtareas independientes o varias opiniones | Paralelizar |
| Subtareas impredecibles | Orquestador y trabajadores |
| Criterio claro para mejorar en bucle | Evaluador y optimizador |
| El camino depende de cada paso | Agente, con límite de pasos |

## Puntos clave

- Flujo de trabajo: el código fija los pasos. Agente: el LLM los decide.
- Cinco patrones: encadenar, enrutar, paralelizar, orquestador y trabajadores, y evaluador y optimizador.
- Empieza por la solución más sencilla y añade complejidad solo si mejora de forma medible.
- Un agente necesita límites: pasos, coste y puntos de confirmación humana.
- Las herramientas se diseñan para el agente: documentadas, probadas y difíciles de usar mal.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
