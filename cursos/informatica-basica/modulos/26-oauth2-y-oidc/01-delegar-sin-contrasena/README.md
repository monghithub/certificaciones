# Delegar el acceso sin dar la contraseña

## Objetivos de aprendizaje

- **1.1** Explicar el problema que resuelve OAuth 2.0.
- **1.2** Identificar los cuatro roles de OAuth 2.0.
- **1.3** Distinguir autorización (OAuth) de autenticación (OpenID Connect).
- **1.4** Distinguir clientes públicos y confidenciales.

## El problema

Una aplicación de facturación quiere leer tus pedidos de una tienda online. La solución ingenua, darle tu usuario y contraseña de la tienda, tiene problemas graves:

- La aplicación puede hacer **todo** lo que tú puedes, no solo leer pedidos.
- No puedes **retirar el acceso** a esa aplicación sin cambiar la contraseña para todas.
- Si la aplicación sufre una fuga, se filtra **tu contraseña**.

**OAuth 2.0** (RFC 6749, 2012) resuelve esto con **tokens**: credenciales limitadas en alcance (*scope*) y en tiempo, que emite un servidor de confianza y que se pueden revocar, sin que la aplicación vea nunca tu contraseña.

## Los cuatro roles

| Rol | Qué es | En el ejemplo |
|---|---|---|
| **Propietario del recurso** | Quien puede conceder el acceso, normalmente el usuario | Tú |
| **Cliente** | La aplicación que quiere acceder | La aplicación de facturación |
| **Servidor de autorización** | Autentica al usuario, pide su consentimiento y emite los tokens | El proveedor de identidad (Keycloak, Microsoft Entra ID…) |
| **Servidor de recursos** | La API que guarda los datos y acepta tokens | La API de pedidos de la tienda |

```mermaid
flowchart LR
    U["<b>Propietario</b><br/>el usuario"] -->|"1. consiente"| AS["<b>Servidor de autorización</b>"]
    C["<b>Cliente</b><br/>la aplicación"] -->|"2. pide token"| AS
    AS -->|"3. emite token"| C
    C -->|"4. llama con el token"| RS["<b>Servidor de recursos</b><br/>la API"]
    class U actor
    class C componente
    class AS servicio
    class RS dato
    class AS foco
```

```nodos
U:
  titulo: Propietario del recurso
  texto: Concede el acceso. Introduce su contraseña solo en el servidor de autorización, nunca en el cliente.
AS:
  concepto: servidor-de-autorizacion
C:
  concepto: cliente-oauth
RS:
  concepto: servidor-de-recursos
```

## Autorización no es autenticación

OAuth 2.0 responde a **«¿qué puede hacer esta aplicación?»** (autorización). No está diseñado para responder **«¿quién es este usuario?»** (autenticación): un token de acceso es para la API y su formato no está definido por OAuth.

Para iniciar sesión con un proveedor («Entrar con…»), se usa **OpenID Connect** (OIDC), una capa sobre OAuth 2.0 que añade un **ID token** con la identidad del usuario. Hoy, casi todos los servidores de autorización hablan los dos protocolos.

## Clientes públicos y confidenciales

| Tipo | Puede guardar un secreto | Ejemplos |
|---|---|---|
| **Confidencial** | Sí: el secreto está en un servidor que el usuario no controla | Un *backend*, un servicio que llama a otro servicio |
| **Público** | No: cualquier secreto incluido en el código se puede extraer | Una aplicación de página única (SPA) en el navegador, una aplicación móvil o de escritorio |

Un cliente público **no debe tener secreto**: se protege con otras medidas, sobre todo **PKCE** (lección siguiente).

## Puntos clave

- OAuth 2.0 (RFC 6749) delega un acceso limitado con tokens, sin dar la contraseña al cliente.
- Cuatro roles: propietario del recurso, cliente, servidor de autorización y servidor de recursos.
- OAuth autoriza; OpenID Connect autentica, con un ID token.
- Los clientes confidenciales pueden guardar un secreto; los públicos (SPA, móviles) no.

## Referencias

- IETF, [RFC 6749: The OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749).
- OpenID Foundation, [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html).
- [oauth.net/2](https://oauth.net/2/).
