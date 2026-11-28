# Permisos, consentimiento y roles

## Objetivos de aprendizaje

- **3.1** Distinguir el acceso delegado del acceso solo de aplicación.
- **3.2** Explicar el consentimiento de usuario y de administrador.
- **3.3** Pedir tokens de aplicación con el scope `/.default`.
- **3.4** Autorizar con roles de aplicación.

## Dos formas de acceder

| | Acceso delegado | Acceso solo de aplicación |
|---|---|---|
| Quién actúa | La aplicación, **en nombre de un usuario** que ha iniciado sesión | La aplicación, **por sí misma**, sin usuario |
| Permisos | **Delegados** | **De aplicación** (también llamados roles de aplicación) |
| Alcance | Solo lo que el usuario podría hacer | Todo lo que cubra el permiso |
| Claim en el token | `scp` (scopes) | `roles` |
| Ejemplo | Una aplicación lee **tus** ficheros con `Files.Read` | Un proceso de copias lee **todos** los ficheros con el permiso de aplicación `Files.Read.All` |

El acceso delegado exige que estén autorizados **tanto la aplicación como el usuario**. El de aplicación es más potente y, por eso, más delicado.

```mermaid
flowchart LR
    subgraph DEL["<b>Acceso delegado</b>"]
        U["<b>Usuario</b><br/>ha iniciado sesión"] --> A1["<b>Aplicación</b>"]
        A1 -->|"token con scp: Files.Read"| R1[("<b>Sus ficheros</b>")]
    end
    subgraph APLI["<b>Acceso solo de aplicación</b>"]
        A2["<b>Proceso de copias</b><br/>sin usuario"]
        A2 -->|"token con roles: Files.Read.All"| R2[("<b>Todos los ficheros</b>")]
    end
    class U actor
    class A1,A2 componente
    class R1,R2 dato
    class R2 foco
```

```nodos
DEL:
  concepto: permiso-delegado
U:
  titulo: Usuario
  texto: Tienen que estar autorizados tanto la aplicación como el usuario.
A1:
  titulo: Aplicación en nombre del usuario
  texto: Solo puede hacer lo que el usuario podría hacer.
R1:
  titulo: Alcance limitado
  texto: Los ficheros del usuario.
APLI:
  concepto: permiso-de-aplicacion
A2:
  titulo: Aplicación por sí misma
  texto: Actúa sin usuario, por ejemplo un proceso en segundo plano.
R2:
  titulo: Alcance total
  texto: Todo lo que cubra el permiso. Más potente y, por eso, más delicado.
```

## Consentimiento

Para usar un permiso, la aplicación necesita **consentimiento**:

- **De usuario:** al iniciar sesión, si nadie ha concedido antes esos permisos, el usuario ve una pantalla que los enumera y decide.
- **De administrador:** los **permisos de aplicación** y muchos permisos delegados de alto privilegio solo los puede conceder un administrador, para él o para toda la organización.

Una API puede además **preautorizar** a ciertos clientes de confianza, de modo que sus usuarios no vean la pantalla de consentimiento para esos scopes.

## El scope /.default

En el flujo de **credenciales de cliente** no hay usuario a quien preguntar, así que no se piden scopes concretos. Se pide `/.default` del recurso:

```text
scope=https://graph.microsoft.com/.default
```

Significa: «dame un token con todos los permisos de aplicación que ya tengo concedidos para este recurso». Todos los scopes de una petición deben ser **del mismo recurso**; mezclar recursos produce un error.

## Roles de aplicación

Los **roles de aplicación** se definen en el registro de la API (por ejemplo, `Pedidos.Gestor` y `Pedidos.Lector`) y se **asignan** a usuarios, a **grupos** o a entidades de servicio de otras aplicaciones. Cuando alguien con un rol inicia sesión, Entra ID incluye el claim **`roles`** en el token, y la API decide con él:

```json
{
  "aud": "3f2a7c1e-…",
  "roles": ["Pedidos.Lector"],
  "scp": "Pedidos.Read"
}
```

| Para | Usa |
|---|---|
| Qué puede hacer **la aplicación cliente** en nombre del usuario | `scp` (permisos delegados) |
| Qué puede hacer **el usuario** (o un servicio) en tu API | `roles` (roles de aplicación) |

Asignar roles a **grupos** en lugar de a cada persona simplifica la gestión, igual que en Keycloak.

## Puntos clave

- Delegado: la aplicación actúa en nombre de un usuario y no puede más que él; claim `scp`.
- Solo de aplicación: actúa por sí misma; claim `roles`; requiere consentimiento de administrador.
- El consentimiento lo da el usuario o, para permisos de alto privilegio y de aplicación, un administrador.
- En credenciales de cliente se pide `https://recurso/.default`, y todos los scopes deben ser del mismo recurso.
- Los roles de aplicación se definen en la API, se asignan a usuarios, grupos o servicios y llegan en `roles`.

## Referencias

- Microsoft Learn, [Overview of permissions and consent](https://learn.microsoft.com/en-us/entra/identity-platform/permissions-consent-overview).
- Microsoft Learn, [Client credentials flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-client-creds-grant-flow).
- Microsoft Learn, [Add app roles and get them from a token](https://learn.microsoft.com/en-us/entra/identity-platform/howto-add-app-roles-in-apps).
