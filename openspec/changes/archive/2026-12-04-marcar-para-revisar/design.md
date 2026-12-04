## Decisiones

- **Las marcas se guardan en `intento.marcadas`**, una lista JSON de ids de pregunta, para que sobrevivan a recargar o reanudar. Se cambian con un `POST` que lleva CSRF, como el resto de formularios. Sin JavaScript también funciona: la casilla va en el mismo formulario que la respuesta y hay un botón «Marcar» aparte.
- **Cambiar la respuesta solo en el simulacro sin corrección.** Allí `responder` actualiza la fila existente en lugar de ignorar el envío. En los demás modos el estudiante ya ha visto la solución, así que cambiarla falsearía las estadísticas y el calendario de repaso.
- **Navegación:** después de responder en el simulacro, se sigue yendo a la siguiente pregunta sin responder. Si no queda ninguna, se va a la pantalla de revisión.
- **Fuera de plazo:** las marcas y los cambios enviados después del tiempo no se registran, igual que hoy las respuestas.

## Riesgos

- Doble envío al cambiar una respuesta: la restricción única `(intento_id, pregunta_id)` se mantiene y la fila se actualiza.
