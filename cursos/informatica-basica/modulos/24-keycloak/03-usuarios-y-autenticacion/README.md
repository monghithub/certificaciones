# Usuarios y autenticación

## Objetivos de aprendizaje

- **3.1** Gestionar el ciclo de vida de los usuarios con acciones requeridas y políticas de contraseña.
- **3.2** Añadir un segundo factor de autenticación.
- **3.3** Delegar el inicio de sesión en proveedores externos (intermediación de identidad).
- **3.4** Conectar un directorio LDAP o Active Directory (federación de usuarios).

## Ciclo de vida del usuario

Los usuarios se crean en la consola, con la API de administración, por registro propio (si el realm lo permite) o llegan de un proveedor externo o un directorio. Herramientas del día a día:

| Herramienta | Para qué |
|---|---|
| **Acciones requeridas** (*required actions*) | Obligar en el siguiente inicio de sesión a verificar el correo, cambiar la contraseña, configurar el segundo factor o aceptar condiciones |
| **Contraseña temporal** | Al crear un usuario, la contraseña puede marcarse como temporal: deberá cambiarla al entrar |
| **Políticas de contraseña** | Longitud mínima, historial, bloqueo de las más comunes; se configuran por realm |
| **Protección contra fuerza bruta** | Bloqueo temporal tras varios intentos fallidos |
| **Atributos** | Datos adicionales del usuario que se pueden llevar a los tokens con mapeadores |

En la prueba, el usuario se creó con `"temporary": false` en sus credenciales; con `true`, Keycloak le habría pedido cambiarla al primer inicio de sesión.

## Segundo factor

Keycloak permite exigir un **segundo factor**: códigos de un solo uso (OTP) con una aplicación como FreeOTP o Google Authenticator, o claves WebAuthn y *passkeys*. Se activa:

- para **un usuario**, con la acción requerida *Configure OTP*;
- para **todo el realm**, haciendo obligatorio el paso OTP en el **flujo de autenticación** del navegador.

Los **flujos de autenticación** de Keycloak son configurables: definen qué pasos sigue un inicio de sesión (formulario, OTP, condiciones por rol o por cliente) y en qué orden.

## Intermediación de identidad

Con la **intermediación de identidad** (*identity brokering*), el usuario inicia sesión en Keycloak **con otro proveedor**: Google, GitHub, Microsoft Entra ID u otro Keycloak, por OIDC o SAML. Keycloak hace de cliente de ese proveedor y emite **sus propios tokens** a tus aplicaciones, que no tienen que integrarse con cada proveedor por separado.

Casos típicos: «Entrar con Google» en una tienda, o que los empleados entren con su cuenta corporativa de Entra ID a aplicaciones gestionadas en Keycloak. Con los **mapeadores del proveedor** se importan atributos o se asignan roles según los datos que llegan.

## Federación de usuarios

La **federación de usuarios** conecta Keycloak a un directorio existente, como **LDAP** o **Active Directory**, sin migrar las cuentas: Keycloak valida las contraseñas contra el directorio y puede importar o sincronizar los usuarios y sus grupos. El directorio sigue siendo la fuente de verdad, y Keycloak añade OIDC, SSO y segundo factor encima.

| | Intermediación de identidad | Federación de usuarios |
|---|---|---|
| Con qué se conecta | Otro **proveedor de identidad** (OIDC, SAML) | Un **directorio** (LDAP, Active Directory) |
| Quién muestra la pantalla de inicio de sesión | El proveedor externo | Keycloak |
| Quién comprueba la contraseña | El proveedor externo | El directorio, a través de Keycloak |

## Puntos clave

- Las acciones requeridas fuerzan pasos en el siguiente inicio de sesión: verificar correo, cambiar contraseña, configurar OTP.
- Configura políticas de contraseña y protección contra fuerza bruta en cada realm.
- El segundo factor (OTP, WebAuthn) se exige por usuario o en el flujo de autenticación del realm.
- La intermediación de identidad delega el inicio de sesión en otro proveedor; Keycloak emite sus propios tokens.
- La federación conecta un directorio LDAP o Active Directory sin migrar usuarios.

## Referencias

- Keycloak, [Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html): usuarios, flujos de autenticación, OTP y WebAuthn.
- Keycloak, [Identity brokering](https://www.keycloak.org/docs/latest/server_admin/index.html#_identity_broker).
- Keycloak, [User storage federation](https://www.keycloak.org/docs/latest/server_admin/index.html#_user-storage-federation).
