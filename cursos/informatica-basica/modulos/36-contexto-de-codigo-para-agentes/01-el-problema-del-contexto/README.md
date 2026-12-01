# El problema del contexto

## Objetivos de aprendizaje

- **1.1** Explicar por qué un agente de programación gasta tantos tokens en leer código.
- **1.2** Distinguir las cuatro estrategias para darle contexto: empaquetar, navegar por símbolos, consultar un grafo y buscar por significado.
- **1.3** Situar cada herramienta del tema en su estrategia.
- **1.4** Medir el ahorro de una herramienta sin fiarse de las cifras de su documentación.

> **Las cuatro estrategias del tema**
>
> | Estrategia | Qué problema resuelve | Idea en una línea | Herramienta de ejemplo |
> |---|---|---|---|
> | [Empaquetar](#empaquetar-el-repositorio) | Dar una foto completa del proyecto de una vez | Todo el repositorio en un fichero, opcionalmente comprimido | Repomix |
> | [Navegar por símbolos](#navegar-por-símbolos) | Encontrar definiciones y referencias exactas | Preguntar al mismo motor que usa el editor | Serena |
> | [Consultar un grafo](#consultar-un-grafo-de-código) | Responder preguntas de estructura («quién llama a esto») | El código indexado como nodos y relaciones | codebase-memory-mcp |
> | [Buscar por significado](#buscar-por-significado) | Encontrar código sin saber cómo se llama | Fragmentos con embeddings y búsqueda por palabras | Claude Context, Code Context Engine, open-codebase-index |

## Por qué se gastan tantos tokens

Un agente de programación (Claude Code, Codex, Gemini CLI…) no «conoce» tu repositorio: cada vez que necesita algo, lo **lee**. Lo que lee entra en su **ventana de contexto** y se cobra en tokens de entrada. Sin ayuda, el agente explora como lo haría alguien nuevo en el proyecto, pero sin memoria entre sesiones:

1. Lista directorios para orientarse.
2. Busca texto con `grep` o similar.
3. Abre ficheros enteros para entender una función de veinte líneas.
4. Repite la exploración en la siguiente sesión, o tras compactar la conversación.

El coste no es solo dinero. Una ventana llena de código irrelevante deja menos sitio para la tarea, y el modelo tiene que encontrar lo importante entre mucho ruido.

```mermaid
flowchart LR
    T["<b>Tarea</b><br/>cambiar cómo se reintenta un cobro"]
    A["<b>Agente</b>"]
    E["<b>Exploración a ciegas</b><br/>listar, grep, abrir ficheros enteros"]
    I["<b>Índice del código</b><br/>servidor MCP"]
    C["<b>Ventana de contexto</b>"]
    T --> A
    A --> E
    A -.-> I
    E --> C
    I --> C
    class T idea
    class A actor
    class E aviso
    class I componente
    class C dato
    class I foco
```

```nodos
T:
  titulo: La tarea
  texto: Lo que se le pide al agente. Para hacerla necesita encontrar el código relacionado.
A:
  concepto: agente-de-programacion
E:
  titulo: Exploración a ciegas
  texto: Sin índice, el agente lista, busca texto y abre ficheros enteros. Funciona, pero llena la ventana de código que no hace falta.
I:
  concepto: servidor-mcp-de-codigo
C:
  titulo: Ventana de contexto
  texto: Todo lo que el agente lee ocupa tokens. Cuanto más ruido entra, menos sitio queda para razonar y más cuesta cada paso.
```

## Las cuatro estrategias

Todas las herramientas del tema hacen lo mismo de fondo: **preparar el código antes** para que el agente pida solo lo que necesita. Se diferencian en cómo lo preparan.

### Empaquetar el repositorio

Se genera **un único fichero** con todo el proyecto (o la parte que elijas), con su estructura de directorios y el recuento de tokens. Sirve para dárselo a un modelo de una vez, por ejemplo en un chat sin acceso al disco. No ahorra tokens por sí mismo; solo lo hace si se **comprime** (quedarse con las firmas y quitar los cuerpos de las funciones).

### Navegar por símbolos

En lugar de buscar texto, el agente pregunta por **símbolos** (clases, funciones, métodos): dónde se define `cobrar`, quién la usa, qué contiene este fichero. Las respuestas salen de un servidor de lenguaje, el mismo que usa el editor para «ir a la definición», así que son exactas.

### Consultar un grafo de código

El código se analiza una vez y se guarda como un **grafo**: nodos (ficheros, clases, funciones, rutas HTTP) y aristas (llama a, importa, hereda de). Las preguntas de estructura («¿qué funciones llaman a `cobrar`?», «¿qué rutas acaban en esta tabla?») se responden con una consulta, sin abrir ficheros.

### Buscar por significado

El código se trocea en fragmentos con sentido (una función, una clase) y cada uno se convierte en un **embedding**. Una pregunta en lenguaje natural («¿dónde se reintentan los cobros fallidos?») encuentra fragmentos parecidos aunque no compartan palabras. Las herramientas actuales combinan esa búsqueda con la clásica por palabras (BM25), porque cada una falla donde la otra acierta.

| Situación | Estrategia |
|---|---|
| Quiero pasar el proyecto entero a un chat | Empaquetar |
| Sé cómo se llama lo que busco y necesito sus usos exactos (por ejemplo, para renombrar) | Navegar por símbolos |
| Pregunto por la arquitectura o por el impacto de un cambio | Consultar un grafo |
| No sé cómo se llama: describo lo que hace | Buscar por significado |

Las estrategias no se excluyen: un agente puede tener a la vez un servidor de símbolos y uno de búsqueda semántica, y usar cada uno para lo suyo.

## Cómo se conectan al agente

Casi todas estas herramientas son **servidores MCP**: exponen herramientas (`find_symbol`, `search_code`, `trace_path`…) que el agente puede invocar. El agente descubre las herramientas al arrancar y decide cuándo usarlas, igual que decide cuándo usar `grep`. Lo importante para elegir es:

- **Dónde se ejecuta**: en local (el código no sale de tu equipo) o con servicios externos (una API de embeddings, una base de datos vectorial en la nube).
- **Qué necesita para el índice**: nada más que la herramienta, un modelo de embeddings local (por ejemplo, con Ollama) o una clave de API.
- **Cuándo se actualiza el índice**: al cambiar un fichero, de forma incremental, o cuando lo pidas.

## Medir antes de creer

Las cifras de ahorro de la documentación de cada herramienta («94 % menos tokens», «diez veces menos») están medidas por sus autores, con sus repositorios, sus preguntas y su punto de comparación. Por ejemplo, Code Context Engine advierte en su README que su 94 % se compara con leer los ficheros completos, no con el `grep` y las lecturas parciales que ya hace un agente, así que el ahorro real será menor.

Para saber qué te ahorra a ti, mide con **tu** repositorio:

1. Elige de 5 a 10 preguntas reales sobre el código (dónde está, quién llama, qué pasa si cambio).
2. Hazlas con el agente sin la herramienta y apunta los tokens de entrada y si la respuesta fue correcta.
3. Repite con la herramienta, en una sesión nueva para que no reaproveche lo leído.
4. Compara tokens **y** calidad: una herramienta que ahorra tokens pero falla respuestas no ahorra nada.

El artículo de codebase-memory-mcp lo muestra bien: con su grafo, el agente acertó el 83 % de las preguntas frente al 92 % de un agente que explora ficheros, a cambio de diez veces menos tokens. Ahorro y calidad se miden juntos.

## Puntos clave

- El agente no conoce el repositorio: cada consulta es una lectura que ocupa ventana de contexto y cuesta tokens.
- Las herramientas del tema preparan el código antes para que el agente pida solo lo necesario.
- Cuatro estrategias: empaquetar, navegar por símbolos, consultar un grafo y buscar por significado.
- No se excluyen: cada una responde mejor a un tipo de pregunta.
- Casi todas se conectan como servidores MCP.
- Elige también por dónde se ejecuta, qué necesita para indexar y cómo se mantiene al día el índice.
- Las cifras de ahorro de cada proyecto son suyas: mide con tus preguntas, en tokens y en aciertos.

## Referencias

- [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro).
- Vogel y otros, [Codebase-Memory: Tree-Sitter-Based Knowledge Graphs for LLM Code Exploration via MCP](https://arxiv.org/abs/2603.27277), arXiv:2603.27277.
- [Code Context Engine](https://github.com/elara-labs/code-context-engine), README (apartado de benchmarks y sus advertencias).
