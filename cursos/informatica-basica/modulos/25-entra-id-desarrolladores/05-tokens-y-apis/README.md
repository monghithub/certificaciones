# Tokens y APIs

## Objetivos de aprendizaje

- **5.1** Identificar a usuarios y tenants con los claims correctos (`oid`, `sub`, `tid`).
- **5.2** Validar en una API los tokens de acceso de Entra ID.
- **5.3** Configurar la versión de los tokens de acceso de una API.
- **5.4** Obtener tokens desde las aplicaciones con MSAL.

## Claims para identificar

| Claim | Qué es | Particularidad |
|---|---|---|
| `oid` | Identificador inmutable del usuario o de la entidad de servicio en el tenant | **Igual para todas las aplicaciones** del tenant. Sirve como clave en tus tablas |
| `sub` | Sujeto del token | Es **por pareja**: el mismo usuario tiene un `sub` distinto en cada aplicación (cada client ID) |
| `tid` | Tenant del usuario | Imprescindible en aplicaciones multitenant |
| `azp` | Client ID de la aplicación que pidió el token | Solo en tokens v2.0 (sustituye a `appid` de v1.0) |
| `scp` / `roles` | Permisos delegados / roles de aplicación | Lección 3 |
| `name`, `preferred_username` | Datos para mostrar | Pueden cambiar: **no** los uses para decidir permisos |

Si dos aplicaciones tuyas necesitan reconocer al mismo usuario, usa **`oid` + `tid`**; con `sub` no coincidirían.

## Validar en la API

La documentación de Microsoft establece:

- **Solo la API valida el token de acceso.** El cliente no debe hacerlo: el token es para la API, no para él.
- La API solo acepta tokens cuyo **`aud`** sea ella misma. En tokens v2.0, `aud` es **siempre el client ID de la API**. Aceptar tokens emitidos para otro recurso es el problema del «delegado confundido» (*confused deputy*).
- Valida la **firma** y el **emisor** con los valores del documento de descubrimiento, y el **`tid`** contra los tenants que admites.
- Los tokens de **Microsoft Graph** tienen un formato propio y **no se pueden validar** con estas reglas: si tu código intenta validarlos, está validando el token equivocado.

Con Spring Boot, la configuración es la misma que con cualquier proveedor OIDC (tema de Keycloak), cambiando el emisor:

```yaml
spring:
  security:
    oauth2:
      resourceserver:
        jwt:
          issuer-uri: https://login.microsoftonline.com/{tenant-id}/v2.0
          audiences: {client-id-de-la-api}
```

Los roles de aplicación llegan en el claim `roles` y los permisos delegados en `scp`, así que el conversor de autoridades debe leer esos claims.

## La versión del token

Hay tokens de acceso **v1.0** y **v2.0**, con claims y emisores distintos (el claim `ver` lo indica). La versión **no** la elige el cliente, sino la **API**, con la propiedad `requestedAccessTokenVersion` del manifiesto de su registro:

| Valor | Tokens de acceso emitidos |
|---|---|
| `null` o `1` | v1.0 |
| `2` | v2.0 |

Si configuras tu API con el emisor `…/v2.0` pero no cambias esta propiedad, recibirá tokens v1.0 y los rechazará por emisor no válido. Para APIs nuevas, pon `requestedAccessTokenVersion` a `2`.

## Obtener tokens con MSAL

Los clientes no implementan los flujos a mano: usan **MSAL** (*Microsoft Authentication Library*), que gestiona los flujos, la caché y la renovación de tokens. Hay versiones para .NET, Java, Python, JavaScript (navegador, Node, React y Angular), Android e iOS/macOS. Con PKCE, `state` y `nonce` incluidos, MSAL aplica de serie lo visto en el tema de OAuth.

## Puntos clave

- Usa `oid` + `tid` para identificar usuarios entre aplicaciones; `sub` cambia por aplicación.
- No uses `name` ni `preferred_username` para decidir permisos.
- Solo la API valida el token de acceso; acepta solo los que tienen su client ID como `aud`.
- Los tokens de Microsoft Graph no se validan con estas reglas.
- La API elige la versión del token con `requestedAccessTokenVersion`; pon `2` en APIs nuevas.
- Obtén tokens con MSAL en lugar de implementar los flujos a mano.

## Referencias

- Microsoft Learn, [Access token claims reference](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference).
- Microsoft Learn, [Access tokens](https://learn.microsoft.com/en-us/entra/identity-platform/access-tokens).
- Microsoft Learn, [Secure applications and APIs by validating claims](https://learn.microsoft.com/en-us/entra/identity-platform/claims-validation).
- Microsoft Learn, [Overview of MSAL](https://learn.microsoft.com/en-us/entra/identity-platform/msal-overview).
