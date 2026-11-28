# OpenID Connect

## Objetivos de aprendizaje

- **5.1** Explicar qué añade OpenID Connect a OAuth 2.0.
- **5.2** Distinguir el ID token del token de acceso.
- **5.3** Validar un ID token, incluido el `nonce`.
- **5.4** Usar el descubrimiento y el endpoint userinfo.

## Qué añade

**OpenID Connect** (OIDC) es una capa de identidad sobre OAuth 2.0. Con el mismo flujo de código, añadiendo el scope **`openid`**, el cliente recibe además un **ID token**: un JWT que le dice **quién** ha iniciado sesión, **cuándo** y **ante qué proveedor**. Otros scopes estándar piden más datos del usuario: `profile` (nombre), `email`, `address` y `phone`.

## ID token frente a token de acceso

| | ID token | Token de acceso |
|---|---|---|
| Para quién | El **cliente** | La **API** (servidor de recursos) |
| Responde a | ¿Quién es el usuario? | ¿Qué puede hacer este cliente? |
| `aud` en la prueba | `web-tienda` (el cliente) | `account` (una API) |
| Formato | Siempre JWT | Depende del proveedor |
| ¿Se envía a las API? | **No** | Sí |

ID token de la prueba con Keycloak:

```json
{
  "iss": "http://127.0.0.1:18180/realms/tienda",
  "aud": "web-tienda",
  "sub": "b936297f-7cd7-4905-aa05-bc913d297070",
  "nonce": "AlhBQxOT-A2NMD2gF7FP6Q",
  "email": "ana@example.com",
  "name": "Ana García",
  "azp": "web-tienda"
}
```

Para identificar al usuario de forma estable, usa **`iss` + `sub`**, no el correo: el correo puede cambiar o reasignarse.

## Validar el ID token

Además de la firma, `iss` y `exp`, el cliente comprueba:

- **`aud`** contiene su propio `client_id`.
- **`nonce`** es el valor aleatorio que el cliente envió en la petición de autorización. Así se asegura de que el token se emitió para **esta** petición y no se está reutilizando uno capturado en otra (ataque de repetición). En la prueba, el `nonce` del ID token coincidía con el enviado.

## Descubrimiento y userinfo

Cada proveedor publica su configuración en una URL fija, `/.well-known/openid-configuration`: el emisor, los endpoints (autorización, tokens, userinfo, JWKS), los flujos y los métodos de PKCE que soporta. Las bibliotecas cliente solo necesitan la URL del emisor y descubren el resto. En Keycloak:

```text
http://127.0.0.1:18180/realms/tienda/.well-known/openid-configuration
```

El endpoint **userinfo** devuelve los datos del usuario a quien presenta un token de acceso válido. En la prueba devolvió `sub`, `name`, `preferred_username`, `given_name`, `family_name`, `email` y `email_verified`.

## Iniciar y cerrar sesión

- **Inicio de sesión único (SSO):** si el usuario ya tiene sesión en el proveedor, la siguiente aplicación que le pida autenticarse recibe un código sin que tenga que volver a escribir la contraseña.
- **Cierre de sesión:** cerrar la sesión de la aplicación no cierra la del proveedor. OIDC define cómo pedirlo (*RP-Initiated Logout*) y cómo avisar a otras aplicaciones (*back-channel logout*).

## Puntos clave

- OIDC es identidad sobre OAuth 2.0: el scope `openid` añade un ID token.
- El ID token es para el cliente; el token de acceso, para la API. No envíes el ID token a las API.
- Identifica al usuario con `iss` + `sub`, no con el correo.
- Valida el ID token: firma, `iss`, `aud` (tu cliente), `exp` y `nonce`.
- `/.well-known/openid-configuration` publica los endpoints; userinfo devuelve los datos del usuario.

## Referencias

- OpenID Foundation, [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html).
- OpenID Foundation, [OpenID Connect Discovery 1.0](https://openid.net/specs/openid-connect-discovery-1_0.html).
- Keycloak, [Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html).
