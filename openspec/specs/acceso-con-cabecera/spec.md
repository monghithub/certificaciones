# acceso-con-cabecera Specification

## Purpose

Entrada en la consola con el correo que identifica un proxy de autenticación, creada al archivar el cambio acceso-con-cabecera (2026-12-05).

## Requirements

### Requirement: Entrar con el correo del proxy
Con `ACCESO_CABECERA_EMAIL` configurada, una petición sin sesión válida cuya cabecera indicada trae el correo de un usuario activo SHALL abrir la sesión de ese usuario sin pedir contraseña. Sin la variable, la cabecera SHALL ignorarse.

#### Scenario: Correo vinculado
- **WHEN** llega una petición sin sesión con `X-Auth-Request-Email: ana@example.com` y `ana` tiene ese correo
- **THEN** entra como `ana`

#### Scenario: Correo desconocido o variable sin configurar
- **WHEN** el correo no es de ningún usuario activo, o la variable no está configurada
- **THEN** se muestra la página de acceso

### Requirement: Salir
Al salir, la entrada por la cabecera SHALL suspenderse en ese navegador hasta que el usuario elija volver a entrar con su correo o entre con contraseña.

#### Scenario: Salir y volver
- **WHEN** el usuario sale y abre la consola
- **THEN** ve la página de acceso con la opción de entrar con su correo

### Requirement: Correo del usuario
El administrador SHALL poder asignar a cada usuario un correo opcional y único.

#### Scenario: Correo repetido
- **WHEN** el administrador asigna un correo que ya tiene otro usuario
- **THEN** se rechaza con un aviso
