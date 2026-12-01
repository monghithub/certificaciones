# Un proyecto moderno

## Objetivos de aprendizaje

- **1.1** Conocer el ciclo de versiones de Python.
- **1.2** Crear y gestionar un proyecto con uv y `pyproject.toml`.
- **1.3** Reproducir el mismo entorno con el fichero de bloqueo.
- **1.4** Revisar el código con ruff y mypy.

Todo el código del tema se ha ejecutado con **Python 3.15.2**, uv 0.13, FastAPI 0.165, Pydantic 2.14 y SQLAlchemy 2.1.

## Versiones de Python

Sale una versión nueva **cada año, en octubre** (PEP 602). Cada una pasa por fases: dos años de correcciones de errores, después solo correcciones de seguridad, y fin de vida **cinco años** después de publicarse.

| Versión | Publicación | Fin de vida |
|---|---|---|
| 3.12 | Octubre de 2023 | Octubre de 2028 |
| 3.13 | Octubre de 2024 | Octubre de 2029 |
| 3.14 | Octubre de 2025 | Octubre de 2030 |
| 3.15 | Octubre de 2026 | Octubre de 2031 |

A diferencia de Java, no hay versiones LTS: todas tienen el mismo ciclo. Para un servicio nuevo, elige una versión reciente cuyas dependencias ya la soporten.

## uv y pyproject.toml

**uv** reúne en una herramienta lo que antes hacían `pip`, `venv`, `pip-tools` y `pyenv`: instala la versión de Python, crea el entorno y gestiona las dependencias.

```bash
uv init --app --name tienda --python 3.15 .
uv add fastapi pydantic-settings sqlalchemy uvicorn
uv add --dev pytest httpx ruff mypy
uv run pytest
```

Las dependencias quedan en **`pyproject.toml`**, el fichero estándar del proyecto:

```toml
[project]
name = "tienda"
requires-python = ">=3.15"
dependencies = [
    "fastapi>=0.165.0",
    "pydantic-settings>=2.16.3",
    "sqlalchemy>=2.1.9",
    "uvicorn>=0.54.0",
]

[dependency-groups]
dev = ["httpx>=0.28.1", "mypy>=2.4.1", "pytest>=9.2.0", "ruff>=0.17.6"]
```

Las herramientas de desarrollo van en un **grupo aparte** (`dev`) y no se instalan en producción.

## El fichero de bloqueo

`pyproject.toml` dice qué versiones se **aceptan** (`>=0.165.0`); **`uv.lock`** fija las versiones **exactas** de todas las dependencias, también las indirectas. Se sube al repositorio, y así el portátil, la CI y la imagen de producción instalan lo mismo.

`uv run` y `uv sync` actualizan el bloqueo si ha quedado desfasado. En la CI y al construir la imagen se usa **`--locked`**: si el bloqueo no coincide con `pyproject.toml`, uv da un error en lugar de cambiarlo.

## ruff y mypy

- **ruff** analiza el estilo y los errores comunes, y formatea. En el ejemplo detectó los imports sin ordenar (`I001`) y los corrigió con `ruff check --fix`.
- **mypy** comprueba los **tipos** sin ejecutar el código. Python no comprueba las anotaciones al ejecutar; mypy sí.

Ambos se ejecutan en la CI: un error de tipos o de estilo detiene la integración, igual que una prueba que falla.

## Puntos clave

- Python publica una versión cada octubre, con soporte durante cinco años; no hay LTS.
- uv crea el proyecto, instala Python y gestiona las dependencias en `pyproject.toml`.
- `uv.lock` fija las versiones exactas; en la CI, `--locked` impide que cambie sin querer.
- Las herramientas de desarrollo van en el grupo `dev`.
- ruff revisa y formatea; mypy comprueba los tipos.

## Referencias

- Python, [Status of Python versions](https://devguide.python.org/versions/).
- uv, [Projects](https://docs.astral.sh/uv/concepts/projects/) y [Locking and syncing](https://docs.astral.sh/uv/concepts/projects/sync/).
- Python Packaging, [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
- [Ruff](https://docs.astral.sh/ruff/) y [mypy](https://mypy.readthedocs.io/en/stable/).
