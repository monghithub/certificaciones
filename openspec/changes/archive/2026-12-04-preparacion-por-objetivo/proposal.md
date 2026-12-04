## Why

El responsable eligió esta mejora el 2026-12-04, de una lista de propuestas para la consola. Las estadísticas llegan a dominio y a tarea, pero los cursos se escriben contra los **objetivos oficiales** (`N.M.K`), y cada pregunta ya guarda su objetivo. El estudiante no puede ver qué objetivos domina, cuáles flojean y cuáles no ha practicado nunca, ni practicar uno en concreto.

## What Changes

- **Preparación por objetivo** en «Mis estadísticas»: una tabla con cada objetivo oficial del curso, su descripción (del mapa de cobertura), las preguntas respondidas, el porcentaje de aciertos en sus últimas respuestas y su estado. El estado es «sin practicar», «flojo» (menos del 70 %), «en progreso» o «dominado» (al menos el 80 % con 4 respuestas o más). Se puede ordenar por estado y agrupar por dominio.
- **Lista de prioridades:** los 5 objetivos más flojos y los que no se han practicado nunca, cada uno con un enlace a su sección de teoría (mapa de cobertura) y un botón **«Practicar este objetivo»**.
- **Modo `objetivo`** en los tests: preguntas de repaso y de examen de ese objetivo, primero las de repaso si el objetivo está sin practicar o flojo. El simulacro no entra.
- Los umbrales son orientativos y se explican en la página. Documentación y pruebas.

## Capabilities

### New Capabilities
- `preparacion-por-objetivo`: estado por objetivo oficial y práctica dirigida a un objetivo.

### Modified Capabilities
- `progress-stats`: nuevo desglose por objetivo.
- `quiz-engine`: nuevo modo `objetivo`.

## Impact

- Código: `app/stats.py` (desglose por objetivo con el objetivo de cada pregunta desde `contenido`), `app/content.py` y `curso/cobertura.py` (descripción de cada objetivo desde el mapa de cobertura), `app/routes/stats.py` y `quiz.py`, `estadisticas.html`.
- Sin migración: el objetivo se obtiene del contenido a partir del id de pregunta.
- Git: rama `feat/preparacion-por-objetivo` con PR a `main`.
