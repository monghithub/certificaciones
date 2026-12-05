## Why

El responsable decidió el 2026-12-05 que la revisión del contenido publicado se haga a partir de lo que comunican los usuarios: «deja un icono donde se puedan reportar incidencias y que estas se queden apuntadas para su revisión, tiene que poder acceder una sesion de claude a las incidencias para ir recogiendolas y corregirlas».

## What Changes

- Botón 🚩 en la cabecera de cada página para comunicar un error, con la página, la pregunta y el texto seleccionado.
- «Mis incidencias» para cada usuario, con el estado y la nota de cierre.
- Revisión en la administración.
- Orden `python -m app.incidencias` y skill `incidencias` para que una sesión de Claude las recoja, las corrija y las cierre.

## Capabilities

### New Capabilities

- `incidencias`: comunicar, seguir, revisar y cerrar incidencias.

## Impact

Migración 0009 (tabla `incidencia`), `app/incidencias.py`, `app/routes/incidencias.py`, plantillas, `app.js`, `contenido.css`, `docs/consola.md`, `AGENTS.md` y `.claude/skills/incidencias/`.
