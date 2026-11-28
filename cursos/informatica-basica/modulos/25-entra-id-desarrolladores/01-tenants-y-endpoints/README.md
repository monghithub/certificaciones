# Tenants y endpoints

## Objetivos de aprendizaje

- **1.1** Situar Microsoft Entra ID y su relación con Azure AD.
- **1.2** Explicar qué es un tenant y elegir entre aplicaciones de un solo tenant o multitenant.
- **1.3** Localizar los endpoints de OpenID Connect de un tenant.

Este tema se centra en lo que necesita quien **desarrolla** aplicaciones que usan Entra ID. El resto de Azure se estudia en otra aplicación. Todo lo que se afirma está contrastado con la documentación de Microsoft Learn y con el documento de descubrimiento público de Entra ID.

## De Azure AD a Entra ID

**Microsoft Entra ID** es el servicio de identidad en la nube de Microsoft. Hasta 2023 se llamaba **Azure Active Directory** (Azure AD). Microsoft lo renombró para reflejar que no es solo de Azure y para evitar la confusión con el Active Directory local de Windows Server. Lo importante para un desarrollador: **las URL de inicio de sesión, las API, los cmdlets de PowerShell y las bibliotecas MSAL no cambiaron**. Verás «Azure AD» en mucha documentación y en código antiguo; es lo mismo.

Para un desarrollador, Entra ID es un **servidor de autorización OAuth 2.0 y proveedor de OpenID Connect**: lo aprendido en el tema de OAuth se aplica tal cual.

## Tenants

Un **tenant** es la instancia de Entra ID de una organización: sus usuarios, grupos y aplicaciones. Se identifica con un GUID, el **tenant ID**, que aparece en el claim `tid` de los tokens.

Al registrar una aplicación se elige quién puede iniciar sesión en ella:

| Opción | Tipo | Quién puede iniciar sesión |
|---|---|---|
| Cuentas de este directorio | **Un solo tenant** | Usuarios e invitados del tenant donde se registra (el tenant de origen). Para aplicaciones internas |
| Cuentas de cualquier directorio de Microsoft Entra | **Multitenant** | Cuentas de trabajo o escuela de cualquier organización |
| Cualquier directorio y cuentas personales de Microsoft | Multitenant | Además, cuentas personales (Outlook, Xbox…) |

Una aplicación multitenant que guarda datos debe comprobar siempre que el `tid` del token coincide con el tenant al que pertenecen los datos: la documentación lo plantea como el primer paso para no mezclar datos de organizaciones distintas.

## Endpoints

Entra ID publica su configuración en el documento de descubrimiento de OpenID Connect. Para un tenant concreto:

```text
https://login.microsoftonline.com/{tenant-id}/v2.0/.well-known/openid-configuration
```

En lugar del GUID del tenant se pueden usar alias: `common` (cualquier cuenta), `organizations` (solo cuentas de trabajo o escuela) y `consumers` (solo cuentas personales). Al consultar el documento público de `common` se obtiene:

| Campo | Valor |
|---|---|
| `issuer` | `https://login.microsoftonline.com/{tenantid}/v2.0` (una plantilla: el emisor real lleva el GUID del tenant del usuario) |
| `authorization_endpoint` | `https://login.microsoftonline.com/common/oauth2/v2.0/authorize` |
| `token_endpoint` | `https://login.microsoftonline.com/common/oauth2/v2.0/token` |
| `jwks_uri` | `https://login.microsoftonline.com/common/discovery/v2.0/keys` |

Que el emisor sea una plantilla tiene una consecuencia: una API multitenant no puede configurar un único `issuer` fijo; debe validar que el emisor tiene esa forma y que el `tid` está entre los tenants que acepta.

## Puntos clave

- Microsoft Entra ID es el nuevo nombre de Azure AD (2023); URL, API y MSAL no cambiaron.
- Para un desarrollador es un proveedor de OAuth 2.0 y OpenID Connect.
- Un tenant es la instancia de una organización y se identifica con el `tid`.
- Las aplicaciones son de un solo tenant (internas) o multitenant; estas deben validar el `tid`.
- Los endpoints están en `login.microsoftonline.com/{tenant}/v2.0`, con los alias `common`, `organizations` y `consumers`.

## Referencias

- Microsoft Learn, [New name for Azure Active Directory](https://learn.microsoft.com/en-us/entra/fundamentals/new-name).
- Microsoft Learn, [Microsoft identity platform overview](https://learn.microsoft.com/en-us/entra/identity-platform/v2-overview).
- Microsoft Learn, [Single and multitenant apps](https://learn.microsoft.com/en-us/entra/identity-platform/single-and-multi-tenant-apps).
- Microsoft Learn, [OpenID Connect on the Microsoft identity platform](https://learn.microsoft.com/en-us/entra/identity-platform/v2-protocols-oidc).
