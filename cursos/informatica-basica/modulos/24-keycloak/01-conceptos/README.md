# Conceptos de Keycloak

## Objetivos de aprendizaje

- **1.1** Situar Keycloak como proveedor de identidad.
- **1.2** Organizar la configuración en realms y entender el papel del realm master.
- **1.3** Distinguir usuarios, grupos, roles de realm y roles de cliente.
- **1.4** Arrancar Keycloak en local para practicar.

## Qué es

**Keycloak** es un servidor de identidad y accesos (*IAM*) de código abierto. Implementa **OpenID Connect**, **OAuth 2.0** y **SAML 2.0**, así que hace el papel de **servidor de autorización** del tema anterior: muestra la pantalla de inicio de sesión, gestiona usuarios y emite tokens. Además ofrece inicio de sesión único (SSO), segundo factor, inicio con proveedores externos y conexión a directorios LDAP.

Los ejemplos de este tema se han probado con **Keycloak 26.4**.

## Arrancarlo en local

```bash
docker run --rm -p 127.0.0.1:18180:8080 \
  -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin \
  quay.io/keycloak/keycloak:26.4 start-dev
```

`start-dev` arranca en **modo de desarrollo**: HTTP habilitado y una base de datos de ficheros solo para pruebas. La consola de administración queda en `http://127.0.0.1:18180/admin`. La lección 5 explica qué cambia en producción.

## Realms

Un **realm** es un espacio **aislado**: sus usuarios, clientes, roles y configuración no se ven desde otros realms. Cada realm es un emisor distinto (`iss`), con su propio documento de descubrimiento:

```text
http://127.0.0.1:18180/realms/tienda/.well-known/openid-configuration
```

| Realm | Para qué |
|---|---|
| `master` | **Solo** para administrar Keycloak (los administradores) |
| `tienda`, `empleados`… | Uno por cada conjunto de usuarios y aplicaciones que deba estar separado |

No metas a los usuarios de tus aplicaciones en `master`: un fallo de configuración les daría acceso a la administración.

```mermaid
flowchart LR
    subgraph KC["<b>Keycloak</b>"]
        subgraph M["<b>Realm master</b>"]
            ADM["<b>Administradores</b><br/>de Keycloak"]
        end
        subgraph T["<b>Realm tienda</b><br/>emisor propio (iss)"]
            US["<b>Usuarios</b><br/>Ana, Luis"]
            CL["<b>Clientes</b><br/>web-tienda, api-pedidos"]
            RO["<b>Roles y grupos</b>"]
        end
        subgraph E["<b>Realm empleados</b>"]
            UE["<b>Usuarios</b><br/>internos"]
        end
    end
    class ADM aviso
    class US,UE actor
    class CL componente
    class RO dato
    class US foco
```

```nodos
KC:
  concepto: keycloak
M:
  titulo: Realm master
  texto: Solo para administrar Keycloak. No metas aquí a los usuarios de tus aplicaciones, porque un fallo de configuración les daría acceso a la administración.
ADM:
  titulo: Administradores
  texto: Las únicas cuentas que deberían vivir en master.
T:
  concepto: realm
US:
  titulo: Usuarios de la tienda
  texto: Solo existen en este realm. Desde otro realm no se ven.
CL:
  concepto: cliente-keycloak
RO:
  titulo: Roles y grupos
  texto: Roles de realm y de cliente, y grupos que reúnen usuarios y les dan roles. Todo vive dentro del realm.
  seccion: 24-keycloak/01-conceptos#usuarios-grupos-y-roles
E:
  titulo: Otro realm
  texto: Un conjunto de usuarios y aplicaciones que debe estar separado, con su propio documento de descubrimiento.
UE:
  titulo: Usuarios internos
  texto: Aislados de los de la tienda.
```

## Usuarios, grupos y roles

| Elemento | Qué es | En la prueba |
|---|---|---|
| **Usuario** | Una persona (o cuenta) que inicia sesión | `ana`, `luis` |
| **Rol de realm** | Permiso global del realm | `cliente` |
| **Rol de cliente** | Permiso definido dentro de un cliente concreto, normalmente la API que lo comprueba | `leer-pedidos` del cliente `api-pedidos` |
| **Grupo** | Conjunto de usuarios que hereda roles y atributos | `atencion-al-cliente`, con el rol `leer-pedidos` |

Asignar roles a **grupos** en lugar de a cada usuario hace la gestión manejable: al añadir a Ana al grupo `atencion-al-cliente`, su token incluyó el rol `leer-pedidos` sin asignárselo directamente.

En el token de acceso, cada tipo de rol aparece en un sitio distinto:

```json
{
  "realm_access": {"roles": ["cliente", "offline_access", "uma_authorization", "default-roles-tienda"]},
  "resource_access": {
    "api-pedidos": {"roles": ["leer-pedidos"]},
    "account": {"roles": ["manage-account", "manage-account-links", "view-profile"]}
  }
}
```

Los roles `offline_access`, `uma_authorization` y los del cliente `account` los asigna Keycloak por defecto a los usuarios nuevos (a través de `default-roles-tienda`).

## Puntos clave

- Keycloak es un servidor de identidad de código abierto que implementa OIDC, OAuth 2.0 y SAML.
- Un realm aísla usuarios, clientes y roles; cada realm es un emisor distinto.
- El realm master es solo para administrar Keycloak.
- Los roles de realm van en `realm_access.roles`; los de cliente, en `resource_access.<cliente>.roles`.
- Asigna roles a grupos y usuarios a grupos.

## Referencias

- Keycloak, [Documentation](https://www.keycloak.org/documentation).
- Keycloak, [Getting started with Docker](https://www.keycloak.org/getting-started/getting-started-docker).
- Keycloak, [Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/index.html).
