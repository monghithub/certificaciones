# Logs estructurados

## Objetivos de aprendizaje

- **2.1** Escribir logs estructurados en JSON.
- **2.2** Correlacionar los logs con las trazas mediante el `trace_id`.
- **2.3** Elegir niveles y saber qué no registrar.

## De texto libre a campos

Un log de texto libre se lee bien, pero se filtra mal:

```text
2026-11-19 17:02:31 INFO Pedido 7 no cobrado (502)
```

¿Cómo se buscan todos los fallos del banco de la última hora, agrupados por código? Con expresiones regulares frágiles. Un **log estructurado** es un objeto con **campos**:

```json
{"nivel": "INFO", "servicio": "pedidos", "mensaje": "cobro fallido", "pedido": 7, "estado_http": 502,
 "trace_id": "bee2b1f2500d70b04171492a420d94b5", "span_id": "bd382abbef2548fe"}
```

Ahora el sistema de logs (Loki, Elasticsearch, OpenSearch…) filtra por `servicio="pedidos" and estado_http=502` y agrupa por cualquier campo. El **mensaje** es fijo («cobro fallido») y los datos variables van en **campos**, no dentro del texto.

## Correlación con las trazas

Cada línea del laboratorio lleva el `trace_id` y el `span_id` de la traza en curso, leídos del contexto de OpenTelemetry:

```python
ctx = trace.get_current_span().get_span_context()
if ctx.is_valid:
    campos["trace_id"] = format(ctx.trace_id, "032x")
    campos["span_id"] = format(ctx.span_id, "016x")
```

Lo importante: los logs de **los dos servicios** de una misma petición comparten `trace_id`:

```json
{"servicio": "pedidos", "mensaje": "pedido creado", "pedido": 1, "trace_id": "3ae12b4c1f6aa1a62d850bd79cfd5be3", ...}
{"servicio": "pagos", "mensaje": "cobro recibido", "pedido": 1, "trace_id": "3ae12b4c1f6aa1a62d850bd79cfd5be3", ...}
```

Desde una traza lenta se llega a sus logs, y desde un log de error, a la traza completa. Los SDK de OpenTelemetry también pueden enviar los logs por OTLP con ese contexto ya incluido.

## Niveles y contenido

| Nivel | Para |
|---|---|
| `ERROR` | Algo falló y requiere atención |
| `WARNING` | Algo raro que el sistema ha superado (un reintento) |
| `INFO` | Hechos de negocio relevantes: pedido creado, cobro rechazado |
| `DEBUG` | Detalle para desarrollo; normalmente desactivado en producción |

**Nunca** registres contraseñas, tokens, números de tarjeta completos ni datos personales innecesarios: los logs se copian, se guardan meses y los lee mucha gente. Enmascara (`**** 1111`) o no los incluyas.

Registrar **todo** tampoco es gratis: el volumen cuesta dinero y entierra lo importante. Para contar cosas («cuántos pedidos por minuto»), usa una **métrica**, no un log por evento.

## Puntos clave

- Mensaje fijo y datos en campos: los logs en JSON se filtran y agregan.
- Incluye `trace_id` y `span_id` para saltar entre logs y trazas, también entre servicios.
- Niveles con criterio; `DEBUG` desactivado en producción.
- Nada de secretos ni datos personales innecesarios.
- Para contar, métricas; los logs son para el detalle.

## Referencias

- OpenTelemetry, [Logs](https://opentelemetry.io/docs/concepts/signals/logs/).
- OpenTelemetry, [Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/).
