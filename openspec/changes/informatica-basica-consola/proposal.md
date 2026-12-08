## Why

El 2026-12-08 la biblioteca `conocimiento` se integró en este repositorio y se archivó: «Informática Básica» se escribe ya
aquí. La consola de la biblioteca, que dejó de estar desplegada el 2026-12-05, tenía tres funciones que la consola de
este repositorio no tiene. Para que no se pierdan, se proponen aquí; ninguna se ha implementado.

## What Changes

- **Mapa de temas** (`/c/informatica-basica/mapa-temas`): grafo de los temas escritos y planificados
  (`planificados.yaml`), colocados por niveles de requisitos, con el progreso del usuario y lo que abre cada tema. Sin
  JavaScript, la misma información como lista por niveles.
- **Examen del tema**: en cada tema con preguntas de repaso, un examen de 20 preguntas al azar de todas sus lecciones (o
  todas si hay menos). El tema queda aprobado con **más** de un 60 % de aciertos; el mapa lo marca y muestra en
  «Puedes empezar ya» los temas cuyos requisitos están aprobados.
- **Marca «en revisión»**: los temas con `estado: en-revision` en su `tema.yaml` se señalan en el índice del curso, en
  el del tema y en el mapa, para que quien estudia sepa que falta la revisión independiente.
- Fuera de alcance: los ejercicios de escribir y ejecutar código, que tienen su propio cambio (`ejecucion-codigo`).

## Capabilities

### New Capabilities

- `mapa-de-temas`: grafo de temas escritos y planificados con sus requisitos y el progreso del usuario.
- `examen-del-tema`: examen por tema y criterio de aprobado.
- `temas-en-revision`: aviso de los temas pendientes de revisión independiente.

### Modified Capabilities

<!-- Ninguna. -->

## Impact

- `app/content.py` (estado, temas planificados y grafo de requisitos), `app/routes/course.py` y `app/routes/quiz.py`
  (modo `examen-tema`), `app/stats.py` (aprobados), plantillas del curso y del módulo, `app/static/` (dibujo del grafo,
  sin JavaScript en línea por la CSP).
- Modelo de datos: el modo nuevo del intento. Posible migración si hace falta guardar el aprobado.
- Referencia: los requisitos `mapa` y `examen` de la biblioteca archivada (`monghithub/conocimiento`,
  `openspec/specs/mapa` y `openspec/specs/examen`), que esta propuesta adapta.
- Documentación: `docs/consola.md` y `CHANGELOG.md`.
