# Registro de aplicaciones

## Objetivos de aprendizaje

- **2.1** Distinguir el objeto de aplicación de la entidad de servicio.
- **2.2** Registrar una aplicación con su plataforma y sus URI de redirección.
- **2.3** Exponer una API con su identificador y sus scopes.
- **2.4** Aplicar las buenas prácticas de Microsoft al registro.

## Objeto de aplicación y entidad de servicio

Al registrar una aplicación en Entra ID aparecen **dos** objetos:

| Objeto | Qué es | Cuántos hay |
|---|---|---|
| **Objeto de aplicación** (*app registration*) | La definición **global** de la aplicación: client ID, URI de redirección, credenciales, permisos que pide, API que expone | Uno, en el tenant de origen |
| **Entidad de servicio** (*service principal*, en el portal «aplicación empresarial») | La **instancia local** de la aplicación en un tenant: quién puede usarla y qué permisos se le han concedido allí | Una **en cada tenant** donde se usa la aplicación |

En una aplicación de un solo tenant, ambos están en el mismo sitio y es fácil confundirlos. En una multitenant se ve la diferencia: el objeto de aplicación vive en el tenant del fabricante, y cada cliente que la usa tiene su propia entidad de servicio, con sus consentimientos y asignaciones. Las **identidades administradas** también son un tipo especial de entidad de servicio.

```mermaid
flowchart LR
    subgraph FAB["<b>Tenant del fabricante</b>"]
        APP["<b>Objeto de aplicación</b><br/>client ID, redirecciones, credenciales"]
        SP0["<b>Entidad de servicio</b>"]
    end
    subgraph C1["<b>Tenant del cliente A</b>"]
        SP1["<b>Entidad de servicio</b><br/>consentimientos de A"]
    end
    subgraph C2["<b>Tenant del cliente B</b>"]
        SP2["<b>Entidad de servicio</b><br/>consentimientos de B"]
    end
    APP -.->|"instancia local"| SP0
    APP -.->|"instancia local"| SP1
    APP -.->|"instancia local"| SP2
    class APP idea
    class SP0,SP1,SP2 componente
    class APP foco
```

```nodos
FAB:
  concepto: tenant
APP:
  concepto: registro-de-aplicacion
SP0:
  concepto: service-principal
C1:
  titulo: Tenant del cliente A
  texto: Usa la aplicación multitenant del fabricante.
SP1:
  titulo: Entidad de servicio en A
  texto: Decide quién de A puede usar la aplicación y qué permisos se le han concedido en A.
C2:
  titulo: Tenant del cliente B
  texto: Otro cliente, con sus propios consentimientos y asignaciones.
SP2:
  titulo: Entidad de servicio en B
  texto: Independiente de la de A.
```

## Registrar una aplicación

| Paso | Qué decides |
|---|---|
| Nombre y tipos de cuenta | Un solo tenant o multitenant (lección anterior) |
| Plataforma | **SPA**, **Web** (con *backend* y secreto), **Móvil y escritorio**. Cambia cómo se aplica el flujo |
| URI de redirección | A dónde vuelve el código de autorización |
| Credenciales | Solo para clientes confidenciales (lección 4) |
| Permisos de API | Qué API llama y con qué permisos (lección 3) |

El resultado clave es el **identificador de cliente** (*client ID* o *application ID*), un GUID único global que es el `client_id` de OAuth.

## URI de redirección

La documentación de Microsoft recomienda:

- **No usar comodines** (`https://*.contoso.com`): el RFC 6749 exige que la URI de redirección sea absoluta, y los comodines tienen implicaciones de seguridad.
- **No usar esquemas inseguros** como `http` (salvo la dirección local en desarrollo) ni URN.
- **Mantener la lista corta** y quitar las que no se usen.
- **Conservar la propiedad** de los dominios de todas las URI: si un dominio caduca y otro lo registra, puede recibir los códigos.
- Usar **registros separados para desarrollo y producción**, para no dejar URI de `localhost` en producción.

También recomienda no usar el **flujo implícito**: en el registro hay casillas para emitir tokens con él, que deben quedarse desactivadas; el flujo de código cubre esos casos.

## Exponer una API

Si la aplicación es una **API**, en su registro se define:

- El **URI de identificador de aplicación** (*Application ID URI*), normalmente `api://{client-id}`.
- Los **scopes** que ofrece para los permisos delegados, por ejemplo `api://{client-id}/Pedidos.Read`.
- Los **roles de aplicación** que reconoce (lección 3).

Los clientes piden tokens para esa API usando sus scopes, y en el token resultante el `aud` es el client ID de la API.

## Puntos clave

- El objeto de aplicación es la definición global; la entidad de servicio, su instancia en cada tenant.
- Se registra la plataforma (SPA, Web, Móvil y escritorio) y las URI de redirección exactas.
- Sin comodines, sin `http` (salvo en local), lista corta, dominios bajo tu control y registros distintos por entorno.
- Deja desactivado el flujo implícito; usa el flujo de código.
- Una API expone su URI de identificador, sus scopes y sus roles.

## Referencias

- Microsoft Learn, [Application and service principal objects](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals).
- Microsoft Learn, [Register an application](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app).
- Microsoft Learn, [Redirect URI best practices and limitations](https://learn.microsoft.com/en-us/entra/identity-platform/reply-url).
- Microsoft Learn, [Security best practices for application properties](https://learn.microsoft.com/en-us/entra/identity-platform/security-best-practices-for-app-registration).
