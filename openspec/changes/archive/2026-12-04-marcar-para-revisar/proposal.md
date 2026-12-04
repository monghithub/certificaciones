## Why

El responsable eligió esta mejora el 2026-12-04, de una lista de propuestas para la consola. En el examen real de AWS se pueden marcar preguntas, revisar las marcadas y las que faltan, y cambiar respuestas antes de entregar. Hoy el simulacro de la consola deja responder cada pregunta una sola vez y no tiene pantalla de revisión, así que no entrena la gestión del tiempo del examen.

## What Changes

- **Marcar para revisar:** una casilla en cada pregunta del simulacro que el estudiante puede marcar y desmarcar, haya respondido o no.
- **Cambiar la respuesta:** en el simulacro sin modo estudio, se puede cambiar una respuesta hasta entregar o hasta que se acabe el tiempo. Se guarda la última. En el modo estudio, y en los demás tests, la respuesta sigue siendo definitiva, porque la corrección se ve al momento.
- **Pantalla de revisión** antes de entregar: la lista de todas las preguntas con su estado (respondida, sin responder o marcada). Cada una enlaza a su pregunta, y hay filtros «Sin responder» y «Marcadas». «Finalizar» pasa por esta pantalla y pide confirmación si quedan preguntas sin responder o marcadas.
- El cronómetro no cambia. Las marcas no cuentan en la nota y aparecen en el resultado.
- Documentación y pruebas.

## Capabilities

### New Capabilities
- `marcar-para-revisar`: marcas, cambio de respuesta y pantalla de revisión en el simulacro.

### Modified Capabilities
- `quiz-engine`: el simulacro sin modo estudio admite cambiar la respuesta antes de entregar.

## Impact

- Código: `app/models.py` y migración (`intento.marcadas`, JSON con los ids), `app/routes/quiz.py` (`POST /{iid}/marcar`, `GET /{iid}/revision`, responder sustituye en el simulacro), `pregunta.html` y `revision.html` (nueva), `app.css`.
- Git: rama `feat/marcar-para-revisar` con PR a `main`.
