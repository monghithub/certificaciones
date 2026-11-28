# El flujo de código con PKCE

## Objetivos de aprendizaje

- **2.1** Describir paso a paso el flujo de código de autorización.
- **2.2** Explicar cómo PKCE protege el código y calcular un `code_challenge`.
- **2.3** Usar `state` y validar la URI de redirección.
- **2.4** Explicar qué ocurre si se reutiliza un código.

Todo lo que se describe aquí se ha comprobado contra **Keycloak 26.4**, con un cliente público `web-tienda` que exige PKCE con S256.

## El flujo

```mermaid
sequenceDiagram
    participant U as Usuario
    participant C as Cliente
    participant AS as Servidor de autorización
    Note over C: 1. genera code_verifier y state, y los guarda
    C->>AS: 2. redirige con code_challenge (S256) y state
    AS->>U: 3. pide iniciar sesión y consentir
    U->>AS: credenciales, en el servidor, no en el cliente
    AS-->>C: 4. redirección con code y el mismo state
    C->>AS: 5. canjea code + code_verifier (fuera del navegador)
    AS-->>C: 6. tokens de acceso, de refresco e ID
```

```nodos
U:
  titulo: Usuario
  texto: Escribe su contraseña en el servidor de autorización, nunca en el cliente.
C:
  concepto: pkce
  texto: Genera un code_verifier aleatorio y un state para cada petición. Al recibir el código, comprueba que el state coincide y lo canjea con el code_verifier original.
AS:
  concepto: servidor-de-autorizacion
```

1. El cliente genera un `code_verifier` aleatorio y un `state`.
2. Redirige el navegador al servidor de autorización con `response_type=code`, `client_id`, `redirect_uri`, `scope`, `state` y el **`code_challenge`** (el resumen del verificador).
3. El usuario inicia sesión **en el servidor de autorización** y da su consentimiento.
4. El servidor redirige a la `redirect_uri` con un **código** de un solo uso y el `state`.
5. El cliente comprueba el `state` y canjea el código en el **endpoint de tokens**, enviando el **`code_verifier`**.
6. El servidor comprueba que el verificador corresponde al resumen y devuelve los tokens.

## PKCE

**PKCE** (RFC 7636, *Proof Key for Code Exchange*) evita que un código interceptado sirva a un atacante:

```python
import base64, hashlib, secrets

verifier = base64.urlsafe_b64encode(secrets.token_bytes(32)).rstrip(b"=").decode()
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
```

El `code_challenge` viaja por el navegador (puede verse); el `code_verifier` solo se envía en el canje directo. Quien robe el código no puede canjearlo sin el verificador. Usa siempre el método **S256**; `plain` envía el verificador tal cual y solo existe por compatibilidad.

Comprobado en Keycloak:

| Prueba | Resultado |
|---|---|
| Pedir el código sin `code_challenge` a un cliente que exige PKCE | Redirección con `error=invalid_request`: falta `code_challenge_method` |
| Canjear el código con un verificador incorrecto | `invalid_grant`: *PKCE verification failed: Invalid code verifier* |
| Canjear con el verificador correcto | Se obtienen `access_token`, `refresh_token` e `id_token` |

El **RFC 9700** (buenas prácticas de seguridad de OAuth, enero de 2025) establece que los **clientes públicos deben usar PKCE**, y lo recomienda también para los confidenciales.

## State y URI de redirección

- **`state`** es un valor aleatorio que el cliente envía y comprueba a la vuelta. Protege contra la falsificación de peticiones (CSRF): impide que un atacante haga que tu sesión acepte un código suyo. PKCE también protege contra esto si el servidor lo soporta, y en OpenID Connect lo hace el `nonce`.
- **`redirect_uri`** debe coincidir **exactamente** con una registrada en el servidor. Comodines o coincidencias parciales permiten que un atacante desvíe el código a un dominio suyo.

## Un código, un uso

El código es de un solo uso y dura poco (segundos o minutos). El RFC 6749 dice que, si se usa más de una vez, el servidor debe rechazarlo y **debería revocar** los tokens ya emitidos con él. Keycloak lo hace: tras un segundo canje (`invalid_grant: Code not valid`), la introspección del token que se había obtenido con ese código pasó de `active: true` a `active: false`. Así, si un atacante consigue usar un código robado, el usuario legítimo pierde también su sesión y el problema se detecta.

## Puntos clave

- Flujo de código: redirección al servidor, inicio de sesión, código en la redirección y canje en el endpoint de tokens.
- PKCE liga el código a quien lo pidió: `code_challenge = BASE64URL(SHA256(code_verifier))`. Usa S256.
- El RFC 9700 obliga a usar PKCE en los clientes públicos.
- `state` protege contra CSRF y la `redirect_uri` debe coincidir exactamente.
- El código es de un solo uso; reutilizarlo hace que se revoquen los tokens emitidos con él.

## Referencias

- IETF, [RFC 7636: PKCE](https://www.rfc-editor.org/rfc/rfc7636).
- IETF, [RFC 9700: Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700).
- IETF, [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749), sección 4.1 (código de autorización).
