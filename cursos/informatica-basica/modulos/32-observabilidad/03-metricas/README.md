# Métricas con Prometheus

## Objetivos de aprendizaje

- **3.1** Elegir el tipo de métrica: contador, medidor o histograma.
- **3.2** Controlar la cardinalidad de las etiquetas.
- **3.3** Consultar con PromQL: `rate` y `histogram_quantile`.
- **3.4** Ajustar los límites de los histogramas a la unidad medida.

## Tipos de métrica

| Tipo | Comportamiento | Ejemplo |
|---|---|---|
| **Contador** | Solo crece (o vuelve a cero al reiniciar) | Pedidos creados, errores |
| **Medidor** (*gauge*) | Sube y baja | Peticiones en curso, memoria usada |
| **Histograma** | Cuenta observaciones por intervalos (*buckets*) | Duración de las peticiones |

En el laboratorio, con el SDK de OpenTelemetry:

```python
pedidos_creados = meter.create_counter("pedidos.creados", unit="{pedido}")
duracion_cobro = meter.create_histogram("pedidos.cobro.duracion", unit="s")

pedidos_creados.add(1, {"canal": "web"})
duracion_cobro.record(segundos, {"resultado": "ok"})
```

Al exportarlas a Prometheus, los nombres se adaptan a sus convenciones: `pedidos_creados_total` (los contadores acaban en `_total`) y `pedidos_cobro_duracion_seconds_bucket`, `_sum` y `_count` (la unidad va en el nombre).

## Etiquetas y cardinalidad

Cada combinación distinta de valores de etiquetas es una **serie temporal** aparte. `resultado="ok"|"error"` crea dos series: bien. Una etiqueta con el **id del pedido** o del usuario crearía una serie por pedido: millones de series, memoria disparada y consultas lentas. La documentación de Prometheus lo advierte expresamente: no uses etiquetas con muchos valores posibles. Ese detalle va en logs y trazas.

## PromQL

Un contador por sí solo («26 pedidos desde que arrancó») dice poco. Lo útil es el **ritmo**:

```promql
sum(rate(pedidos_creados_total[1m]))
```

`rate` calcula el aumento por segundo en la ventana de 1 minuto y tiene en cuenta los reinicios. En el laboratorio dio **3,6 pedidos por segundo**.

La **tasa de error** de `pedidos`:

```promql
sum(rate(http_server_duration_milliseconds_count{exported_job="pedidos", http_status_code=~"5.."}[1m]))
/ sum(rate(http_server_duration_milliseconds_count{exported_job="pedidos"}[1m]))
```

Resultado: **0,14**, uno de cada siete. (La etiqueta es `exported_job` porque Prometheus recoge las métricas del Collector, cuyo `job` es `collector`, y conserva el original con ese nombre.)

Los **percentiles** salen del histograma:

```promql
histogram_quantile(0.99, sum by (le, resultado) (rate(pedidos_cobro_duracion_seconds_bucket[1m])))
```

## La trampa de los buckets

La primera vez, la consulta devolvió un p50 de **2,5 s** y un p99 de **4,95 s**, imposibles para cobros de entre 20 y 800 ms. La causa: los límites por defecto del SDK de Python son `0, 5, 10, 25, 50, 75, 100, 250, 500, 750, 1000…`, pensados para **milisegundos**. Medido en segundos, todo caía en el primer *bucket* (0 a 5), y `histogram_quantile` interpola dentro de él.

Con límites ajustados a segundos:

```python
duracion_cobro = meter.create_histogram(
    "pedidos.cobro.duracion", unit="s",
    explicit_bucket_boundaries_advisory=[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5],
)
```

el resultado fue un **p50 de 0,039 s** y un **p99 de 0,951 s**, coherente con el 10 % de cobros lentos. Un percentil solo es tan preciso como los *buckets* que lo rodean: ponlos donde están tus valores y tus objetivos (por ejemplo, en 0,3 s si el SLO es «menos de 300 ms»).

## Puntos clave

- Contador para lo que se acumula, medidor para lo que sube y baja, histograma para duraciones y tamaños.
- Etiquetas de pocos valores; ids de usuario o de pedido nunca como etiqueta.
- `rate` da el ritmo de un contador; `histogram_quantile`, los percentiles.
- Los límites de los buckets deben corresponder a la unidad: los de por defecto, en segundos, dieron un p99 de 4,95 s en vez de 0,95 s.

## Referencias

- Prometheus, [Metric types](https://prometheus.io/docs/concepts/metric_types/).
- Prometheus, [Metric and label naming](https://prometheus.io/docs/practices/naming/).
- Prometheus, [Histograms and summaries](https://prometheus.io/docs/practices/histograms/).
- Prometheus, [Query functions](https://prometheus.io/docs/prometheus/latest/querying/functions/).
- OpenTelemetry, [Metrics](https://opentelemetry.io/docs/concepts/signals/metrics/).
