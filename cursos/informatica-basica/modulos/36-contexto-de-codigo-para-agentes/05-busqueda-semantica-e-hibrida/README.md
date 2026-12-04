# Búsqueda semántica e híbrida

## Objetivos de aprendizaje

- **5.1** Explicar cómo se indexa el código para buscarlo por significado.
- **5.2** Justificar la búsqueda híbrida (vectores y BM25) y la fusión de resultados.
- **5.3** Comparar Claude Context, Code Context Engine y open-codebase-index.
- **5.4** Elegir y combinar herramientas de contexto para un proyecto.

> **Las tres herramientas de la lección**
>
> | Herramienta | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [Claude Context](#claude-context) | Búsqueda semántica con infraestructura gestionada | Vectores y BM25 en Milvus o Zilliz Cloud, embeddings por API o con Ollama |
> | [Code Context Engine](#code-context-engine) | Búsqueda local sin configurar nada | Todo en SQLite, embeddings en CPU o con Ollama, y compresión de lo que devuelve |
> | [open-codebase-index](#open-codebase-index) | Búsqueda con grafo de llamadas | Motor en Rust, vectores, BM25 y llamadas entre funciones |

## Indexar por significado

La búsqueda semántica aplica al código la misma idea que RAG aplica a los documentos:

1. **Trocear** el código en fragmentos con sentido. Las herramientas usan Tree-sitter para cortar por funciones, clases o módulos (*chunking* por árbol sintáctico), y dividen por líneas lo que no saben analizar.
2. Calcular el **embedding** de cada fragmento con un modelo de embeddings.
3. Guardar los vectores en un **índice vectorial**.
4. Ante una pregunta, calcular su embedding y devolver los fragmentos más **cercanos**.

Así, «¿dónde se reintentan los cobros fallidos?» puede encontrar una función `retry_charge` aunque no compartan ninguna palabra.

## Por qué híbrida

Los embeddings captan el significado, pero fallan con lo **literal**: un nombre de función exacto, un código de error, una variable de entorno. La búsqueda clásica por palabras (**BM25**) hace justo lo contrario. Por eso las tres herramientas de la lección combinan ambas y **fusionan** las dos listas de resultados, por ejemplo con *Reciprocal Rank Fusion* (RRF), que premia lo que sale arriba en las dos.

```mermaid
flowchart LR
    P["<b>Pregunta</b><br/>¿dónde se reintentan los cobros?"]
    V["<b>Búsqueda vectorial</b><br/>por significado"]
    B["<b>BM25</b><br/>por palabras"]
    F["<b>Fusión</b><br/>RRF"]
    R["<b>Fragmentos</b><br/>funciones relevantes"]
    P --> V
    P --> B
    V --> F
    B --> F
    F --> R
    class P idea
    class V,B proceso
    class F accion
    class R dato
    class F foco
```

```nodos
P:
  titulo: Pregunta en lenguaje natural
  texto: El agente describe lo que busca, sin saber cómo se llama.
V:
  concepto: busqueda-semantica-de-codigo
B:
  concepto: bm25
F:
  concepto: reciprocal-rank-fusion
R:
  titulo: Fragmentos devueltos
  texto: Trozos de código con sentido (funciones o clases), no ficheros enteros. Es lo que ahorra tokens.
```

Un detalle práctico: el índice tiene que seguir al código. Claude Context lo reindexa de forma **incremental** detectando qué ha cambiado con árboles de Merkle; las otras herramientas también reindexan solo lo modificado.

## Claude Context

[Claude Context](https://github.com/zilliztech/claude-context) (Zilliz, licencia MIT) es un servidor MCP de búsqueda semántica de código para Claude Code y otros agentes.

- **Búsqueda:** híbrida (BM25 y vectores), con *chunking* por árbol sintáctico.
- **Infraestructura:** necesita una base de datos vectorial **Milvus** o **Zilliz Cloud**, y un proveedor de embeddings: OpenAI, VoyageAI, Gemini u **Ollama** (local).
- **Herramientas MCP:** `index_codebase`, `search_code`, `clear_index`, `get_indexing_status`.
- **Requisito:** Node.js 20 o superior.

```bash
claude mcp add claude-context \
  -e OPENAI_API_KEY=sk-tu-clave \
  -e MILVUS_ADDRESS=tu-endpoint-de-zilliz-cloud \
  -e MILVUS_TOKEN=tu-clave-de-zilliz-cloud \
  -- npx @zilliz/claude-context-mcp@latest
```

Su evaluación publicada habla de una reducción de **alrededor del 40 %** de tokens con la misma calidad de recuperación. Es la opción más pesada de montar: una base de datos vectorial y, salvo con Ollama, una clave de API, con lo que los fragmentos de código se envían al proveedor de embeddings.

## Code Context Engine

[Code Context Engine](https://github.com/elara-labs/code-context-engine) (CCE, licencia MIT) busca ser la opción **local y sin configuración**:

- **Todo en SQLite:** vectores (sqlite-vec), BM25 (FTS5) y un grafo de llamadas e importaciones para ampliar resultados.
- **Embeddings:** con Ollama (`nomic-embed-text`) si lo encuentra en marcha, o en CPU con el extra `[local]`.
- **Puntuación:** fusiona vectores y palabras con RRF y pondera similitud, palabras y lo reciente.
- **Compresión:** reduce además el tamaño de los fragmentos que devuelve.
- **Memoria de sesión:** herramientas para recordar decisiones y zonas del código entre sesiones.

```bash
uv tool install "code-context-engine[local]"
cce init          # escribe .mcp.json y CLAUDE.md en el proyecto
```

Sus herramientas principales son `context_search`, `expand_chunk` y `related_context`. Su README da un 94 % de ahorro en recuperación con FastAPI, frente a leer los ficheros completos, y advierte que con un agente real el ahorro será menor.

## open-codebase-index

[open-codebase-index](https://github.com/Helweg/open-codebase-index) (licencia MIT) tiene el motor en **Rust** con Tree-sitter:

- **Búsqueda:** vectores, BM25 y fusión RRF; reordenación opcional con servicios externos.
- **Grafo de llamadas:** `call_graph` y `call_graph_path` (camino entre dos símbolos), además de `implementation_lookup`.
- **Embeddings:** prueba Ollama, luego OpenAI y luego Google; admite cualquier servicio compatible con la API de OpenAI.
- **Entrada barata:** recomienda empezar con `codebase_context` o `codebase_peek` con un presupuesto de tokens pequeño.
- **Requisito:** Node.js 22.22 o superior. En Claude Code se instala como *plugin*.

No publica una cifra de ahorro: su documentación recomienda medir con tus propias evaluaciones.

## Elegir y combinar

| Criterio | Claude Context | Code Context Engine | open-codebase-index |
|---|---|---|---|
| Dónde guarda el índice | Milvus o Zilliz Cloud | SQLite local | SQLite y usearch, locales |
| Embeddings sin enviar código fuera | Con Ollama | Sí (CPU u Ollama) | Con Ollama |
| Grafo de llamadas | No | Sí, para ampliar resultados | Sí, consultable |
| Puesta en marcha | La más pesada | La más sencilla | Intermedia |

Y entre estrategias, una combinación razonable para un proyecto mediano:

| Necesidad | Herramienta |
|---|---|
| Preguntas abiertas («¿dónde se hace…?») | Una de búsqueda híbrida |
| Cambios precisos y renombrados | Serena |
| Impacto de un cambio y arquitectura | Un grafo de código |
| Pasar el proyecto a otra IA | Repomix |

Antes de quedarte con una, mide con tus preguntas, en tokens **y** en aciertos (lección 1).

## Puntos clave

- La búsqueda semántica trocea el código por su sintaxis, calcula embeddings y devuelve los fragmentos más cercanos a la pregunta.
- Los vectores captan el significado; BM25, lo literal. Se combinan y se fusionan con RRF.
- El índice debe seguir al código: las herramientas reindexan solo lo que cambia.
- Claude Context: Milvus o Zilliz Cloud y embeddings por API u Ollama; la más pesada de montar.
- Code Context Engine: todo local en SQLite, sin configuración, con compresión y memoria de sesión.
- open-codebase-index: motor en Rust con grafo de llamadas consultable.
- Las herramientas se combinan por estrategia, y se eligen midiendo con tus preguntas.

## Referencias

- [Claude Context](https://github.com/zilliztech/claude-context), README.
- [Code Context Engine](https://github.com/elara-labs/code-context-engine), README.
- [open-codebase-index](https://github.com/Helweg/open-codebase-index), README e [instalación](https://github.com/Helweg/open-codebase-index/blob/main/docs/installation.md).

## Práctica: búsqueda híbrida local en contenedores

**Objetivo:** montar en contenedores una búsqueda híbrida de código totalmente local (Ollama para los embeddings y Code Context Engine para el índice), y compararla con Claude Context sobre Milvus.

> Los comandos salen de la documentación oficial de cada herramienta (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si las herramientas han cambiado, forma parte de la práctica.

### 1. Ollama con el modelo de embeddings

```bash
docker network create lab-contexto
docker run -d --name ollama --network lab-contexto -v ollama:/root/.ollama ollama/ollama
docker exec ollama ollama pull nomic-embed-text
```

### 2. Code Context Engine

Crea `Dockerfile.cce`:

```dockerfile
FROM python:3.12-slim
# CCE necesita Python 3.11+ y un compilador de C
RUN apt-get update && apt-get install -y --no-install-recommends build-essential git \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir "code-context-engine[local]"
WORKDIR /repo
ENTRYPOINT ["cce"]
```

Y `cce.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
REPO="$(realpath "${1:?uso: ./cce.sh <ruta-del-repositorio>}")"
docker build -t lab-cce -f Dockerfile.cce .
# init indexa el proyecto y escribe .mcp.json y CLAUDE.md en el repositorio
docker run --rm -it --network lab-contexto -v "$REPO":/repo lab-cce init
```

> CCE detecta Ollama en `localhost:11434`. Dentro de la red del laboratorio, Ollama está en `ollama:11434`: consulta en su documentación cómo indicar otra dirección, o usa el extra `[local]`, que calcula los embeddings en CPU sin Ollama.

Revisa el `.mcp.json` que genera: el agente arrancará CCE con ese comando. Si quieres que se ejecute en el contenedor, cambia el comando por un `docker run -i --rm …` de la imagen.

### 3. Claude Context sobre Milvus (comparación)

Milvus tiene una instalación *standalone* con Docker Compose en su documentación oficial (milvus.io). Con Milvus en marcha en `localhost:19530`:

```bash
claude mcp add claude-context \
  -e EMBEDDING_PROVIDER=Ollama \
  -e OLLAMA_MODEL=nomic-embed-text \
  -e OLLAMA_HOST=http://127.0.0.1:11434 \
  -e MILVUS_ADDRESS=localhost:19530 \
  -- npx @zilliz/claude-context-mcp@latest
```

Los nombres de las variables (`EMBEDDING_PROVIDER`, `OLLAMA_MODEL`, `OLLAMA_HOST` y `MILVUS_ADDRESS`) son los de la [lista de variables de entorno](https://github.com/zilliztech/claude-context/blob/master/docs/getting-started/environment-variables.md) de Claude Context (consultada el 4 de diciembre de 2026). Los valores son de este laboratorio: el modelo es el que hayas descargado en Ollama y la dirección, la de tu Milvus.

> 🔎 **Investiga tú:** la documentación no da un ejemplo con un Milvus propio y recomienda `MILVUS_TOKEN` sin decir cuándo hace falta fuera de Zilliz Cloud. Si la conexión falla, busca en la documentación de Milvus cómo se autentica una instalación *standalone*.

### 4. Qué observar

1. Haz las mismas cinco preguntas abiertas a las dos herramientas (por ejemplo, «¿dónde se valida la entrada del usuario?»).
2. Apunta para cada una los fragmentos devueltos, si eran los correctos y cuántos tokens ocuparon.
3. Prueba una búsqueda literal (un nombre de variable de entorno) y comprueba que la parte BM25 la encuentra.
4. Cambia un fichero y comprueba que el índice se actualiza solo con ese cambio.

### 5. Preguntas

- ¿Qué herramienta acertó más? ¿Cuál gastó menos tokens?
- ¿En qué pregunta falló la búsqueda semántica y acertó la de palabras, o al revés?
- ¿Salió algún fragmento de código de tu equipo? ¿Hacia dónde?

**Solución orientativa:** con Ollama local y CCE, ni el código ni los embeddings salen del equipo. Las búsquedas literales las resuelve BM25 y las descriptivas, los vectores; por eso la fusión rinde mejor que cada una por separado.
