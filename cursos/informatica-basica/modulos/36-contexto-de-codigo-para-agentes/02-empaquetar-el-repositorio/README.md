# Empaquetar el repositorio

## Objetivos de aprendizaje

- **2.1** Explicar qué hace Repomix y para qué sirve un repositorio empaquetado.
- **2.2** Elegir qué entra en el paquete y en qué formato.
- **2.3** Reducir tokens con la compresión basada en Tree-sitter y saber qué se pierde.
- **2.4** Usar Repomix como servidor MCP.

## Qué es Repomix

[Repomix](https://github.com/yamadashy/repomix) es una herramienta de línea de comandos (licencia MIT) que **empaqueta un repositorio en un único fichero** pensado para un modelo de lenguaje: la estructura de directorios, el contenido de cada fichero y el recuento de tokens por fichero y del total. Por defecto escribe `repomix-output.xml` en el directorio actual.

Es la estrategia más sencilla del tema: no hay índice ni servidor que mantener. Sirve sobre todo para **dar una foto completa** a un modelo que no puede leer tu disco (un chat web, otra IA para una revisión) o para preparar un análisis de todo el proyecto.

```mermaid
flowchart LR
    R["<b>Repositorio</b>"]
    F["<b>Filtros</b><br/>.gitignore, include, ignore"]
    S["<b>Secretlint</b><br/>excluye credenciales"]
    C["<b>Compresión</b><br/>Tree-sitter, opcional"]
    O["<b>repomix-output.xml</b><br/>estructura, ficheros y tokens"]
    R --> F --> S --> C --> O
    class R dato
    class F,S proceso
    class C accion
    class O dato
    class O foco
```

```nodos
R:
  titulo: Repositorio
  texto: El proyecto local o un repositorio remoto de GitHub (con --remote).
F:
  concepto: repomix-filtros
S:
  titulo: Comprobación de secretos
  texto: Repomix pasa Secretlint para dejar fuera ficheros que parecen contener credenciales. Ayuda, pero no sustituye a revisar qué compartes.
C:
  concepto: compresion-tree-sitter
O:
  concepto: repositorio-empaquetado
```

## Qué entra y en qué formato

Repomix respeta `.gitignore`, `.ignore` y `.repomixignore`, y permite afinar con patrones:

```bash
npx repomix@latest                                   # el directorio actual, salida XML
repomix --include "src/**/*.ts,**/*.md"              # solo lo que interesa
repomix --ignore "**/*.log,tmp/"                     # quitar ruido
repomix --style markdown                             # también json; XML es el formato por defecto
repomix --remote yamadashy/repomix                   # un repositorio remoto, sin clonarlo a mano
```

| Situación | Opción |
|---|---|
| Solo importa una parte del proyecto | `--include` con los patrones de esa parte |
| Hay generados, *logs* o datos de prueba enormes | `--ignore` o `.repomixignore` |
| El modelo entiende mejor las etiquetas | XML (por defecto) |
| Lo va a leer una persona | `--style markdown` |
| Quieres analizar un repositorio ajeno | `--remote` |

El recuento de tokens por fichero ayuda a decidir: si tres ficheros se llevan la mitad del total, probablemente sobren.

## Comprimir con Tree-sitter

Con `--compress`, Repomix usa **Tree-sitter** (un analizador sintáctico que entiende muchos lenguajes) para quedarse con los elementos clave del código (clases, funciones, interfaces, firmas) y quitar los cuerpos de las implementaciones. El resultado conserva la **forma** del proyecto con muchos menos tokens.

```bash
repomix --compress
```

Lo que se pierde es precisamente el **cómo**: la lógica dentro de cada función. Por eso:

| Pregunta | ¿Sirve el paquete comprimido? |
|---|---|
| ¿Qué módulos hay y cómo se relacionan? | Sí |
| ¿Qué métodos tiene esta clase y con qué parámetros? | Sí |
| ¿Por qué falla este cálculo? | No: hace falta el cuerpo de la función |
| ¿Dónde se llama a `cobrar`? | No: las llamadas están en los cuerpos |

> 🔎 **Investiga tú:** la [documentación del servidor MCP de Repomix](https://repomix.com/guide/mcp-server) dice que la compresión reduce los tokens «~70 %», pero no explica cómo lo mide, y la [guía de compresión](https://repomix.com/guide/code-compress) no da cifra (consultado el 4 de diciembre de 2026). No tomes ese número como dato: mide la reducción con tu propio repositorio en la práctica.

## Repomix como servidor MCP

Repomix también funciona como servidor MCP con `repomix --mcp`. Así el agente puede pedirle que empaquete un directorio o un repositorio remoto y luego **buscar dentro del paquete** en lugar de leerlo entero. Entre sus herramientas están `pack_codebase`, `pack_remote_repository`, `read_repomix_output` y `grep_repomix_output`.

Para registrarlo en Claude Code, la documentación del proyecto indica:

```bash
claude mcp add repomix -- npx -y repomix --mcp
```

En modo MCP no edita código: es una herramienta de **lectura**, útil para preguntas de conjunto o para estudiar un repositorio ajeno sin clonarlo.

## Puntos clave

- Repomix empaqueta el repositorio en un fichero con estructura, contenido y recuento de tokens.
- Respeta `.gitignore` y permite `--include`, `--ignore` y repositorios remotos con `--remote`.
- Pasa Secretlint para dejar fuera credenciales conocidas, pero revisa siempre qué compartes.
- `--compress` conserva firmas y estructura con Tree-sitter y quita los cuerpos: sirve para entender la forma, no la lógica.
- Empaquetar no ahorra tokens por sí mismo: ahorra si filtras y comprimes.
- Como servidor MCP (`--mcp`), el agente empaqueta y busca dentro del paquete.

## Referencias

- [Repomix](https://github.com/yamadashy/repomix), README.
- [Tree-sitter](https://tree-sitter.github.io/tree-sitter/).

## Práctica: empaquetar y comprimir un repositorio en un contenedor

**Objetivo:** empaquetar un repositorio con Repomix dentro de un contenedor, comparar el recuento de tokens con y sin compresión, y ver qué se pierde al comprimir.

> Los comandos salen de la documentación oficial de Repomix (consultada el 2026-11-28) y no se han ejecutado al escribir la lección: comprobar que funcionan, y corregirlos si la herramienta ha cambiado, forma parte de la práctica.

### 1. Preparar un repositorio de prueba

Usa uno tuyo o clona uno pequeño y público:

```bash
mkdir -p ~/lab-contexto && cd ~/lab-contexto
git clone --depth 1 https://github.com/yamadashy/repomix repo-prueba
```

### 2. Opción A: la imagen oficial

Repomix publica una imagen de contenedor. Monta el repositorio en `/app`:

```bash
cd ~/lab-contexto/repo-prueba
docker run -v .:/app -it --rm ghcr.io/yamadashy/repomix
docker run -v .:/app -it --rm ghcr.io/yamadashy/repomix --compress -o repomix-comprimido.xml
```

### 3. Opción B: tu propia imagen

Si prefieres fijar la versión y controlar el entorno, crea `Dockerfile` en `~/lab-contexto`:

```dockerfile
FROM node:22-slim
# Fija la versión que pruebes (consulta la última con: npm view repomix version)
RUN npm install -g repomix
WORKDIR /repo
ENTRYPOINT ["repomix"]
```

Y un script `empaquetar.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
REPO="${1:?uso: ./empaquetar.sh <ruta-del-repositorio>}"
docker build -t lab-repomix .
docker run --rm -v "$(realpath "$REPO")":/repo lab-repomix -o /repo/salida-completa.xml
docker run --rm -v "$(realpath "$REPO")":/repo lab-repomix --compress -o /repo/salida-comprimida.xml
ls -lh "$REPO"/salida-*.xml
```

```bash
chmod +x empaquetar.sh && ./empaquetar.sh repo-prueba
```

### 4. Qué observar

1. Al terminar, Repomix muestra un resumen con el **total de tokens** y los ficheros que más pesan. Apunta el total con y sin `--compress`.
2. Abre los dos XML y busca la misma función: en el comprimido debería aparecer su firma, pero no su cuerpo.
3. Repite con `--include` para quedarte solo con el código fuente (por ejemplo, `--include "src/**"`) y compara.

### 5. Preguntas para comprobar lo aprendido

- ¿Qué porcentaje de tokens te ahorró `--compress` en tu repositorio? ¿Se parece a la cifra de la documentación?
- ¿Podrías averiguar con el paquete comprimido dónde se llama a una función concreta? ¿Por qué?
- ¿Qué ficheros dejó fuera Secretlint, si dejó alguno?

**Solución orientativa:** el ahorro depende de cuánto código hay dentro de los cuerpos frente a declaraciones, comentarios y documentación. Las llamadas a una función están dentro de otros cuerpos, así que el paquete comprimido no sirve para encontrarlas: para eso están las estrategias de las lecciones siguientes.
