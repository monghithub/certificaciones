# OpenTelemetry y el Collector

## Objetivos de aprendizaje

- **5.1** Describir las piezas de OpenTelemetry: API, SDK, instrumentación y OTLP.
- **5.2** Configurar el SDK en un servicio.
- **5.3** Configurar las tuberías del Collector.
- **5.4** Usar las convenciones semánticas.

## Las piezas

**OpenTelemetry** es un estándar abierto para generar y enviar trazas, métricas y logs **sin atarse a un proveedor**:

| Pieza | Qué es |
|---|---|
| **API** | Lo que usa el código para crear spans y métricas |
| **SDK** | La implementación: muestreo, lotes, exportadores |
| **Instrumentación** | Bibliotecas que crean spans y métricas de frameworks (FastAPI, httpx, JDBC…) sin tocar el código; también hay agentes «sin código» |
| **OTLP** | El protocolo para enviar la telemetría, por gRPC o HTTP |
| **Collector** | Servicio que recibe, procesa y reenvía |

Si mañana cambias Jaeger por otro sistema, solo cambia el exportador del Collector; el código de los servicios no se toca.

## El SDK en un servicio

```python
recurso = Resource.create({"service.name": servicio, "deployment.environment.name": "laboratorio"})

trazas = TracerProvider(resource=recurso)
trazas.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=f"{COLECTOR}/v1/traces")))
trace.set_tracer_provider(trazas)

lector = PeriodicExportingMetricReader(OTLPMetricExporter(endpoint=f"{COLECTOR}/v1/metrics"))
metrics.set_meter_provider(MeterProvider(resource=recurso, metric_readers=[lector]))

FastAPIInstrumentor.instrument_app(app)
HTTPXClientInstrumentor().instrument()
```

- El **recurso** identifica quién emite: `service.name` es lo que Jaeger muestra en la lista de servicios.
- `BatchSpanProcessor` envía en lotes, en segundo plano, sin frenar las peticiones.
- Las dos líneas de instrumentación crearon todos los spans HTTP y las métricas `http_server_*` del laboratorio.

## El Collector

El Collector se configura con **tuberías**: receptores → procesadores → exportadores, una por señal. La del laboratorio:

```yaml
receivers:
  otlp:
    protocols:
      http:
        endpoint: 0.0.0.0:4318
processors:
  batch: {}
exporters:
  otlp_grpc/jaeger:
    endpoint: jaeger:4317
    tls:
      insecure: true
  prometheus:
    endpoint: 0.0.0.0:8889
service:
  pipelines:
    traces:
      receivers: [otlp]
      processors: [batch]
      exporters: [otlp_grpc/jaeger]
    metrics:
      receivers: [otlp]
      processors: [batch]
      exporters: [prometheus]
```

- Las trazas van a Jaeger por OTLP.
- Las métricas se exponen en `:8889` para que Prometheus las recoja (modelo *pull*).
- Los **procesadores** son el sitio para lo que no debe ir en cada servicio: lotes, filtrar datos sensibles, añadir atributos, muestreo tail.

```mermaid
flowchart LR
    subgraph SRV["<b>Servicios</b><br/>SDK e instrumentación"]
        S1["<b>pedidos</b>"]
        S2["<b>pagos</b>"]
    end
    subgraph COL["<b>Collector</b>"]
        REC["<b>Receptor</b><br/>OTLP :4318"]
        PRO["<b>Procesador</b><br/>batch"]
        EXT["<b>Exportador</b><br/>trazas"]
        EXM["<b>Exportador</b><br/>métricas :8889"]
    end
    J[("<b>Jaeger</b>")]
    P[("<b>Prometheus</b>")]
    S1 -->|"OTLP"| REC
    S2 -->|"OTLP"| REC
    REC --> PRO
    PRO --> EXT
    PRO --> EXM
    EXT -->|"OTLP gRPC"| J
    P -->|"recoge (pull)"| EXM
    class S1,S2 servicio
    class REC,EXT,EXM componente
    class PRO proceso
    class J,P dato
    class PRO foco
```

```nodos
SRV:
  concepto: opentelemetry
S1:
  titulo: Servicio pedidos
  texto: Envía su telemetría a un sitio cercano y se olvida. No sabe si detrás hay Jaeger u otra cosa.
S2:
  titulo: Servicio pagos
  texto: Igual que pedidos. Cambiar de proveedor no obliga a tocar su código.
COL:
  concepto: collector
REC:
  titulo: Receptor
  texto: Recibe OTLP por HTTP en el puerto 4318.
PRO:
  titulo: Procesadores
  texto: El sitio para lo que no debe repetirse en cada servicio, como los lotes, el filtrado de datos sensibles, los atributos añadidos o el muestreo tail.
EXT:
  titulo: Exportador de trazas
  texto: Las envía a Jaeger por OTLP gRPC.
EXM:
  titulo: Exportador de métricas
  texto: Las expone en el puerto 8889 para que Prometheus las recoja.
J:
  titulo: Jaeger
  texto: Almacena y muestra las trazas.
P:
  titulo: Prometheus
  texto: Recoge las métricas con su modelo pull.
```

Ventajas de poner un Collector en medio: los servicios envían a un sitio cercano y se olvidan, los reintentos y el almacenamiento temporal los hace el Collector, y cambiar de destino es cambiar su configuración.

## Convenciones semánticas

Las **convenciones semánticas** fijan los nombres de atributos y métricas comunes (`service.name`, `http.request.method`, `http.response.status_code`, `http.server.request.duration`), para que cualquier herramienta los entienda igual. Para lo propio, usa un espacio de nombres (`pedido.id`, `pedidos.creados`).

Ojo: las instrumentaciones se van actualizando. La de FastAPI 0.66b2 del laboratorio todavía emitía las métricas con los nombres antiguos (`http_server_duration_milliseconds` y la etiqueta `http_status_code`). Comprueba los nombres reales antes de escribir consultas y paneles.

## Puntos clave

- OpenTelemetry separa API, SDK, instrumentación, protocolo (OTLP) y Collector, sin atarse a un proveedor.
- El recurso (`service.name`) identifica al emisor; la instrumentación automática cubre HTTP y bases de datos.
- El Collector encadena receptores, procesadores y exportadores por señal.
- Las convenciones semánticas unifican nombres, pero comprueba los que emite tu versión.

## Referencias

- OpenTelemetry, [Signals](https://opentelemetry.io/docs/concepts/signals/) y [OTLP](https://opentelemetry.io/docs/specs/otlp/).
- OpenTelemetry, [Python](https://opentelemetry.io/docs/languages/python/) y [Zero-code instrumentation](https://opentelemetry.io/docs/concepts/instrumentation/zero-code/).
- OpenTelemetry, [Collector](https://opentelemetry.io/docs/collector/) y [Configuration](https://opentelemetry.io/docs/collector/configuration/).
- OpenTelemetry, [Semantic conventions](https://opentelemetry.io/docs/concepts/semantic-conventions/).
