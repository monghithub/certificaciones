# El coste por tarea resuelta

## Objetivos de aprendizaje

- **3.2.1** Calcular el coste de una ejecución y el coste por tarea resuelta.

## El coste de una ejecución

Los proveedores de modelos suelen cobrar por **token**, con un precio para la entrada y otro, mayor, para la salida. Un agente llama al modelo varias veces por petición, así que el coste de una ejecución es la suma de todas sus vueltas:

```text
coste = Σ (tokens de entrada × precio de entrada + tokens de salida × precio de salida)
```

**Ejemplo resuelto.** Todos los precios de este módulo son **inventados**. El modelo «grande» cuesta 4 € por millón de tokens de entrada y 20 € por millón de salida. Nara tramita una devolución en cuatro vueltas. En cada una genera 120 tokens, y su respuesta y el resultado de la herramienta añaden 370 al historial:

| Vuelta | Entrada | Salida |
|---|---|---|
| 1 | 3100 | 120 |
| 2 | 3470 | 120 |
| 3 | 3840 | 120 |
| 4 | 4210 | 120 |
| **Total** | **14 620** | **480** |

- Entrada: 14 620 × 4 / 1 000 000 = 0,0585 €
- Salida: 480 × 20 / 1 000 000 = 0,0096 €
- **Total: 0,0681 €**

El 86 % del gasto es entrada, aunque el token de salida cuesta cinco veces más. El motivo es que cada vuelta reenvía el prefijo (herramientas e instrucciones) y todo el historial. En un agente, **lo caro suele ser releer, no escribir**.

## Por qué no basta

Supón que un modelo cuesta 0,007 € por ejecución y otro 0,026 €. El primero parece casi cuatro veces más barato. Falta una pregunta: ¿cuántas tareas resuelve cada uno?

Una ejecución que falla no sale gratis. Se ha pagado el modelo y, además, alguien tiene que hacer el trabajo: un cliente que vuelve a escribir, una persona que atiende el caso o, peor, una devolución mal hecha que hay que deshacer.

El **coste por tarea resuelta** lo tiene en cuenta:

```text
coste por tarea resuelta = (gasto en modelos + coste de atender los fallos) / tareas resueltas
```

El primer término sale de las trazas. El segundo lo pone el negocio: en Tienda Alameda suponemos que atender a mano un caso cuesta 3 €. El divisor necesita un evaluador que diga qué se resolvió, como los del bloque de Evaluación.

```mermaid
flowchart LR
    subgraph GAS["💶 <b>Lo que se paga</b>"]
        M["🧠 <b>Modelo</b><br/>tokens × precio"]
        F["🙋 <b>Fallos</b><br/>casos × coste de atenderlos"]
    end
    EV["⚖️ <b>Evaluador</b><br/>¿quedó resuelta?"]
    R["✅ <b>Tareas resueltas</b>"]
    C["🎯 <b>Coste por<br/>tarea resuelta</b>"]
    EV --> R
    EV -->|"no resueltas"| F
    M --> C
    F --> C
    R -->|"divide"| C
    class M gen
    class F aviso
    class EV decision
    class R accion
    class C dato
```

```nodos
GAS:
  titulo: El numerador
  texto: Suma lo que cobra el proveedor del modelo y lo que cuesta resolver de otra forma lo que el agente no resolvió.
M:
  titulo: Gasto en modelos
  texto: Incluye todas las ejecuciones, también las fallidas, los reintentos y las llamadas del enrutador o del modelo juez.
F:
  titulo: Coste de los fallos
  texto: Lo estima el negocio. Aunque sea aproximado, es mejor que suponer que es cero.
EV:
  concepto: evaluacion
R:
  titulo: Tareas resueltas
  texto: Según el criterio de éxito del agente, no según si la ejecución terminó sin errores.
C:
  concepto: coste-por-tarea
```

## El modelo barato que sale caro

La práctica simula 2000 tareas con dos modelos inventados, ambos con caché. El pequeño cuesta cinco veces menos por token, pero da más rodeos y falla más en las tareas difíciles:

| | Grande | Pequeño |
|---|---|---|
| Coste por ejecución | 0,0262 € | 0,0067 € |
| Tareas resueltas | 95,5 % | 84,9 % |
| Modelo, por tarea resuelta | 0,0274 € | 0,0079 € |
| **Total, por tarea resuelta** | **0,167 €** | **0,544 €** |

Con el coste de los fallos, el pequeño sale más de tres veces más caro. Los 2000 casos ahorran 39 € de modelo y añaden 214 casos que atiende una persona, a 3 € cada uno: 642 €.

Fíjate en la tercera fila: si solo divides el gasto de modelo entre las tareas resueltas, el pequeño sigue ganando. Lo que decide es **cuánto cuesta un fallo**. Hay un segundo camino por el que un modelo barato sale caro, y es que necesite muchas más vueltas: la diferencia de precio por token se la come el número de tokens.

## Qué métrica usar

| Quieres… | Usa |
|---|---|
| Prever la factura del mes | Coste por ejecución × ejecuciones previstas |
| Comparar dos modelos o versiones | Coste por tarea resuelta, con el coste del fallo |
| Encontrar qué tema se lleva el gasto | Coste por tarea, separado por categoría |
| Cortar una ejecución descontrolada | Un presupuesto de tokens por ejecución, que es un límite y no una métrica |
| Decidir si merece la pena el agente | Coste por tarea resuelta frente al de la alternativa actual |

## Anotarlo bien

- **Calcula el coste a partir de los tokens de cada span de modelo** y una tabla de precios con fecha de vigencia. Si guardas solo los euros, no podrás recalcular cuando cambie la tarifa.
- **Separa entrada normal, entrada de la caché y salida.** Tienen precios distintos.
- **Etiqueta** por versión del agente, modelo y tema, para poder repartir el gasto. Informática Básica trata el reparto de costes en [Asignar y medir](/c/informatica-basica/modulo/38-finops/02-asignar-y-medir).
- **Mira también la cola.** La media esconde las pocas ejecuciones que entran en bucle y gastan veinte veces más.

## Error típico: celebrar la bajada de la factura

Se cambia a un modelo más barato, la factura del proveedor baja un 70 % y el equipo lo anuncia. Un mes después, atención al cliente pide refuerzos. El ahorro y el coste estaban en presupuestos distintos y nadie los miró juntos. Antes de un cambio así, fija qué tasa de resolución no se puede perder y calcula el coste completo con tus casos de evaluación.

## Puntos clave

- El coste de una ejecución suma todas las vueltas. En un agente, la mayor parte suele ser entrada releída.
- El coste por tarea resuelta divide el gasto, incluidos los fallos, entre lo que se resolvió bien.
- Un modelo más barato por token puede salir más caro si falla más o si necesita más vueltas.
- Lo que decide la comparación es cuánto cuesta un fallo. Estímalo aunque sea a ojo; no lo dejes en cero.
- Guarda tokens y no solo euros, separados por tipo, versión y tema.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): los agentes cambian coste y latencia por mejor resultado, y hay que valorar si compensa.
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), sobre la diferencia entre lo que dice el agente y el resultado.
- OpenTelemetry, [Cómo agregar el uso de tokens](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md#how-to-aggregate-token-usage) (en desarrollo; consultado el 2027-01-02).
- En «Informática Básica»: [FinOps: asignar y medir](/c/informatica-basica/modulo/38-finops/02-asignar-y-medir).
