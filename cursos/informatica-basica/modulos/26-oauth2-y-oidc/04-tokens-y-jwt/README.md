# Tokens y JWT

## Objetivos de aprendizaje

- **4.1** Describir la estructura de un JWT y qué garantiza su firma.
- **4.2** Validar un token de acceso en una API: firma, emisor, audiencia y caducidad.
- **4.3** Comparar la validación local (JWKS) con la introspección.
- **4.4** Enviar y guardar tokens de forma segura.

## Anatomía de un JWT

Un **JWT** (*JSON Web Token*, RFC 7519) son tres partes en base64url separadas por puntos: `cabecera.carga.firma`.

Cabecera de un token de acceso de Keycloak:

```json
{"alg": "RS256", "typ": "JWT", "kid": "mikwo6dIu3EYJJVus_lWHaweJVL6RlQDqjZx9ZEQyGM"}
```

Parte de su carga (*claims*); las fechas se muestran con valores de ejemplo:

```json
{
  "iss": "http://127.0.0.1:18180/realms/tienda",
  "aud": "account",
  "azp": "web-tienda",
  "scope": "openid email profile",
  "realm_access": {"roles": ["cliente", "offline_access", "uma_authorization", "default-roles-tienda"]},
  "exp": 1795043234, "iat": 1795042934
}
```

| Claim | Significado |
|---|---|
| `iss` | Emisor: qué servidor de autorización lo firmó |
| `sub` | Sujeto: identificador estable del usuario (o del cliente) |
| `aud` | Audiencia: para qué API está pensado |
| `exp`, `iat` | Caducidad y emisión, en segundos desde 1970 (aquí, 300 segundos de diferencia) |
| `azp` | Cliente al que se emitió |
| `scope` | Permisos concedidos |

**Firmado no es cifrado.** Cualquiera que tenga el token puede decodificar la carga con base64 y leerla. No pongas datos sensibles en un JWT. La firma garantiza que **nadie lo ha modificado**: en la prueba, al cambiar los roles de la carga a `admin` y reenviar el token con la firma original, Keycloak respondió **401**.

## Validar un token en la API

Una API que recibe `Authorization: Bearer <token>` debe comprobar, como mínimo:

1. **La firma**, con la clave pública del emisor. El servidor publica sus claves en el **JWKS** (`jwks_uri`); el `kid` de la cabecera dice cuál usar. En la prueba, el JWKS de Keycloak tenía una clave `RS256` para firmar (`use: sig`) y otra para cifrar.
2. **El algoritmo esperado.** Fija en la API los algoritmos que aceptas (por ejemplo, RS256). No te fíes del `alg` que dice el propio token: el RFC 8725 recoge ataques que aprovechan esa confianza, como aceptar `none`.
3. **`iss`**: es el emisor de confianza.
4. **`aud`**: el token está pensado para esta API. Si no se comprueba, un token emitido para otra API también entraría.
5. **`exp`** (y `nbf` si existe): no ha caducado, con un pequeño margen para desfases de reloj.
6. **Los permisos** (`scope`, roles) necesarios para la operación concreta.

Los frameworks lo hacen por ti con la configuración adecuada (en Spring Security, `spring.security.oauth2.resourceserver.jwt.issuer-uri`), pero hay que configurar la audiencia y los permisos.

## Validación local o introspección

| | Validación local (JWT + JWKS) | Introspección (RFC 7662) |
|---|---|---|
| Cómo | La API comprueba la firma con la clave pública | La API pregunta al servidor si el token está activo |
| Coste | Sin llamada de red por petición (las claves se guardan en caché) | Una llamada por petición (o caché) |
| Revocación | No se entera hasta que el token caduca | Se entera al instante |
| Tokens opacos | No sirven | Sí sirven |

Por eso los tokens de acceso duran poco: con validación local, un token revocado sigue siendo aceptado hasta su caducidad. En la prueba, la introspección de un token válido devolvió `active: true`, con el usuario y el cliente; tras revocarlo, `active: false`.

## Enviar y guardar tokens

- Envía el token en la cabecera `Authorization: Bearer …` (RFC 6750), **nunca en la URL**: las URL quedan en historiales, registros y la cabecera `Referer`.
- Usa siempre **HTTPS**: un token de portador (*bearer*) lo puede usar quien lo tenga.
- En el navegador, guardar tokens en `localStorage` los expone a cualquier script inyectado (XSS). Para aplicaciones web, un patrón cada vez más recomendado es el ***backend for frontend*** (BFF): el servidor guarda los tokens y el navegador solo tiene una cookie de sesión `HttpOnly`.

## Puntos clave

- Un JWT es `cabecera.carga.firma` en base64url: cualquiera lee la carga, nadie la modifica sin invalidar la firma.
- La API valida la firma (con el JWKS), el algoritmo, `iss`, `aud`, `exp` y los permisos.
- Validar localmente es rápido, pero no detecta revocaciones; la introspección sí, a cambio de una llamada.
- Tokens en la cabecera `Authorization`, nunca en la URL, y siempre sobre HTTPS.
- En la web, evita guardar tokens en `localStorage`; considera un BFF.

## Referencias

- IETF, [RFC 7519: JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519).
- IETF, [RFC 8725: JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725).
- IETF, [RFC 7517: JSON Web Key](https://www.rfc-editor.org/rfc/rfc7517).
- IETF, [RFC 6750: Bearer Token Usage](https://www.rfc-editor.org/rfc/rfc6750).
- IETF, [RFC 7662: Token Introspection](https://www.rfc-editor.org/rfc/rfc7662).
