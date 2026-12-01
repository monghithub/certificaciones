# Construir un servidor

## Objetivos de aprendizaje

- **4.1** Escribir un servidor MCP en Python con herramientas y recursos.
- **4.2** Elegir entre stdio y Streamable HTTP.
- **4.3** Respetar las reglas de cada transporte.
- **4.4** Probar un servidor con MCP Inspector.

## Un servidor mínimo

El SDK oficial de Python (licencia MIT) se instala con el extra `cli`, que añade la orden `mcp`:

```bash
uv add "mcp[cli]"      # o: pip install "mcp[cli]"
```

La documentación actual pide la versión **2.0.0 o superior** y usa la clase `MCPServer`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

@mcp.tool()
def sumar(a: int, b: int) -> int:
    """Suma dos números."""
    return a + b

@mcp.resource("saludo://{nombre}")
def saludo(nombre: str) -> str:
    """Saluda a alguien por su nombre."""
    return f"Hola, {nombre}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

El SDK genera el esquema de entrada a partir de los **tipos** y la descripción a partir de la **docstring**. Por eso conviene escribirlas pensando en el modelo: es lo único que verá para decidir si usa la herramienta.

> En ejemplos antiguos verás la clase `FastMCP`. La documentación consultada el 2026-11-28 usa `MCPServer`.

## Qué transporte elegir

| | stdio | Streamable HTTP |
|---|---|---|
| Dónde vive el servidor | En tu equipo: el cliente lo arranca como subproceso | En tu equipo o en un servidor remoto |
| Clientes | Uno | Muchos |
| Autorización | Credenciales del entorno | OAuth 2.1, opcional en la especificación |
| Encaja para | Herramientas locales (ficheros, Git) | Servicios compartidos por un equipo |

### Reglas de stdio

- Cada mensaje es una línea; no puede contener saltos de línea.
- **Nunca** escribas en la salida estándar algo que no sea un mensaje MCP. Un `print` de depuración rompe la conexión: los registros van a la salida de errores.

### Reglas de Streamable HTTP

- Un único punto de acceso que recibe `POST`; cada mensaje es su propia petición.
- El cliente acepta `application/json` y `text/event-stream`.
- El servidor **debe** validar la cabecera `Origin` y, en local, **debería** escuchar solo en `localhost`.
- Hay cabeceras obligatorias, como `MCP-Protocol-Version` y `Mcp-Method`.
- Cerrar el flujo de respuesta equivale a cancelar.

```mermaid
flowchart LR
    C["<b>Cliente</b>"]
    L["<b>Subproceso local</b>"]
    E["<b>Punto de acceso /mcp</b>"]
    O["<b>Validar Origin</b>"]
    R["<b>Réplica del servidor</b>"]
    C -->|"stdin y stdout"| L
    C -->|"POST"| E
    E --> O
    O --> R
    class C actor
    class L componente
    class E servicio
    class O decision
    class R componente
    class O foco
```

```nodos
C:
  concepto: cliente-mcp
L:
  concepto: transporte-stdio
E:
  concepto: streamable-http
O:
  titulo: Validar Origin
  texto: Evita que una página web maliciosa use tu navegador para hablar con un servidor MCP local (DNS rebinding). Si no es válida, responde 403.
R:
  titulo: Réplica
  texto: Al no haber sesiones, cualquier réplica puede atender cualquier petición.
```

## Probar con MCP Inspector

**MCP Inspector** es la herramienta oficial para probar servidores sin un modelo de por medio: lista herramientas, las invoca y muestra los mensajes.

```bash
npx @modelcontextprotocol/inspector uv run servidor.py                             # interfaz web
npx @modelcontextprotocol/inspector --cli uv run servidor.py --method tools/list   # terminal
uv run mcp dev servidor.py                                                         # desde el SDK de Python
```

## Puntos clave

- El SDK de Python usa `MCPServer` y decoradores; los tipos y la docstring definen la herramienta para el modelo.
- stdio para herramientas locales; Streamable HTTP para servicios compartidos.
- En stdio, nada que no sea MCP por la salida estándar.
- En HTTP: validar `Origin` y escuchar en `localhost` en local.
- MCP Inspector prueba el servidor sin modelo.

## Referencias

- [Construir un servidor](https://modelcontextprotocol.io/docs/develop/build-server).
- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk).
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) y [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
- [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector).

## Práctica: tu servidor MCP en un contenedor

**Objetivo:** construir un servidor MCP con una herramienta y un recurso, ejecutarlo en un contenedor y conectarlo a un agente.

> Los comandos parten de la documentación oficial (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si algo ha cambiado, forma parte de la práctica.

### 1. El servidor

Crea `servidor.py`:

```python
from pathlib import Path

from mcp.server import MCPServer

mcp = MCPServer("notas")
CARPETA = Path("/notas").resolve()


@mcp.tool()
def buscar_notas(texto: str) -> list[str]:
    """Devuelve los nombres de las notas (.md) que contienen el texto indicado."""
    return [f.name for f in sorted(CARPETA.glob("*.md")) if texto.lower() in f.read_text(encoding="utf8").lower()]


@mcp.resource("nota://{nombre}")
def leer_nota(nombre: str) -> str:
    """Contenido de una nota por su nombre de fichero."""
    ruta = (CARPETA / nombre).resolve()
    if not ruta.is_relative_to(CARPETA):  # impide salir de la carpeta con ../
        raise ValueError("Ruta fuera de la carpeta de notas")
    return ruta.read_text(encoding="utf8")


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

### 2. El contenedor

`Dockerfile`:

```dockerfile
FROM python:3.13-slim
RUN pip install --no-cache-dir "mcp[cli]>=2.0.0"
RUN useradd --create-home app
USER app
COPY servidor.py /app/servidor.py
CMD ["python", "/app/servidor.py"]
```

`preparar.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
mkdir -p notas
echo "Reunión sobre MCP el lunes" > notas/reunion.md
echo "Lista de la compra" > notas/compra.md
docker build -t lab-mcp .
# Sin red, sin privilegios y con las notas en solo lectura
claude mcp add notas -- docker run --rm -i --network none --read-only --cap-drop ALL \
  -v "$PWD/notas":/notas:ro lab-mcp
```

El `-i` es imprescindible: stdio necesita la entrada estándar abierta.

### 3. Probar

1. Con Inspector: `npx @modelcontextprotocol/inspector docker run --rm -i -v "$PWD/notas":/notas:ro lab-mcp`.
2. Con el agente: pídele que busque las notas que hablan de MCP.
3. Añade `print("hola")` al principio del servidor, reconstruye y observa qué ocurre.
4. Intenta leer `nota://..%2Fetc%2Fpasswd` y comprueba que se rechaza.

### 4. Preguntas

- ¿Qué ve el modelo de tu herramienta? ¿Cambia su comportamiento si empeoras la docstring?
- ¿Por qué se ejecuta sin red y en solo lectura?

**Solución orientativa:** el modelo solo ve el nombre, la descripción y el esquema. El `print` mezcla texto con los mensajes y el cliente falla al interpretarlos. Quitar red, privilegios y escritura reduce lo que podría hacer el servidor si se comprometiera.
