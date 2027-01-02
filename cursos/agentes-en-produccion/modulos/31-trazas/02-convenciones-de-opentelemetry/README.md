# Las convenciones de OpenTelemetry para IA generativa

## Objetivos de aprendizaje

- **3.1.2** Aplicar las convenciones semánticas de OpenTelemetry para IA generativa y conocer su estado.

## Para qué sirven

Si tu código llama `tokens_in` a lo que otro llama `prompt_tokens`, ningún panel sirve para los dos. Las **convenciones semánticas** (*semantic conventions*) fijan nombres y significados comunes. OpenTelemetry las tiene para HTTP o bases de datos, como viste en [OpenTelemetry y el Collector](/c/informatica-basica/modulo/32-observabilidad/05-opentelemetry), y también para IA generativa, con el prefijo `gen_ai`.

## Su estado: en desarrollo

Consultado el 2027-01-02:

- **Viven en un repositorio propio**, `open-telemetry/semantic-conventions-genai`. Las páginas antiguas del sitio de OpenTelemetry ya no son la referencia.
- **Todo el documento declara el estado «Development»**, y también cada span y cada atributo `gen_ai.*`. Las excepciones son atributos generales que vienen de otras convenciones, como `error.type`, que es estable.
- **La única versión publicada es la `v0.1.0`**, del 21 de noviembre de 2026. La rama principal ya acumula cambios incompatibles para la siguiente.

Esta lección y la práctica siguen la **rama principal** en esa fecha. Dos detalles todavía no están en la `v0.1.0`: el atributo `gen_ai.agent.invocation.root` y el resultado de la herramienta dentro de un objeto con el campo `value`. Si tu instrumentación sigue la versión publicada, no los encontrarás.

No es un detalle formal. La `v0.1.0` cambió el nombre de un atributo de caché (`cache_creation` pasó a ser `cache_write`) y sustituyó el histograma `gen_ai.client.token.usage` por otros nuevos. Quien tuviera paneles con esos nombres se quedó sin datos.

## Los tres spans

| | Agente | Modelo | Herramienta |
|---|---|---|---|
| Definición en el repositorio | `gen_ai.invoke_agent.internal` | `gen_ai.client.inference` | `gen_ai.execute_tool` |
| Nombre del span | `invoke_agent Nara` | `chat <modelo>` | `execute_tool consultar_pedido` |
| `gen_ai.operation.name` | `invoke_agent` | `chat` | `execute_tool` |
| Tipo (*span kind*) | `INTERNAL` | `CLIENT` | `INTERNAL` |
| Propios de cada uno | `gen_ai.agent.name`, `gen_ai.agent.invocation.root` | `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.usage.*` | `gen_ai.tool.name`, `gen_ai.tool.type` |
| Si falla | `error.type` | `error.type` | `error.type` |

El nombre del span se forma con la operación y un dato que toma pocos valores. El número de pedido no va en el nombre: crearía un nombre distinto por pedido y no se podrían agrupar.

La convención distingue quién decide los pasos, la misma idea que en el módulo 11, «Cuándo usar un agente»: `invoke_agent` si los decide el modelo e `invoke_workflow` si los fija la aplicación.

```mermaid
flowchart LR
    subgraph COD["🧩 <b>Tu código</b>"]
        AG["🤖 <b>Agente</b><br/>invoke_agent"]
        MO["🧠 <b>Modelo</b><br/>chat"]
        HE["🔧 <b>Herramienta</b><br/>execute_tool"]
    end
    CAP["🔤 <b>Módulo de nombres</b><br/>único sitio con gen_ai.*"]
    COL["📮 <b>Collector</b><br/>procesa y reenvía"]
    ALM["🗄️ <b>Almacén de trazas</b>"]
    PAN["📊 <b>Paneles y alertas</b>"]
    AG --> CAP
    MO --> CAP
    HE --> CAP
    CAP --> COL
    COL --> ALM
    ALM --> PAN
    class AG ia
    class MO gen
    class HE accion
    class CAP decision
    class COL proceso
    class ALM,PAN dato
```

```nodos
COD:
  titulo: El código del agente
  texto: Crea los spans del agente y de sus herramientas. El del modelo puede crearlo la biblioteca cliente si está instrumentada.
AG:
  titulo: Span del agente
  texto: "Definición gen_ai.invoke_agent.internal, para agentes que se ejecutan en tu propio proceso."
MO:
  titulo: Span del modelo
  texto: "Definición gen_ai.client.inference. Es de tipo CLIENT porque llama a un servicio externo."
HE:
  titulo: Span de la herramienta
  texto: "Definición gen_ai.execute_tool. La convención anima a crearlo a mano cuando la instrumentación automática no lo cubre."
CAP:
  concepto: convenciones-semanticas
  titulo: Módulo de nombres
  texto: Un solo fichero traduce tus datos a los nombres de la convención. Si la convención cambia, se cambia aquí.
COL:
  titulo: Collector de OpenTelemetry
  texto: Recibe la telemetría, la transforma y la reenvía. También puede renombrar atributos durante una migración.
ALM:
  titulo: Almacén de trazas
  texto: Guarda los spans. Las trazas antiguas conservan los nombres con los que se grabaron.
PAN:
  titulo: Paneles y alertas
  texto: Consultan por nombre de atributo, así que un cambio de nombre los deja sin datos sin dar ningún error.
```

## Tokens: el detalle que más confunde

- `gen_ai.usage.input_tokens` **incluye** los tokens leídos de la caché. `gen_ai.usage.cache_read.input_tokens` y `gen_ai.usage.cache_write.input_tokens` son partes de ese total, no sumandos aparte. Algunos proveedores lo cuentan de otra forma: en la API de Anthropic, `input_tokens` no incluye la caché y el total es la suma de tres campos. Hay que convertirlo.
- El span del agente lleva la **suma** de sus propias llamadas al modelo, sin las de otros agentes a los que invoque.

Por eso no se puede sumar `gen_ai.usage.*` sobre todos los spans. En la práctica, los cuatro spans `chat` suman 1792 tokens de entrada y el span del agente repite esos 1792: quien sume todo obtiene 3584, el doble. Filtra por `gen_ai.operation.name` y suma solo las llamadas al modelo. Para el gasto total, la convención recomienda las métricas de tokens, a las que no afecta el muestreo.

## Lo que la convención no cubre

| Necesitas anotar | Qué usar |
|---|---|
| El modelo, los tokens, la herramienta | Atributos `gen_ai.*` |
| La versión de un agente que corre en tu proceso | `service.version`, o un atributo propio. `gen_ai.agent.version` existe, pero se quitó del span interno; está en el de agentes remotos |
| El tema de la consulta o el importe de la devolución | Un espacio de nombres tuyo, por ejemplo `alameda.tema` |
| El coste en euros | Un atributo propio o un cálculo posterior a partir de los tokens y la tarifa del día |

No inventes nombres que empiecen por `gen_ai.`: mañana la convención puede usar el mismo con otro significado.

## Cómo adoptarla sin sufrir los cambios

1. **Concentra los nombres en un solo módulo.** El agente avisa de lo que ocurre y ese módulo lo traduce. En la práctica, es la clase `Trazador`.
2. **Anota qué versión sigues.** El repositorio indica la dirección de esquema (*schema URL*) que corresponde a cada versión.
3. **Lee el registro de cambios antes de actualizar** la instrumentación y prueba las consultas de los paneles con una traza nueva.

Si tus paneles alimentan un compromiso con un cliente y no puedes permitirte un cambio de nombres, guarda además tus propias métricas, con nombres tuyos, y deja las convenciones para explorar.

## Error típico: copiar los nombres de un artículo

Un tutorial de hace un año usa nombres que ya no existen. El código funciona, los atributos se graban y nada avisa de que el panel estándar los ignora. Abre la definición del span en el repositorio, en la versión que sigues, y copia los nombres de ahí.

## Puntos clave

- Las convenciones de IA generativa están en `open-telemetry/semantic-conventions-genai` y su estado es «Development»: pueden cambiar de forma incompatible.
- Nombres de span: `invoke_agent <agente>`, `chat <modelo>` y `execute_tool <herramienta>`. Los de agente y herramienta son `INTERNAL`; el de modelo, `CLIENT`.
- `gen_ai.usage.input_tokens` incluye la caché, y el span del agente repite los tokens de sus llamadas: no sumes todos los spans.
- Concentra los nombres `gen_ai.*` en un módulo y anota la versión de la convención.
- Lo propio del negocio va en tu espacio de nombres.

## Referencias

Repositorio consultado el 2027-01-02, rama principal:

- OpenTelemetry, [Convenciones de IA generativa](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md), con el recuento de tokens, y [registro de cambios](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/CHANGELOG.md).
- Definiciones de los spans de [agente](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.invoke_agent.internal.md), [modelo](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.client.inference.md) y [herramienta](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.execute_tool.md).
- Anthropic, [Prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching), con el significado de sus campos de uso.
