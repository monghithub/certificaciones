# Cuándo compensa un agente

## Objetivos de aprendizaje

- **1.1.2** Valorar si un agente compensa por su coste, su latencia y su riesgo.

## Un intercambio, no una mejora gratuita

Un agente añade capacidad: resuelve casos cuyo camino no se puede escribir de antemano. Esa capacidad se paga en tres monedas: más **coste**, más **latencia** (el tiempo que espera el cliente) y más **riesgo**. Anthropic lo resume así en *Building effective agents*: los sistemas con agentes suelen cambiar latencia y coste por un mejor resultado, y recomienda buscar la solución más sencilla y añadir complejidad solo cuando mejore los resultados de forma demostrable.

«Demostrable» significa medir las opciones con los mismos casos. Para eso conviene entender de dónde sale cada coste.

## Coste: el historial se vuelve a enviar

El modelo no recuerda la llamada anterior. En cada vuelta, el agente envía de nuevo las instrucciones, las definiciones de las herramientas y todo lo ocurrido. Por eso el consumo crece más deprisa que el número de pasos.

Un ejemplo con números redondos: instrucciones y herramientas ocupan 400 tokens y cada paso añade 100 al historial.

| Llamada | Tokens de entrada | Acumulado |
|---|---|---|
| 1 | 400 | 400 |
| 2 | 500 | 900 |
| 3 | 600 | 1500 |
| 4 | 700 | 2200 |

Cuatro llamadas no cuestan cuatro veces la primera (1600), sino 2200 tokens. Con precios ficticios de 1 € por millón de tokens de entrada, son 0,0022 € por consulta, o 220 € al mes con 100 000 consultas. Existen cachés que abaratan la parte repetida; se tratan en el bloque 3.

## Latencia: las llamadas van en fila

Cada decisión del agente depende del resultado anterior, así que sus llamadas se encadenan. Si cada una tarda 1,2 segundos, cuatro pasos son 4,8 segundos sin contar las herramientas. Un flujo con dos llamadas tarda la mitad y, además, casi siempre lo mismo. Importa también la variación: la media puede ser buena y que una parte de los clientes espere el triple.

## Riesgo: los errores se acumulan

Si cada decisión del modelo acierta con probabilidad *p* y todas deben salir bien, una tarea de *n* decisiones acierta con probabilidad *pⁿ*. Es una simplificación, porque un buen agente corrige algunos errores y porque los fallos no siempre son independientes, pero da el orden de magnitud:

| Decisiones seguidas | Acierto por decisión del 97 % | Acierto por decisión del 99 % |
|---|---|---|
| 1 | 97,0 % | 99,0 % |
| 3 | 91,3 % | 97,0 % |
| 6 | 83,3 % | 94,1 % |
| 10 | 73,7 % | 90,4 % |
| 20 | 54,4 % | 81,8 % |

Dos conclusiones. Acortar el camino mejora el acierto sin cambiar de modelo. Y una pequeña mejora por decisión, por ejemplo con mejores herramientas, se nota mucho en las tareas largas.

La probabilidad de fallar es solo la mitad del riesgo. La otra mitad es **qué ocurre al fallar**. Una respuesta imprecisa sobre los gastos de envío se corrige con otro mensaje. Un reembolso indebido es dinero. Por eso se valora por separado cada acción que el agente pueda hacer.

```mermaid
flowchart TD
    A{"🧭 <b>¿Basta una llamada</b><br/>con buen contexto?"}
    B{"🛤️ <b>¿Se pueden escribir</b><br/>los pasos?"}
    C{"💶 <b>¿Paga el valor</b><br/>coste y espera?"}
    D{"🧯 <b>¿Se detecta y se</b><br/>deshace un error?"}
    U["📨 <b>Llamada única</b>"]
    F["🛤️ <b>Flujo de trabajo</b>"]
    G["🤖 <b>Agente</b><br/>con límites"]
    P["🧑‍💼 <b>Persona</b><br/>decide o aprueba"]
    A -->|"sí"| U
    A -->|"no"| B
    B -->|"sí"| F
    B -->|"no"| C
    C -->|"no"| P
    C -->|"sí"| D
    D -->|"sí"| G
    D -->|"no"| P
    class A,B,C,D decision
    class U,F proceso
    class G ia
    class P accion
```

```nodos
A:
  titulo: ¿Basta una llamada?
  texto: Se comprueba con casos reales. Muchas tareas se resuelven mejorando el contexto de una sola llamada.
B:
  titulo: ¿Se pueden escribir los pasos?
  texto: Aunque haya varias rutas, si se pueden enumerar, un flujo es más barato y previsible.
C:
  titulo: ¿El valor paga el coste y la espera?
  texto: Compara lo que ahorra resolver el caso con lo que cuesta cada ejecución, incluidos los intentos fallidos.
D:
  titulo: ¿Se detecta y se deshace un error?
  texto: Si nadie se daría cuenta o no tiene arreglo, la acción no debe depender solo del modelo.
U:
  concepto: llamada-unica
F:
  concepto: flujo-de-trabajo
G:
  concepto: agente
P:
  titulo: Una persona decide o aprueba
  texto: El agente puede preparar la propuesta con los datos reunidos y dejar la decisión a alguien del equipo.
```

## Cómo decidirlo

| Señal | Apunta a |
|---|---|
| Diez conversaciones reales siguen los mismos dos o tres caminos | Flujo de trabajo |
| Cada conversación combina pasos distintos | Agente |
| Respuesta exigida en menos de un par de segundos | Llamada única o flujo corto |
| Volumen muy alto y poco valor por consulta | Llamada única, o respuesta sin modelo |
| El resultado se puede comprobar con código | Agente más viable: los errores se detectan |
| La acción es irreversible o cara | Flujo con aprobación de una persona |

En Tienda Alameda, el equipo revisa 200 conversaciones y ve que el 98 % son preguntas sobre políticas, estado de un pedido o devoluciones sencillas. Son tres rutas: se hace un flujo, y el 2 % restante pasa a una persona. Seis meses después, la tienda vende también muebles a medida y el 40 % de las consultas mezcla pedidos, garantía y envíos. Entonces sí merece la pena medir un agente. La [práctica](/c/agentes-en-produccion/modulo/11-cuando-usar-un-agente/04-practica) compara esas dos situaciones.

## Error típico

**Comparar el agente con no tener nada.** «El agente resuelve el 90 %» no dice si compensa: puede que un flujo de dos llamadas resuelva el 94 % por la cuarta parte. La comparación útil es siempre contra la alternativa más sencilla que funcione, con los mismos casos y los mismos criterios.

Otro error frecuente es contar solo los tokens. El coste de un agente incluye evaluarlo, vigilarlo y atender sus fallos. Si el equipo no puede asumir ese trabajo, un flujo más limitado es mejor opción.

## Puntos clave

- Un agente cambia coste, latencia y riesgo por capacidad para resolver casos imprevistos.
- El historial se reenvía en cada vuelta: el consumo crece más deprisa que los pasos.
- Las decisiones encadenadas multiplican sus probabilidades: con un 97 % por decisión, diez seguidas aciertan un 73,7 %.
- Acortar el camino mejora a la vez coste, espera y acierto.
- El riesgo depende de la probabilidad de fallar y de lo que cuesta deshacer el fallo.
- Compara siempre con la alternativa más sencilla, con los mismos casos.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), consultado el 2027-01-02.
- En «Informática Básica»: [Cómo funciona un LLM](/c/informatica-basica/modulo/35-llm-rag-y-agentes/01-como-funciona-un-llm).
