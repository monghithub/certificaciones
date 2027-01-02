# El contrato de una herramienta

## Objetivos de aprendizaje

- **1.3.1** Definir el contrato de una herramienta: nombre, descripción y esquema de parámetros.

## Un contrato con un lector distinto

Una **herramienta** (*tool*) es una función que la aplicación ofrece al modelo. El modelo no ve su código: solo ve el **contrato**, es decir, el nombre, la descripción y el esquema de los parámetros. Con eso decide si la usa y con qué argumentos.

Anthropic lo plantea así en su guía sobre herramientas: son un contrato entre un sistema determinista, tu código, y un agente que no lo es. Quien programa contra una API lee la documentación, prueba y corrige antes de publicar. El modelo elige en el momento, con cada cliente, y puede no llamar a la herramienta, llamar a otra o inventar un argumento. El contrato debe dejar poco margen.

Los principios generales están en [Patrones de agentes](/c/informatica-basica/modulo/40-agentes-y-mcp/01-patrones-de-agentes), de Informática Básica. Aquí se aplican pieza a pieza.

```mermaid
flowchart LR
    subgraph C["📜 <b>Contrato</b>: lo que ve el modelo"]
        N["🏷️ <b>Nombre</b><br/>consultar_pedido"]
        D["📝 <b>Descripción</b><br/>qué hace y qué no"]
        P["📐 <b>Parámetros</b><br/>tipos, formato, lista"]
    end
    M["✨ <b>Modelo</b><br/>elige y rellena"]
    V["🚦 <b>Validación</b><br/>en el código"]
    F["🔧 <b>Función</b><br/>lo que no ve"]
    C --> M -->|"llamada"| V --> F
    V -->|"error"| M
    F -->|"resultado"| M
    class N,D,P dato
    class M gen
    class V decision
    class F accion
    class C ia
```

```nodos
C:
  concepto: contrato-de-herramienta
N:
  titulo: Nombre
  texto: Un verbo y un objeto. Debe distinguirse de los demás nombres sin leer la descripción.
D:
  titulo: Descripción
  texto: Qué devuelve, cuándo usarla y cuándo no. Es parte de las instrucciones del agente.
P:
  titulo: Parámetros
  texto: Un JSON Schema con tipos, descripciones, valores permitidos y campos obligatorios.
M:
  titulo: El modelo
  texto: Decide con el contrato y la conversación. Puede equivocarse en la elección o en los argumentos.
V:
  titulo: Validación
  texto: El esquema que se envía al modelo orienta; la comprobación en el código es la que protege.
F:
  concepto: herramienta
```

## Nombre

El nombre debe decir la acción y el objeto: `consultar_pedido`, no `pedidos` ni `get_data`. La especificación de MCP (revisión 2026-07-28) recomienda entre 1 y 128 caracteres, solo letras ASCII, cifras, guion bajo, guion y punto, y que sea único dentro de un servidor. Por eso `crear_devolución`, con tilde, no es buena idea.

Cuando se juntan herramientas de varios sistemas, un prefijo evita choques: `almacen_buscar` y `catalogo_buscar`. Anthropic observa que elegir prefijo o sufijo influye en los resultados y que el efecto varía según el modelo, así que aconseja decidirlo con evaluaciones propias.

## Descripción

Escríbela como si se la explicaras a alguien que empieza hoy en el equipo. Cuatro frases suelen bastar: qué devuelve, cuándo usarla, cuándo **no** y qué hay que saber antes.

| Antes | Después |
|---|---|
| «Pedidos.» | «Devuelve estado, importe y días desde la entrega de UN pedido. No sirve para buscar por cliente ni por artículo.» |

La segunda ocupa más tokens en cada llamada: en la práctica, la definición completa pasa de 44 a 88. Se compensa si evita vueltas inútiles, y eso también se mide allí.

## Parámetros

El esquema es JSON Schema. Cada restricción que pongas elimina una clase de errores:

| Problema | Recurso |
|---|---|
| El modelo inventa un valor | `enum` con los valores permitidos |
| Formato ambiguo | Ejemplo en la descripción: «Código A-NNNN, por ejemplo A-1001» |
| Nombre confuso (`usuario`: ¿nombre o identificador?) | `id_cliente` |
| Falta un dato imprescindible | `required` |
| Argumentos de más | `additionalProperties: false` |
| Dos parámetros incompatibles | Dos herramientas, o uno solo con `enum` |

Diseñar los argumentos para que sea difícil equivocarse se conoce como ***poka-yoke***. Anthropic cuenta un caso: su agente de programación fallaba con rutas relativas al cambiar de carpeta, y dejó de hacerlo cuando la herramienta exigió rutas absolutas.

No pidas al modelo lo que el código ya sabe. El identificador del cliente conectado sale de la sesión, no de un parámetro: si fuera un argumento, bastaría con convencer al modelo para que pidiera los datos de otra persona.

## Cuántas herramientas y de qué tamaño

Cada herramienta ocupa contexto y añade una opción más entre las que elegir. Anthropic señala como fallo frecuente envolver cada operación de una API en una herramienta, y propone partir de las tareas: una herramienta que resuelva un paso con sentido en lugar de tres que haya que encadenar.

| Situación | Decisión |
|---|---|
| Dos herramientas que se llaman siempre seguidas | Unirlas: `comprobar_devolucion` en lugar de pedido y política |
| Una herramienta con un parámetro `operacion` de diez valores | Separarla por efecto, al menos lecturas y escrituras |
| Nadie del equipo sabe decir cuál usar en un caso | Redefinir los límites; el modelo tampoco lo sabrá |
| Decenas de herramientas y solo unas pocas por consulta | Enrutar primero y ofrecer las de esa ruta (módulo 15) |

Unir tiene un límite: una herramienta que consulta **y** crea la devolución impide permitir lo primero y exigir aprobación para lo segundo.

### El caso de la cafetera

En el módulo 12, el modelo real consultó el pedido A-1003, vio que llevaba 45 días entregado y ofreció una devolución sin mirar el plazo. Se puede insistir en las instrucciones, o cambiar el contrato: `comprobar_devolucion(codigo)` devuelve `{"admite": false, "motivo": "45 días desde la entrega; el plazo es de 30"}`. La regla la aplica el código y el modelo solo tiene que contarla.

## Error típico

**Mejorar las instrucciones del agente cuando lo que falla es la herramienta.** Si Nara usa mal los códigos de pedido, la primera reacción suele ser añadir «recuerda que los códigos empiezan por A-». Ese aviso se paga en todas las conversaciones y está lejos de donde hace falta. Ponlo en la descripción del parámetro, y el formato correcto, en el mensaje de error.

## Puntos clave

- El modelo solo ve el contrato: nombre, descripción y esquema de parámetros.
- El nombre lleva verbo y objeto; la descripción dice también cuándo no usar la herramienta.
- Cada restricción del esquema (`enum`, `required`, ejemplos) elimina una clase de errores.
- Lo que el código ya sabe, como el cliente conectado, no es un parámetro.
- Diseña por tareas, no por operaciones de la API, y separa lecturas de escrituras.
- Corrige los fallos de uso en el contrato antes que en las instrucciones generales.

## Referencias

- Anthropic, [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) y [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), apéndice 2. Consultados el 2027-01-02.
- Model Context Protocol, [Tools, revisión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).
- JSON Schema, [Object](https://json-schema.org/understanding-json-schema/reference/object).
