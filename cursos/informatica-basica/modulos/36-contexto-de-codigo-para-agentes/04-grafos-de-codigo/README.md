# Grafos de código

## Objetivos de aprendizaje

- **4.1** Explicar cómo se construye un grafo de código y qué guarda.
- **4.2** Describir codebase-memory-mcp y sus herramientas principales.
- **4.3** Instalarlo e indexar un repositorio.
- **4.4** Interpretar sus resultados publicados y sus límites.

## Del código a un grafo

Un **grafo de código** guarda el proyecto como **nodos** (ficheros, clases, funciones, rutas HTTP, tablas…) y **aristas** (llama a, importa, hereda de, implementa…). Se construye una vez analizando el código con **Tree-sitter**, que convierte cada fichero en su árbol sintáctico, y se actualiza al cambiar el código.

Con el grafo, preguntas como estas son una consulta, no una exploración:

- ¿Qué funciones llaman a `cobrar`, directa o indirectamente?
- ¿Qué rutas HTTP acaban escribiendo en la tabla `pagos`?
- ¿Qué se rompe si cambio este método? (el **radio de impacto**)

```mermaid
flowchart LR
    subgraph G["<b>Grafo de código</b>"]
        R["<b>Ruta</b><br/>POST /pagos"]
        H["<b>Función</b><br/>crear_pago"]
        C["<b>Función</b><br/>cobrar"]
        T["<b>Tabla</b><br/>pagos"]
    end
    R -->|"llama a"| H
    H -->|"llama a"| C
    C -->|"escribe en"| T
    class R,H,T dato
    class C componente
    class C foco
    class G capa
```

```nodos
G:
  concepto: grafo-de-codigo
R:
  titulo: Nodo ruta
  texto: Una ruta HTTP detectada en el código. El grafo la enlaza con la función que la atiende.
H:
  titulo: Nodo función
  texto: Cada función o método es un nodo; las aristas «llama a» salen del análisis de su cuerpo.
C:
  titulo: El símbolo que preguntas
  texto: Desde aquí, una consulta recorre las aristas hacia atrás (quién me llama) o hacia delante (a quién llamo, qué escribo).
T:
  titulo: Nodo tabla
  texto: Recursos como tablas o variables de entorno también son nodos, para responder preguntas que cruzan código y datos.
```

## codebase-memory-mcp

[codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) (licencia MIT) es un servidor MCP que construye y mantiene ese grafo **en local**:

- **Un solo binario** escrito en C, sin dependencias de ejecución, para Linux, macOS y Windows.
- **Tree-sitter** para el análisis, con gramáticas incluidas en el binario, más una pasada de tipos con servidores de lenguaje para resolver mejor las llamadas en los lenguajes que lo admiten.
- **SQLite** como almacenamiento del grafo, en la caché del usuario.
- **No incluye ningún modelo**: la inteligencia la pone el agente que lo usa. El código no sale de tu equipo.
- Además del código, entiende configuración e infraestructura (Docker, Kubernetes, Terraform, CI).

> 🔎 **Investiga tú:** el número de lenguajes cambia con cada versión (66 en un artículo de marzo de 2026; el README del 4 de diciembre de 2026 anuncia 164 gramáticas). Mira la sección *Language support* del README de la versión que instales y comprueba que incluye los lenguajes de tu proyecto.

### Sus herramientas

| Herramienta | Para qué |
|---|---|
| `index_repository` | Indexar un repositorio en el grafo |
| `get_architecture` | Vista general: lenguajes, paquetes, rutas, puntos calientes |
| `search_graph` | Buscar en el grafo (estructural, por palabras y semántica) |
| `trace_path` | Seguir llamadas, flujo de datos o caminos entre servicios |
| `detect_changes` | Llevar un `git diff` a los símbolos afectados y su radio de impacto |
| `query_graph` | Consultas de solo lectura en un lenguaje parecido a Cypher |
| `get_code_snippet` | Leer el código de una función por su nombre cualificado |
| `get_file_outline` | Esquema de declaraciones de un fichero |

El agente combina estas consultas: primero `get_architecture` para orientarse, `trace_path` para la estructura y `get_code_snippet` para leer solo la función que importa.

## Instalación

El instalador detecta los agentes instalados (Claude Code, Codex CLI, Gemini CLI y otros) y configura el servidor MCP en cada uno:

```bash
curl -fsSL https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/install.sh | bash
codebase-memory-mcp install
```

Desde la terminal, el subcomando `cli` ejecuta cualquier herramienta MCP; por ejemplo, para indexar:

```bash
codebase-memory-mcp cli index_repository --repo-path /ruta/al/repo
```

Ejecutar un script descargado con `curl … | bash` es cómodo pero exige confiar en su origen: en la práctica se hace dentro de un contenedor.

## Qué dicen sus resultados

El proyecto tiene un artículo, *Codebase-Memory: Tree-Sitter-Based Knowledge Graphs for LLM Code Exploration via MCP* (arXiv:2603.27277, marzo de 2026). Con 31 repositorios reales:

- El agente con el grafo respondió bien el **83 %** de las preguntas; un agente que explora ficheros, el **92 %**.
- A cambio, usó **diez veces menos tokens** y **2,1 veces menos llamadas** a herramientas.
- En preguntas propias de un grafo (qué funciones concentran más llamadas, quién llama más a quién) igualó o superó al explorador en 19 de los 31 lenguajes.

La lectura correcta no es «el grafo es mejor», sino «el grafo es mucho más barato y algo menos preciso en general, y mejor en preguntas de estructura». Para leer la lógica de una función, el agente sigue necesitando su código.

| Situación | ¿Grafo de código? |
|---|---|
| Impacto de un cambio antes de hacerlo | Sí: `detect_changes`, `trace_path` |
| Orientarse en un repositorio grande y desconocido | Sí: `get_architecture` |
| Encontrar qué funciones concentran las llamadas | Sí |
| Entender por qué falla un cálculo | No basta: hay que leer la función |
| Buscar por una descripción vaga | Mejor búsqueda semántica |

## Puntos clave

- Un grafo de código guarda símbolos y recursos como nodos, y llamadas, importaciones o herencias como aristas.
- Se construye con Tree-sitter y se consulta sin abrir ficheros.
- codebase-memory-mcp es un binario local (MIT) que guarda el grafo en SQLite y no incluye ningún modelo.
- Sus herramientas clave: `get_architecture`, `trace_path`, `detect_changes`, `search_graph` y `get_code_snippet`.
- Su artículo mide diez veces menos tokens con algo menos de aciertos (83 % frente a 92 %).
- Es ideal para estructura e impacto; para la lógica, hay que leer el código.

## Referencias

- [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp), README.
- Vogel y otros, [Codebase-Memory: Tree-Sitter-Based Knowledge Graphs for LLM Code Exploration via MCP](https://arxiv.org/abs/2603.27277).
- [Tree-sitter](https://tree-sitter.github.io/tree-sitter/).

## Práctica: un grafo de código en un contenedor

**Objetivo:** instalar codebase-memory-mcp en un contenedor, indexar un repositorio y responder preguntas de estructura desde la terminal.

> Los comandos salen de la documentación oficial de codebase-memory-mcp (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si la herramienta ha cambiado, forma parte de la práctica.

### 1. La imagen

El instalador oficial se ejecuta con `curl … | bash`. Dentro de un contenedor no toca tu sistema. Crea `Dockerfile.grafo`:

```dockerfile
FROM debian:stable-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates git \
    && rm -rf /var/lib/apt/lists/*
# --skip-config instala solo el binario, sin configurar agentes
RUN curl -fsSL https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/install.sh | bash -s -- --skip-config
ENV PATH="/root/.local/bin:${PATH}"
WORKDIR /repo
ENTRYPOINT ["codebase-memory-mcp"]
```

> Comprueba en la salida del instalador dónde deja el binario y ajusta el `PATH` si no es `/root/.local/bin`.

### 2. Indexar y consultar

Script `grafo.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
REPO="$(realpath "${1:?uso: ./grafo.sh <ruta-del-repositorio>}")"
docker build -t lab-grafo -f Dockerfile.grafo .
docker volume create lab-grafo-cache >/dev/null
EJECUTAR=(docker run --rm -v "$REPO":/repo -v lab-grafo-cache:/root/.cache lab-grafo)
"${EJECUTAR[@]}" cli --progress index_repository --repo-path /repo
"${EJECUTAR[@]}" cli list_projects
```

El volumen `lab-grafo-cache` conserva el grafo (SQLite) entre ejecuciones.

### 3. Qué observar

1. Cuánto tarda en indexar y cuántos nodos y aristas crea (`list_projects` con estadísticas).
2. Ejecuta `get_architecture` con `cli` y compara su resumen con lo que sabes del proyecto.
3. Elige una función y usa `trace_path` para ver quién la llama. Compáralo con un `grep`.
4. Haz un cambio pequeño, sin confirmarlo, y prueba `detect_changes`: ¿qué símbolos marca como afectados?

> Los nombres exactos de los parámetros de cada herramienta están en el README del proyecto; consúltalos al montar las llamadas con `cli`.

### 4. Preguntas

- ¿Qué pregunta te respondió el grafo mejor que `grep`? ¿Y cuál peor?
- ¿Qué parte del código tuviste que leer igualmente para entender un comportamiento?

**Solución orientativa:** el grafo responde muy bien a «quién llama a quién» y al impacto de un cambio; para entender la lógica de una función hay que leer su código, por ejemplo con `get_code_snippet`.
