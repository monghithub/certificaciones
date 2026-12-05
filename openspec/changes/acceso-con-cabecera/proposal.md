## Why

El responsable lo pidió el 2026-12-04: en atlas ya entra con su cuenta de Google en `oauth2-proxy` antes de llegar a la consola, y después la consola le vuelve a pedir usuario y contraseña. Traefik ya pasa a la consola el correo identificado en la cabecera `X-Auth-Request-Email`.

## What Changes

- **Correo en cada usuario** (opcional y único), editable desde la administración. Migración 0008.
- **Entrada por cabecera:** con `ACCESO_CABECERA_EMAIL=<nombre de la cabecera>`, quien llega sin sesión y con un correo que coincide con un usuario activo entra sin contraseña. Desactivado por defecto: sin un proxy que ponga la cabecera, cualquiera podría inventarla.
- **Salir y cambiar de usuario:** al salir se suspende la entrada automática en ese navegador; la página de acceso ofrece volver a entrar con el correo identificado o con otra cuenta y su contraseña.
- Quien entra por la cabecera no tiene que cambiar la contraseña inicial: no la usa.
- Configuración en atlas: la variable y el correo del responsable en su usuario.

## Capabilities

### New Capabilities
- `acceso-con-cabecera`: identificación por el correo que pone un proxy de autenticación de confianza.

### Modified Capabilities
- Ninguna.

## Impact

`app/config.py`, `app/deps.py`, `app/routes/auth.py`, `app/routes/admin.py`, `app/models.py`, migración 0008, plantillas de acceso, menú y administración, `compose.yaml`, `docs/consola.md`, `docs/despliegue.md` y pruebas.
