# Clientes, mapeadores y tokens

## Objetivos de aprendizaje

- **2.1** Registrar clientes públicos, confidenciales y de servicio con los flujos justos.
- **2.2** Exigir PKCE y restringir las URI de redirección.
- **2.3** Añadir la audiencia de una API al token con un mapeador.
- **2.4** Ajustar la duración de los tokens y la rotación de refresh tokens.

## Tipos de cliente

En la prueba se registraron tres clientes, cada uno con solo lo que necesita:

| Cliente | Tipo | Flujos habilitados | Para qué |
|---|---|---|---|
| `web-tienda` | Público | Código de autorización (*standard flow*) con PKCE S256 | La SPA donde inician sesión los usuarios |
| `servicio-pedidos` | Confidencial, con cuenta de servicio | Credenciales de cliente | Un servicio que llama a otros sin usuario |
| `api-pedidos` | Confidencial, sin flujos | Ninguno | Representa a la API: define sus roles y su audiencia |

Las opciones relevantes de cada cliente:

| Opción en la consola | Qué controla |
|---|---|
| *Client authentication* | Si es confidencial (con secreto) o público |
| *Standard flow* | Flujo de código de autorización |
| *Direct access grants* | Flujo de contraseña del propietario. **Desactívalo**: el RFC 9700 lo prohíbe |
| *Service accounts* | Credenciales de cliente |
| *Valid redirect URIs* | URI de redirección permitidas. Exactas, sin comodines |
| *Proof Key for Code Exchange Code Challenge Method*, en los ajustes avanzados (atributo `pkce.code.challenge.method`) | Exigir PKCE y con qué método (S256) |

Con PKCE exigido, una petición sin `code_challenge` recibió `invalid_request`; con el flujo de contraseña desactivado, `grant_type=password` recibió `unauthorized_client`.

## La audiencia: el mapeador más olvidado

Por defecto, el token de acceso de Keycloak tenía `"aud": "account"`, la API de la cuenta del usuario. Una API que valide la audiencia (como debe) rechazaría ese token. Para que el token sea **para `api-pedidos`**, se añade al cliente `web-tienda` un **mapeador de audiencia**:

```json
{
  "name": "audiencia-api-pedidos",
  "protocol": "openid-connect",
  "protocolMapper": "oidc-audience-mapper",
  "config": {
    "included.client.audience": "api-pedidos",
    "access.token.claim": "true",
    "id.token.claim": "false"
  }
}
```

Después, el token de Ana tenía `"aud": ["api-pedidos", "account"]`. Los **mapeadores** también sirven para añadir grupos, atributos del usuario o claims fijos. Se pueden poner en el cliente o en un **client scope** reutilizable entre varios clientes.

## Duración de los tokens

Algunos valores de un realm recién creado en Keycloak 26.4, leídos con la API de administración:

| Ajuste | Valor por defecto | Qué controla |
|---|---|---|
| `accessTokenLifespan` | 300 s | Vida del token de acceso |
| `ssoSessionIdleTimeout` | 1800 s | Sesión inactiva antes de cerrarse |
| `revokeRefreshToken` | `false` | Si cada refresh token deja de valer al usarse (rotación estricta) |

Con `revokeRefreshToken` en `false`, cada renovación entrega un refresh token nuevo, pero **el anterior sigue valiendo**. Para clientes públicos, el RFC 9700 pide rotación o vincular el token al cliente, así que conviene activarlo.

## Puntos clave

- Registra cada aplicación como el tipo de cliente que es, con solo los flujos que usa.
- Desactiva *Direct access grants*; exige PKCE S256 en los clientes públicos; usa URI de redirección exactas.
- Representa cada API como un cliente con sus roles.
- Sin un mapeador de audiencia, el token no va dirigido a tu API y una validación correcta lo rechaza.
- Los tokens de acceso duran 300 s por defecto; activa `revokeRefreshToken` para la rotación estricta.

## Referencias

- Keycloak, [Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html): clientes, mapeadores y [audiencia](https://www.keycloak.org/docs/latest/server_admin/index.html#_audience).
- Keycloak, [Securing applications with OIDC](https://www.keycloak.org/securing-apps/oidc-layers).
- IETF, [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700).
