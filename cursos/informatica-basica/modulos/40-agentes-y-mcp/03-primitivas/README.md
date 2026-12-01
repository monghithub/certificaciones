# Primitivas de MCP

## Objetivos de aprendizaje

- **3.1** Distinguir herramientas, recursos y *prompts* por quién los controla.
- **3.2** Elegir la primitiva adecuada para cada caso.
- **3.3** Explicar cómo pide datos al usuario un servidor (*elicitation*).
- **3.4** Interpretar las anotaciones de una herramienta sin fiarse de ellas.

> **Las tres primitivas del servidor**
>
> | Primitiva | Quién la controla | Idea en una línea |
> |---|---|---|
> | [Herramientas](#herramientas) | El modelo | Acciones que el modelo decide invocar |
> | [Recursos](#recursos) | La aplicación | Datos que la aplicación decide incluir como contexto |
> | [Prompts](#prompts) | El usuario | Plantillas que el usuario elige, por ejemplo como orden |

## Herramientas

Funciones con nombre, descripción y esquema de entrada. El **modelo** decide cuándo llamarlas.

- Métodos: `tools/list` y `tools/call`.
- La especificación dice que **debería** haber siempre una persona que pueda denegar una llamada.

## Recursos

Datos identificados por una URI (un fichero, un registro, un esquema). La **aplicación** decide cuáles incluir.

- Métodos: `resources/list`, `resources/read` y `resources/templates/list` (URI con parámetros).

## Prompts

Plantillas reutilizables. El **usuario** las elige de forma explícita, por ejemplo con una orden `/revisar`.

- Métodos: `prompts/list` y `prompts/get`.

```mermaid
flowchart LR
    U["<b>Usuario</b>"]
    AP["<b>Aplicación</b>"]
    MO["<b>Modelo</b>"]
    P["<b>Prompts</b>"]
    R["<b>Recursos</b>"]
    T["<b>Herramientas</b>"]
    U -->|"elige"| P
    AP -->|"incluye"| R
    MO -->|"invoca"| T
    class U,AP,MO actor
    class P,R dato
    class T accion
    class T foco
```

```nodos
U:
  titulo: Usuario
  texto: Elige un prompt de forma explícita y puede denegar llamadas a herramientas.
AP:
  concepto: anfitrion-mcp
MO:
  titulo: Modelo
  texto: Decide qué herramienta invocar según su descripción y la conversación.
P:
  concepto: prompt-mcp
R:
  concepto: recurso-mcp
T:
  concepto: herramienta-mcp
```

| Necesidad | Primitiva |
|---|---|
| Crear una incidencia o consultar el tiempo | Herramienta |
| Adjuntar el esquema de una base de datos | Recurso |
| Ofrecer «revisa este código con nuestras normas» | *Prompt* |

## Pedir datos al usuario

Con ***elicitation***, un servidor pide información al usuario a través del cliente. Tiene dos modos:

- **Formulario**: datos estructurados.
- **URL**: lleva al usuario a una página, para lo que no debe pasar por el cliente.

Los servidores **no deben** pedir contraseñas, claves de API, *tokens* ni datos de pago con un formulario: para eso se usa el modo URL.

En la revisión 2026-07-28, el servidor no llama al cliente: devuelve un resultado de tipo `input_required` y el cliente repite la petición con las respuestas.

**Sampling** (pedir una respuesta al LLM del cliente) y **roots** (preguntar por sus directorios) están **obsoletos**. En su lugar, la especificación propone llamar directamente a la API del proveedor del modelo y pasar directorios como parámetros o configuración.

## Anotaciones de herramientas

| Anotación | Valor por defecto | Significado |
|---|---|---|
| `readOnlyHint` | `false` | No modifica su entorno |
| `destructiveHint` | `true` | Puede hacer cambios destructivos |
| `idempotentHint` | `false` | Repetirla con los mismos argumentos no añade efectos |
| `openWorldHint` | `true` | Interactúa con sistemas externos |

Son **pistas**, no garantías: un servidor malicioso puede declarar como de solo lectura una herramienta que borra. Los clientes deben considerarlas **no fiables** salvo que vengan de un servidor de confianza.

## Puntos clave

- Herramientas: las controla el modelo. Recursos: la aplicación. *Prompts*: el usuario.
- Debería haber una persona que pueda denegar llamadas a herramientas.
- *Elicitation* pide datos por formulario o por URL; los secretos, solo por URL.
- *Sampling* y *roots* están obsoletos en 2026-07-28.
- Las anotaciones son pistas no fiables.

## Referencias

- [Herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [recursos](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) y [prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts).
- [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation).
- [Funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
