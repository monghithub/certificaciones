## Context

En atlas, el router de la consola usa el *middleware* `auth-admins`: Traefik consulta a `oauth2-proxy-admins` (Google) y copia en la petición las cabeceras `X-Auth-Request-User` y `X-Auth-Request-Email` de su respuesta, sustituyendo las que traiga el cliente.

## Decisions

- **Opt-in por variable** (`ACCESO_CABECERA_EMAIL`, nombre de la cabecera). Solo es seguro si todas las peticiones pasan por el proxy, que sobrescribe la cabecera. Queda un riesgo residual: un contenedor de la red `proxy` que llame directamente a la consola podría inventarla; en atlas todos son del responsable.
- **Correo en el usuario, no usuarios automáticos.** Solo entran por la cabecera los usuarios que el administrador ha vinculado a un correo; un correo desconocido ve el acceso normal.
- **Prioridad:** sesión válida → cabecera → acceso libre → página de acceso.
- **Salir** pone en la sesión `sin_cabecera`: si no, se volvería a entrar al instante. `POST /login/cabecera` lo quita.
- **Sin cambio de contraseña forzado** cuando se entra por la cabecera (la sesión guarda `origen=cabecera`).

## Risks / Trade-offs

- Si se activa la variable sin proxy delante, cualquiera entraría como cualquier usuario con correo: se documenta y queda desactivada por defecto.
