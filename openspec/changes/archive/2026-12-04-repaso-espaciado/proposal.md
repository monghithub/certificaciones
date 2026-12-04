## Why

El responsable eligió esta mejora el 2026-12-04, de una lista de propuestas para la consola. Hoy «Repetir falladas» solo mira la última respuesta de cada pregunta. Una pregunta acertada una vez no vuelve nunca, aunque se olvide, y una fallada vuelve en cuanto se pide, aunque se acabe de ver. Falta un criterio que diga **qué repasar hoy**.

## What Changes

- **«Para hoy»** en la página de tests: un modo nuevo, `espaciado`, con las preguntas de repaso y de examen que tocan hoy según su historial, y el número de pendientes en la portada del curso.
- **Calendario de cajas (Leitner):** cada pregunta tiene una caja, de la 0 a la 5. Un acierto la sube una caja y un fallo la devuelve a la 1. La pregunta vuelve a los 1, 3, 7, 15 y 30 días según la caja. Las preguntas nunca respondidas no entran: se estudian con los modos de siempre.
- **Fecha de cada respuesta:** la columna nueva `respondida` en `intento_respuesta`, con una migración. Las respuestas anteriores toman la fecha de inicio de su intento.
- Las preguntas del simulacro no entran, igual que en «Repetir falladas». Las respuestas del modo «Para hoy» cuentan en las estadísticas igual que las demás.
- Documentación (`docs/consola.md`, CHANGELOG, journal) y pruebas.

## Capabilities

### New Capabilities
- `repaso-espaciado`: modo «Para hoy» con calendario de cajas calculado sobre el historial de respuestas.

### Modified Capabilities
- `quiz-engine`: modo nuevo `espaciado`. Las respuestas guardan la fecha.

## Impact

- Código: `app/models.py` y migración `0005` (columna `respondida`), `app/stats.py` (cálculo de cajas y pendientes), `app/routes/quiz.py` (modo `espaciado`), `app/templates/tests_inicio.html` e `indice.html`.
- Sin cambios de contenido.
- Git: rama `feat/repaso-espaciado` con PR a `main`.
