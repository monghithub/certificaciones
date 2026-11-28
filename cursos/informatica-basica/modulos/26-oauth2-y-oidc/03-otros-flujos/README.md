# Otros flujos y los que ya no se usan

## Objetivos de aprendizaje

- **3.1** Usar las credenciales de cliente para la comunicación de servicio a servicio.
- **3.2** Renovar el acceso con refresh tokens y su rotación.
- **3.3** Conocer el flujo de dispositivo para equipos sin teclado.
- **3.4** Explicar por qué no se deben usar el flujo implícito ni el de contraseña.

## Credenciales de cliente: servicio a servicio

Cuando **no hay usuario** (un servicio de pedidos que llama a la API de inventario), el cliente pide un token **en su propio nombre**, autenticándose con su identificador y su secreto:

```bash
curl -d grant_type=client_credentials \
     -d client_id=servicio-pedidos \
     -d client_secret=secreto-de-prueba \
     http://127.0.0.1:18180/realms/tienda/protocol/openid-connect/token
```

Solo para clientes **confidenciales**. En Keycloak, la respuesta incluyó `access_token` con una validez de 300 segundos y **ningún `refresh_token`**: cuando caduca, el servicio simplemente pide otro. Si el secreto puede sustituirse por algo más fuerte, mejor: autenticación con certificados (mTLS) o con una aserción JWT firmada.

## Refresh tokens

Los tokens de acceso duran poco (en la prueba, 300 segundos), para limitar el daño si se filtran. Para no pedir al usuario que vuelva a iniciar sesión, el cliente usa un **refresh token**:

```text
POST /token
grant_type=refresh_token&client_id=web-tienda&refresh_token=…
```

En la prueba, cada renovación devolvió un **refresh token nuevo**. Que el servidor invalide el anterior al usarlo (**rotación**) permite detectar el robo: si el refresh token antiguo vuelve a usarse, alguien lo copió. El RFC 9700 exige que los refresh tokens de los **clientes públicos** estén ligados al cliente que los recibió (*sender-constrained*) o usen rotación. En Keycloak, invalidar el anterior es una opción del realm que hay que activar.

## Flujo de dispositivo

Para televisores, consolas o herramientas de línea de comandos sin navegador cómodo (RFC 8628): el dispositivo muestra un código corto y una URL; el usuario la abre en el móvil, inicia sesión e introduce el código, mientras el dispositivo pregunta periódicamente si ya tiene token.

## Los que ya no se deben usar

| Flujo | Qué hacía | Por qué no | Sustituto |
|---|---|---|---|
| **Implícito** (`response_type=token`) | Devolvía el token directamente en la URL de redirección | El token queda expuesto en el navegador e historiales, y no se puede ligar al cliente. El RFC 9700 dice que los clientes **no deberían** usarlo | Flujo de código con PKCE |
| **Contraseña del propietario** (`grant_type=password`) | El cliente recogía el usuario y la contraseña y los enviaba al servidor | El cliente ve la contraseña, justo lo que OAuth quería evitar, e impide la autenticación multifactor. El RFC 9700 dice que **no debe** usarse | Flujo de código con PKCE |

Que un servidor los anuncie no significa que haya que usarlos: el documento de descubrimiento de Keycloak los lista en `grant_types_supported`, pero cada cliente decide si los permite. En la prueba, el cliente `web-tienda` los tenía desactivados y una petición con `grant_type=password` recibió `unauthorized_client: Client not allowed for direct access grants`.

## Puntos clave

- Credenciales de cliente: servicio a servicio, sin usuario, solo con clientes confidenciales.
- Los tokens de acceso duran poco; los refresh tokens permiten renovarlos sin volver a iniciar sesión.
- La rotación de refresh tokens permite detectar robos; el RFC 9700 la exige (o la vinculación al cliente) en los clientes públicos.
- El flujo de dispositivo sirve para equipos sin navegador cómodo.
- No uses el flujo implícito ni el de contraseña; desactívalos en los clientes.

## Referencias

- IETF, [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749), secciones 4.4 (credenciales de cliente) y 6 (refresh tokens).
- IETF, [RFC 8628: Device Authorization Grant](https://www.rfc-editor.org/rfc/rfc8628).
- IETF, [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700), secciones 2.1.2 y 2.4.
