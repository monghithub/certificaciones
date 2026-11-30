# acceso-libre Specification

## Purpose
Entrada sin login con un usuario fijo, para despliegues en red local.
## Requirements

### Requirement: Acceso libre en red local
Si `ACCESO_LIBRE_USUARIO` nombra un usuario activo, una petición sin sesión SHALL quedar identificada como ese usuario sin pedir credenciales. Si la variable no está definida, o el usuario no existe o está desactivado, la consola SHALL exigir login como hasta ahora.

#### Scenario: Entrar sin login
- **WHEN** `ACCESO_LIBRE_USUARIO=admin` y alguien abre `/` sin sesión
- **THEN** ve «Mis cursos» como `admin`, sin pasar por `/login`

#### Scenario: Cambiar de usuario
- **WHEN** en modo libre se pulsa «Cambiar de usuario» y se entra con otra cuenta
- **THEN** la sesión es la de esa cuenta, con sus permisos, hasta que se sale de ella

#### Scenario: Por defecto
- **WHEN** la variable no está definida y alguien abre `/` sin sesión
- **THEN** se le redirige a `/login`

#### Scenario: Protecciones que se mantienen
- **WHEN** en modo libre se envía un formulario sin token CSRF
- **THEN** la consola lo rechaza
