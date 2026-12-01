# Herramientas y agentes

## Objetivos de aprendizaje

- **4.1** Explicar cómo funciona la llamada a herramientas.
- **4.2** Implementar el bucle entre el modelo y la aplicación.
- **4.3** Distinguir flujos de trabajo de agentes.
- **4.4** Conocer el Model Context Protocol.

## Llamar a herramientas

RAG da al modelo **documentos**. Para datos que cambian (el estado de un pedido) o para **actuar** (crear una incidencia), se le ofrecen **herramientas**: funciones descritas con un nombre, una explicación y un esquema JSON de parámetros.

```python
herramientas = [{"type": "function", "function": {
    "name": "consultar_pedido",
    "description": "Devuelve el estado de un pedido a partir de su código, por ejemplo A-1042",
    "parameters": {"type": "object",
                   "properties": {"codigo": {"type": "string", "description": "Código del pedido"}},
                   "required": ["codigo"]},
}}]
```

El modelo **no ejecuta nada**: responde con una **petición** estructurada de llamada. La aplicación la ejecuta y le devuelve el resultado.

## El bucle

```python
for paso in range(3):
    r = chat(mensajes, tools=herramientas)
    mensajes.append(r)
    if r.get("tool_calls"):
        for llamada in r["tool_calls"]:
            resultado = consultar_pedido(**llamada["function"]["arguments"])
            mensajes.append({"role": "tool", "tool_name": "consultar_pedido", "content": json.dumps(resultado)})
    else:
        break   # respuesta final
```

Con «¿Dónde está mi pedido A-1042? ¿Cuándo llega?», Qwen3 1.7B:

```text
paso 1: el modelo pide consultar_pedido({"codigo": "A-1042"})
        la aplicación ejecuta y devuelve {'estado': 'enviado', 'transportista': 'SEUR', 'entrega_estimada': '2026-11-21'}
paso 2: respuesta final → Tu pedido A-1042 está en estado enviado y será entregado el 21 de noviembre de 2026
        mediante el transportista SEUR.
```

El modelo extrajo el código de la pregunta, eligió la herramienta y redactó la respuesta con los datos devueltos. Lo importante: la **aplicación** decide qué herramientas existen y **controla** su ejecución (permisos, validación de argumentos, límite de pasos).

```mermaid
sequenceDiagram
    participant U as Usuario
    participant APP as Aplicación
    participant LLM as Qwen3 1.7B
    participant H as consultar_pedido
    U->>APP: ¿Dónde está mi pedido A-1042?
    APP->>LLM: mensajes + herramientas disponibles
    LLM-->>APP: pide consultar_pedido(codigo="A-1042")
    Note over APP: valida argumentos y permisos
    APP->>H: ejecuta
    H-->>APP: enviado, SEUR, entrega 2026-11-21
    APP->>LLM: resultado como mensaje role=tool
    LLM-->>APP: respuesta final
    APP-->>U: Tu pedido está enviado y llega el 21 de noviembre
```

```nodos
U:
  titulo: Usuario
  texto: Pregunta en lenguaje natural.
APP:
  concepto: agente
LLM:
  concepto: tool-calling
H:
  titulo: Herramienta
  texto: Código normal de la aplicación. El modelo solo pide llamarla y la aplicación decide si la ejecuta.
```

## Flujos de trabajo y agentes

Anthropic distingue en *Building effective agents*:

- **Flujos de trabajo**: el LLM y las herramientas se orquestan con **caminos fijados en el código** (clasificar, luego consultar, luego redactar).
- **Agentes**: el LLM **dirige dinámicamente** sus propios pasos y herramientas hasta completar la tarea.

Su recomendación es empezar por lo más sencillo que funcione: una sola llamada con buen contexto, luego un flujo de trabajo, y solo si hace falta, un agente. Los agentes son más flexibles, pero más caros, lentos e impredecibles, y sus errores se acumulan paso a paso.

## Model Context Protocol

Cada aplicación que conecta un LLM con herramientas reinventaba la integración. El **Model Context Protocol** (MCP) es un protocolo abierto para hacerlo de forma estándar: un **servidor MCP** expone herramientas, recursos y prompts, y cualquier cliente compatible (asistentes de escritorio, editores, agentes de programación) puede usarlos. Así, la base de documentos de una organización se escribe una vez como servidor MCP y la usan todos los clientes.

## Puntos clave

- Las herramientas se describen con nombre, descripción y esquema JSON; el modelo pide, la aplicación ejecuta.
- El bucle alterna llamadas al modelo y ejecuciones hasta la respuesta final, con un límite de pasos.
- Flujo de trabajo: caminos fijos en el código. Agente: el modelo decide. Empieza por lo más sencillo.
- MCP estandariza la conexión entre aplicaciones de IA y herramientas o datos.

## Referencias

- Ollama, [Tool calling](https://docs.ollama.com/capabilities/tool-calling).
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro).
