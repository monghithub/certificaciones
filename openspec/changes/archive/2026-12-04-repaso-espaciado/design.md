## Decisiones

- **Leitner y no SM-2.** SM-2 necesita una nota de dificultad por respuesta, que la consola no pide. Leitner solo necesita acierto o fallo, que ya se guarda. Intervalos por caja: 1→1 día, 2→3, 3→7, 4→15 y 5→30. Un fallo devuelve la pregunta a la caja 1 y la programa para el día siguiente.
- **Sin tabla nueva.** La caja y la fecha de la siguiente vez se recalculan recorriendo las respuestas del usuario en el curso, en orden. Con miles de respuestas por usuario sigue siendo una consulta. Si un día hiciera falta, se guardaría en caché.
- **Un acierto el mismo día no sube dos cajas.** Solo cuenta la primera respuesta de cada pregunta y día. Así no se sube de caja repitiendo la pregunta varias veces seguidas.
- **Tamaño del test:** como en los demás modos, `n` entre 1 y 100. Las preguntas que más se han pasado de su fecha salen primero.
- **Fecha:** se usa `respondida`, que se rellena al responder. En las filas antiguas se toma `intento.inicio`.

## Riesgos

- La migración toca una tabla con datos: la columna admite nulos y no se rellena por lotes; el cálculo usa la fecha del intento si falta.
