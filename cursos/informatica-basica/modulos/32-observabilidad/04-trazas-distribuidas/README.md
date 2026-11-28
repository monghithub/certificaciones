# Trazas distribuidas

## Objetivos de aprendizaje

- **4.1** Describir una traza como un árbol de spans.
- **4.2** Explicar cómo se propaga el contexto entre servicios con `traceparent`.
- **4.3** Añadir spans y atributos propios, y marcar errores.
- **4.4** Decidir cómo muestrear.

## Spans

Una **traza** es el recorrido de una petición. Se compone de **spans**: unidades de trabajo con nombre, inicio, duración, atributos, estado y un **padre**. La traza del pedido 1, consultada en la API de Jaeger (sin los spans internos de envío):

```text
pedidos: POST /pedidos/{pedido}          +0.0 ms   88.5 ms
  pedidos: validar-stock                 +1.1 ms    5.1 ms
  pedidos: POST                         +37.8 ms   48.4 ms
    pagos: POST /cobros/{pedido}        +62.8 ms   22.4 ms
```

De un vistazo: la petición tardó 88,5 ms, el cobro en `pagos` 22,4 ms, y casi 25 ms se fueron entre que `pedidos` envió la llamada y `pagos` empezó a procesarla. Esa clase de hueco es imposible de ver con logs o métricas.

## Propagación del contexto

¿Cómo sabe `pagos` que su span es hijo de uno de `pedidos`? El cliente HTTP instrumentado añade la cabecera **`traceparent`** del estándar **W3C Trace Context**, y `pagos` la lee al recibir la petición. La que recibió en el laboratorio:

```text
traceparent: 00-3ae12b4c1f6aa1a62d850bd79cfd5be3-1ad850544f8588b1-03
             │  │                                │                └ indicadores
             │  │                                └ span padre (la llamada de pedidos)
             │  └ trace_id, el mismo en los dos servicios
             └ versión
```

En los indicadores, el bit `01` significa **muestreada** y el `02` que el `trace_id` es aleatorio (nivel 2 del estándar); `03` son los dos. Si un servicio intermedio no propaga la cabecera, la traza **se rompe** en dos. Las colas de mensajes también deben llevarla, en las cabeceras del mensaje.

```mermaid
sequenceDiagram
    participant CLI as Cliente
    participant PED as pedidos
    participant PAG as pagos
    CLI->>PED: POST /pedidos/1
    Note over PED: span raíz, 88,5 ms en total
    PED->>PED: validar-stock (5,1 ms)
    PED->>PAG: POST /cobros/1 con traceparent 00-3ae1…-1ad8…-03
    Note over PAG: lee traceparent: mismo trace_id, su padre es la llamada de pedidos
    PAG-->>PED: respuesta (22,4 ms en pagos)
    PED-->>CLI: respuesta
```

```nodos
CLI:
  titulo: Cliente
  texto: Inicia la petición. Si no envía traceparent, pedidos crea una traza nueva.
PED:
  concepto: span
PAG:
  concepto: traceparent
```

## Spans y atributos propios

La instrumentación automática crea los spans de HTTP. Los pasos internos importantes se añaden a mano:

```python
with tracer.start_as_current_span("validar-stock") as span:
    span.set_attribute("pedido.id", pedido)
    ...
```

Aquí, **sí** se pueden poner identificadores (a diferencia de las etiquetas de métricas): son datos de una petición concreta.

Cuando algo falla, se marca el **estado de error**. En el pedido 14 (múltiplo de 7), los tres spans del recorrido acabaron en error, en los dos servicios:

```text
pedidos  POST /pedidos/{pedido}   ERROR  502
pedidos  POST                     ERROR  502
pagos    POST /cobros/{pedido}    ERROR  502
```

Así se buscan en Jaeger todas las trazas con errores y se ve dónde empezó el fallo.

## Muestreo

Guardar todas las trazas de un servicio con mucho tráfico es caro. El **muestreo** guarda una parte:

| Tipo | Cuándo decide | Ventaja | Inconveniente |
|---|---|---|---|
| **Head** (al empezar) | En el primer servicio, por ejemplo el 10 % | Barato; los siguientes respetan la decisión del indicador | Descarta errores y lentitudes al azar |
| **Tail** (al terminar) | En el Collector, con la traza completa | Guarda todas las trazas con error o lentas | Necesita retener las trazas en memoria hasta decidir |

Lo habitual es `ParentBased`: cada servicio respeta la decisión que llega en `traceparent`, para no guardar trazas a medias.

## Puntos clave

- Una traza es un árbol de spans con un `trace_id` común; muestra dónde se va el tiempo.
- `traceparent` (W3C) lleva el contexto entre servicios; si alguien no lo propaga, la traza se rompe.
- Añade spans y atributos para los pasos importantes, y marca el estado de error.
- El muestreo head es barato; el tail guarda lo interesante a costa de memoria en el Collector.

## Referencias

- OpenTelemetry, [Traces](https://opentelemetry.io/docs/concepts/signals/traces/).
- OpenTelemetry, [Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/).
- OpenTelemetry, [Sampling](https://opentelemetry.io/docs/concepts/sampling/).
- W3C, [Trace Context Level 2](https://www.w3.org/TR/trace-context-2/).
- Jaeger, [Documentación](https://www.jaegertracing.io/docs/latest/).
