## 1. Servidor

- [x] 1.1 Columna `marcadas` (JSON) en `Intento` y migración
- [x] 1.2 `POST /{iid}/marcar` (alternar, con CSRF y comprobando el plazo)
- [x] 1.3 `responder`: en el simulacro sin corrección, actualizar la respuesta existente
- [x] 1.4 `GET /{iid}/revision` y `finalizar` desde la revisión, con confirmación

## 2. Interfaz

- [x] 2.1 `pregunta.html`: casilla «Marcar para revisar», indicador de marcada y enlace a la revisión
- [x] 2.2 `revision.html`: cuadrícula de estados con filtros y botón «Entregar»
- [x] 2.3 Resultado: marca junto a las preguntas que estaban marcadas

## 3. Pruebas y documentación

- [x] 3.1 pytest: marcar y desmarcar, cambio de respuesta en el simulacro sí y en los demás modos no, plazo vencido, revisión, CSRF
- [x] 3.2 `docs/consola.md`, CHANGELOG y journal
- [ ] 3.3 Commit, push y PR; archivo del cambio
