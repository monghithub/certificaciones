# Arquitectura de MCP

## Objetivos de aprendizaje

- **2.1** Identificar anfitrión, cliente y servidor MCP.
- **2.2** Distinguir la capa de datos de la capa de transporte.
- **2.3** Explicar cómo se acuerda la versión en un protocolo sin estado.
- **2.4** Reconocer qué cambió entre las revisiones 2025-11-25 y 2026-07-28.

> Esta lección describe la revisión **2026-07-28** de la especificación, consultada el 2026-11-28. Las revisiones de MCP se identifican por su fecha.

## Anfitrión, cliente y servidor

- **Anfitrión** (*host*): la aplicación de IA (un asistente, un editor, un agente de programación) que coordina uno o varios clientes.
- **Cliente**: el componente que mantiene la conexión con **un** servidor. El anfitrión crea un cliente por servidor.
- **Servidor**: un programa que da contexto y capacidades. Puede ser local o remoto.

```mermaid
flowchart LR
    subgraph H["<b>Anfitrión</b><br/>aplicación de IA"]
        M["<b>LLM</b>"]
        C1["<b>Cliente 1</b>"]
        C2["<b>Cliente 2</b>"]
    end
    S1["<b>Servidor local</b><br/>ficheros"]
    S2["<b>Servidor remoto</b><br/>incidencias"]
    M --> C1
    M --> C2
    C1 -->|"stdio"| S1
    C2 -->|"Streamable HTTP"| S2
    class H capa
    class M idea
    class C1,C2 componente
    class S1,S2 servicio
    class C1,C2 foco
```

```nodos
H:
  concepto: anfitrion-mcp
M:
  titulo: El modelo
  texto: Decide qué herramienta pedir. No habla con los servidores directamente; lo hace el anfitrión a través de sus clientes.
C1:
  concepto: cliente-mcp
C2:
  concepto: cliente-mcp
S1:
  titulo: Servidor local
  texto: El cliente lo arranca como subproceso y habla con él por la entrada y la salida estándar.
S2:
  titulo: Servidor remoto
  texto: Se usa por HTTP, normalmente con autorización OAuth.
```

## Dos capas

| Capa | Qué define |
|---|---|
| **De datos** (interior) | Los mensajes **JSON-RPC 2.0**: descubrimiento, herramientas, recursos, *prompts*, funciones del cliente y avisos |
| **De transporte** (exterior) | Cómo viajan los mensajes: conexión, separación de mensajes y autorización. Hay dos: **stdio** y **Streamable HTTP** |

Separarlas permite que un mismo servidor funcione en local o en remoto sin cambiar sus mensajes.

## Versión sin saludo inicial

Hasta la revisión 2025-11-25, cliente y servidor empezaban con un saludo (`initialize`) que negociaba versión y capacidades para toda la sesión. La revisión **2026-07-28 elimina ese saludo**: el protocolo es **sin estado** y cada petición se basta a sí misma.

- Cada petición declara en `_meta` su versión del protocolo y las capacidades del cliente.
- Si el servidor no admite la versión, responde con `UnsupportedProtocolVersionError` e indica las que admite; el cliente reintenta con una común.
- El servidor **no debe deducir** capacidades de peticiones anteriores.
- El método `server/discover`, obligatorio en los servidores, permite al cliente preguntar qué ofrecen.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: server/discover (opcional)
    S-->>C: versiones y capacidades
    C->>S: tools/list, con versión y capacidades en _meta
    S-->>C: herramientas
    C->>S: tools/call, con versión y capacidades en _meta
    S-->>C: resultado
    Note over C,S: sin sesión: cada petición se basta a sí misma
```

```nodos
C:
  concepto: cliente-mcp
S:
  concepto: servidor-mcp
```

¿Por qué importa? Un servidor sin estado se puede repartir entre varias réplicas detrás de un balanceador sin fijar cada cliente a una de ellas.

## Qué cambió en 2026-07-28

| Antes (2025-11-25) | Ahora (2026-07-28) |
|---|---|
| Saludo `initialize` | Versión y capacidades en cada petición |
| Sesiones con `Mcp-Session-Id` | Sin sesiones |
| El servidor llama al cliente (*sampling*, *elicitation*, *roots*) | El servidor devuelve un resultado `input_required` y el cliente responde al reintentar |
| *Roots*, *sampling* y *logging* activos | **Obsoletos** |
| Registro dinámico de clientes recomendado | **Obsoleto**; se prefieren los documentos de metadatos de cliente |

Conviven las dos épocas: clientes y servidores pueden admitir ambas y detectar cuál usar.

## Puntos clave

- El anfitrión coordina clientes; cada cliente habla con un servidor.
- La capa de datos son mensajes JSON-RPC 2.0; la de transporte, stdio o Streamable HTTP.
- La revisión 2026-07-28 es sin estado: no hay saludo ni sesiones.
- Cada petición lleva versión y capacidades; si la versión no vale, hay error y reintento.
- `server/discover` es obligatorio en los servidores.
- *Roots*, *sampling* y *logging* quedan obsoletos.

## Referencias

- [Arquitectura de MCP](https://modelcontextprotocol.io/docs/learn/architecture).
- [Versiones y compatibilidad](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
- [Cambios de la revisión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
