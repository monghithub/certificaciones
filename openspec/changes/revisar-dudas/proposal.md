## Why

El responsable pide, como administrador, «revisar las preguntas realizadas y poder borrar las que considere». Hoy cada administrador solo ve sus propias dudas en «Mis dudas», curso a curso, y no hay forma de borrar una conversación.

## What Changes

- **Página «Dudas» en la administración** (`/admin/dudas`): todas las conversaciones de todos los usuarios y cursos, de la más reciente a la más antigua, con usuario, curso, pregunta, primer mensaje, número de mensajes, estado y fecha. Filtros por curso, usuario y estado.
- **Detalle de solo lectura** de cada conversación: la pregunta del curso y todos los mensajes, sin panel para escribir (el administrador revisa, no contesta en nombre de otro).
- **Borrar una conversación** desde el listado o el detalle, con confirmación. Se borra entera, con todos sus mensajes; también si tiene una duda en cola o en curso (la respuesta que llegue después se descarta).
- **Olvidar lo borrado en el trabajador:** la consola anota cada borrado y el trabajador, al pedir trabajo, recibe la lista y quita de su caché las respuestas de esa conversación y su sesión de Claude. Así una respuesta borrada no se reutiliza para otra duda parecida.
- **Fuera de este cambio:** borrar mensajes sueltos dentro de una conversación (Claude seguiría recordándolos en su sesión), editar respuestas y deshacer un borrado (queda la copia diaria).

## Capabilities

### Modified Capabilities
- `consultas-claude`: revisión y borrado de conversaciones por los administradores, y olvido en el trabajador.

## Impact

- Consola: rutas y plantillas de administración, tabla nueva de borrados pendientes de olvidar (migración de Alembic), endpoints de la API interna y enlace «Dudas» en el menú de administración.
- Trabajador: guarda en la caché el id de la conversación y el de la sesión; al recibir borrados quita esas entradas, y las antiguas sin id por curso, pregunta y texto, y borra el fichero de la sesión.
- Pruebas de rutas, API, migración y trabajador. Sin cambios en el despliegue.
