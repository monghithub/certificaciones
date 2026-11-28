# Navegar por símbolos

## Objetivos de aprendizaje

- **3.1** Explicar qué es un servidor de lenguaje y por qué da respuestas exactas.
- **3.2** Describir qué ofrece Serena a un agente y con qué herramientas.
- **3.3** Instalar Serena y conectarla a un agente.
- **3.4** Decidir cuándo conviene navegar por símbolos y cuándo no.

## Del texto a los símbolos

Buscar `cobrar` con `grep` devuelve **texto**: la definición, sus llamadas, pero también comentarios, cadenas y otro `cobrar` de una clase distinta. Un editor moderno, en cambio, sabe ir a **la** definición y listar **sus** referencias. Lo consigue con un **servidor de lenguaje**: un proceso que analiza el código de un lenguaje concreto y responde a preguntas sobre sus **símbolos** (clases, funciones, métodos, variables).

El **Language Server Protocol** (LSP) estandariza esa conversación entre el editor y el servidor. Gracias a él, el mismo servidor de Python o de Java sirve para cualquier editor que hable LSP, y también para un agente.

## Serena

[Serena](https://github.com/oraios/serena) es un conjunto de herramientas MCP que lleva esas capacidades a los agentes: «el IDE de tu agente». En lugar de leer ficheros enteros, el agente pregunta por símbolos y edita a nivel de símbolo.

- **Cómo analiza el código:** por defecto con servidores de lenguaje (su biblioteca SolidLSP), con soporte para más de 40 lenguajes (Python, TypeScript, Java, Go, Rust, C#…). Algunos lenguajes necesitan instalar dependencias adicionales. Como alternativa de pago, puede usar el análisis de un IDE de JetBrains mediante un *plugin*.
- **Licencia:** por componentes. SolidLSP tiene licencia MIT y el resto de Serena, GPL-3.0 o posterior.

```mermaid
sequenceDiagram
    participant AG as Agente
    participant SE as Serena
    participant LS as Servidor de lenguaje
    participant FS as Código
    AG->>SE: find_symbol("cobrar")
    SE->>LS: buscar el símbolo en el proyecto
    LS->>FS: analiza los ficheros
    LS-->>SE: definición en pagos/servicio.py
    SE-->>AG: solo el cuerpo de cobrar
    AG->>SE: find_referencing_symbols("cobrar")
    SE->>LS: referencias del símbolo
    LS-->>SE: 4 llamadas en 3 ficheros
    SE-->>AG: lista de símbolos que la llaman
    Note over AG,SE: el agente nunca abrió un fichero entero
```

```nodos
AG:
  concepto: agente-de-programacion
SE:
  concepto: serena
LS:
  concepto: servidor-de-lenguaje
FS:
  titulo: Código del proyecto
  texto: Los ficheros fuente. Los lee el servidor de lenguaje, no el agente, que solo recibe el trozo que pidió.
```

### Sus herramientas

| Grupo | Herramientas principales | Para qué |
|---|---|---|
| Símbolos | `get_symbols_overview`, `find_symbol`, `find_referencing_symbols`, `find_implementations`, `find_declaration` | Orientarse en un fichero y encontrar definiciones, usos e implementaciones |
| Edición por símbolo | `replace_symbol_body`, `insert_after_symbol`, `insert_before_symbol`, `rename_symbol`, `safe_delete_symbol` | Cambiar una función entera o renombrarla en todo el proyecto |
| Diagnóstico | `get_diagnostics_for_file` | Ver errores y avisos del analizador tras un cambio |
| Memoria | `write_memory`, `read_memory`, `list_memories` | Guardar notas del proyecto entre sesiones |
| Ficheros y búsqueda | `read_file`, `search_for_pattern`, `find_file`, `list_dir` | Lo básico; en Claude Code suelen ir desactivadas porque el agente ya las tiene |

La pareja clave es `get_symbols_overview` (qué hay en un fichero, sin leerlo) y `find_symbol` (solo el cuerpo que interesa). Con `rename_symbol`, el renombrado lo hace el servidor de lenguaje, igual que el editor, y no una búsqueda y sustitución de texto.

Desde la versión 2, Serena ofrece además una interfaz alternativa con una sola herramienta, `serena_repl`, que ejecuta código Python sobre sus fachadas (por ejemplo, `s.lsp.find_symbol(...)`).

### Contextos y modos

Serena ajusta qué herramientas expone según el **contexto** (`--context`): por ejemplo, `claude-code` para Claude Code o `ide` para otros clientes de terminal o editor. Los **modos** (`--mode`) son fragmentos de configuración que se combinan para cambiar su comportamiento.

## Instalación y conexión

El único requisito previo es **uv**, el gestor de Python; Serena usa Python 3.13:

```bash
uv tool install -p 3.13 serena-agent
serena init
```

Para conectarla a Claude Code, la documentación propone `serena setup claude-code`, o registrarla a mano:

```bash
# Para todos los proyectos: activa el proyecto del directorio actual
claude mcp add --scope user serena -- serena start-mcp-server --context claude-code --project-from-cwd
```

Indexar el proyecto acelera la primera consulta:

```bash
serena project index
```

La documentación advierte que no se instale desde un *marketplace* de MCP o de *plugins*, sino con `uv`. También hay una imagen de contenedor (`ghcr.io/oraios/serena:latest`), con limitaciones que documenta el proyecto (en la práctica se usa).

## Cuándo usarla y cuándo no

| Situación | ¿Navegar por símbolos? |
|---|---|
| Entender una clase grande sin leerla entera | Sí: `get_symbols_overview` y luego `find_symbol` |
| Renombrar o cambiar la firma de un método usado en muchos sitios | Sí: referencias exactas y `rename_symbol` |
| Refactorizar en un lenguaje con buen servidor de lenguaje (Java, TypeScript, Python) | Sí |
| No sabes cómo se llama lo que buscas | No: mejor buscar por significado |
| Preguntas de arquitectura de todo el proyecto | Mejor un grafo o un resumen |
| Lenguaje sin servidor de lenguaje maduro o proyecto que no compila | Con cautela: las respuestas dependen del análisis |

## Puntos clave

- Un servidor de lenguaje responde sobre símbolos (definiciones, referencias, implementaciones), no sobre texto.
- LSP estandariza la conversación con el servidor: el mismo sirve a editores y agentes.
- Serena lleva esas capacidades a los agentes como herramientas MCP, para más de 40 lenguajes.
- `get_symbols_overview` y `find_symbol` evitan leer ficheros enteros; `rename_symbol` renombra con la precisión del editor.
- Se instala con `uv` y se conecta a Claude Code con `claude mcp add … --context claude-code`.
- Es la mejor opción cuando sabes qué símbolo buscas; para preguntas abiertas, combínala con búsqueda semántica.

## Referencias

- [Serena](https://github.com/oraios/serena), README.
- Serena, [Instalación](https://oraios.github.io/serena/02-usage/010_installation.html), [Clientes](https://oraios.github.io/serena/02-usage/030_clients.html) y [Herramientas](https://oraios.github.io/serena/01-about/035_tools.html).
- [Language Server Protocol](https://microsoft.github.io/language-server-protocol/).

## Práctica: Serena en un contenedor

**Objetivo:** ejecutar Serena en un contenedor, indexar un repositorio y comparar sus respuestas con una búsqueda de texto.

> Los comandos salen de la documentación oficial de Serena (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si la herramienta ha cambiado, forma parte de la práctica.

### 1. Opción A: la imagen oficial

La documentación de Serena ofrece una imagen y este comando, que monta tus proyectos en `/workspaces/projects`:

```bash
docker run --rm -i --network host \
  -v ~/lab-contexto:/workspaces/projects \
  ghcr.io/oraios/serena:latest serena
```

Dentro, los proyectos se citan como `/workspaces/projects/<proyecto>`. Lee las limitaciones que el proyecto documenta para Docker (`DOCKER.md` en su repositorio) antes de usarla a diario.

### 2. Opción B: tu propia imagen con uv

Crea `Dockerfile.serena`:

```dockerfile
FROM python:3.13-slim
RUN apt-get update && apt-get install -y --no-install-recommends git curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*
# uv es el único requisito previo de Serena
RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"
RUN uv tool install -p 3.13 serena-agent
WORKDIR /repo
CMD ["serena", "start-mcp-server", "--transport", "streamable-http", "--port", "9121"]
```

Y el script `serena.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
REPO="$(realpath "${1:?uso: ./serena.sh <ruta-del-repositorio>}")"
docker build -t lab-serena -f Dockerfile.serena .
# Indexar el proyecto (crea .serena/ en el repositorio)
docker run --rm -v "$REPO":/repo lab-serena serena project index
# Servidor MCP por HTTP en el puerto 9121 (ruta /mcp)
docker run --rm -d --name serena -p 9121:9121 -v "$REPO":/repo lab-serena
echo "Serena escuchando en http://localhost:9121/mcp"
```

Para que un agente la use, regístrala como servidor HTTP. En Claude Code, por ejemplo:

```bash
claude mcp add --transport http serena http://localhost:9121/mcp
```

### 3. Qué observar

1. Elige una función que se use en varios sitios. Búscala con `grep -rn "nombre" .` y cuenta los resultados.
2. Pide al agente que use `find_referencing_symbols` con esa función y compara: ¿aparecen comentarios o funciones homónimas en el `grep` que Serena no devuelve?
3. Pide `get_symbols_overview` de un fichero grande y compara cuántos tokens ocupa frente a leer el fichero entero.

### 4. Preguntas

- ¿Qué devolvió `grep` que no fuera una referencia real?
- ¿Qué pasa con las respuestas si el proyecto no compila o le faltan dependencias?

**Solución orientativa:** `grep` encuentra texto, incluidos comentarios, cadenas y métodos homónimos de otras clases; el servidor de lenguaje resuelve el símbolo concreto. Si el analizador no puede resolver tipos (dependencias ausentes, errores de compilación), algunas referencias pueden faltar: conviene instalar las dependencias del proyecto en la imagen.
