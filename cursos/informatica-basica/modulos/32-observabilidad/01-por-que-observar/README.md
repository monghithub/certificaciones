# Por qué observar

## Objetivos de aprendizaje

- **1.1** Distinguir monitorización de observabilidad.
- **1.2** Describir las tres señales: logs, métricas y trazas.
- **1.3** Elegir qué medir con las señales doradas y los métodos RED y USE.
- **1.4** Definir SLI y SLO.

Los ejemplos del tema salen de un laboratorio con dos servicios Python (`pedidos` llama a `pagos`) instrumentados con OpenTelemetry 1.45, un Collector 0.165, Jaeger 2.23 y Prometheus 3.16. `pagos` tarda 0,8 s en los pedidos múltiplos de 10 y falla con 502 en los múltiplos de 7.

## Monitorizar y observar

**Monitorizar** es vigilar lo que ya sabes que puede fallar: «avísame si la CPU pasa del 90 %». **Observar** es poder responder preguntas **nuevas** sin desplegar código: «¿por qué solo los pedidos con Bizum de clientes de Canarias tardan 3 segundos desde las 10:40?».

Con una aplicación de un solo proceso basta un depurador. Con diez servicios, colas y bases de datos, la única forma de entender un fallo es que el sistema **emita** suficiente información para reconstruir qué pasó.

## Las tres señales

| Señal | Qué es | Responde a |
|---|---|---|
| **Logs** | Eventos sueltos con su contexto | ¿Qué pasó exactamente en este pedido? |
| **Métricas** | Números agregados en el tiempo | ¿Cuántos errores por segundo? ¿Va a peor? |
| **Trazas** | El recorrido de una petición por los servicios | ¿Dónde se fueron los 900 ms de esta petición? |

Se complementan. La métrica avisa («la tasa de error es del 14 %»), la traza localiza («falla la llamada de `pedidos` a `pagos`») y el log explica («banco no disponible»). Para pasar de una a otra hace falta un **identificador común**, el `trace_id` (lección siguiente).

## Qué medir

**Las cuatro señales doradas** del libro de SRE de Google, para un servicio de cara al usuario:

- **Latencia**: cuánto tardan las peticiones, separando las correctas de las fallidas.
- **Tráfico**: cuánta demanda hay (peticiones por segundo).
- **Errores**: qué proporción falla.
- **Saturación**: cuánto de lleno está el recurso más limitado.

Dos atajos que se usan a menudo:

- **RED**, para servicios: *Rate* (tasa), *Errors* (errores) y *Duration* (duración).
- **USE**, para recursos (CPU, memoria, disco, red): *Utilization*, *Saturation* y *Errors*.

En el laboratorio, la tasa de error de `pedidos` fue **0,14**, justo 1 de cada 7, como se había programado.

## SLI y SLO

- Un **SLI** (*Service Level Indicator*) mide el servicio **tal como lo percibe el usuario**: proporción de peticiones correctas, o que responden en menos de 300 ms.
- Un **SLO** (*Service Level Objective*) es el objetivo para ese indicador: «el 99,9 % de las peticiones correctas en 30 días».

Lo que queda entre el SLO y el 100 % es el **presupuesto de error**: mientras queda, se puede arriesgar (desplegar más a menudo); si se agota, toca dedicarse a la fiabilidad. Las **alertas** deberían saltar por lo que afecta al SLO, no por cada síntoma interno: una CPU al 95 % sin usuarios afectados no merece despertar a nadie.

## Puntos clave

- Monitorizar vigila lo previsto; observar permite responder preguntas nuevas.
- Logs, métricas y trazas se complementan; el `trace_id` las une.
- Señales doradas: latencia, tráfico, errores y saturación. RED para servicios, USE para recursos.
- El SLI mide lo que percibe el usuario; el SLO fija el objetivo; el resto es presupuesto de error.
- Alerta por síntomas que afectan al usuario, no por causas internas.

## Referencias

- OpenTelemetry, [Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/).
- Google SRE, [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/).
- Google SRE, [Service level objectives](https://sre.google/sre-book/service-level-objectives/).
- Grafana, [The RED method](https://grafana.com/blog/2018/08/02/the-red-method-how-to-instrument-your-services/).
- Brendan Gregg, [The USE method](https://www.brendangregg.com/usemethod.html).
