# Credenciales sin secretos

## Objetivos de aprendizaje

- **4.1** Ordenar las credenciales de una aplicación de la más a la menos segura, según Microsoft.
- **4.2** Usar identidades administradas cuando la aplicación se ejecuta en Azure.
- **4.3** Usar la federación de identidades de carga de trabajo fuera de Azure (GitHub Actions, Kubernetes).
- **4.4** Gestionar certificados cuando no hay otra opción.

## El problema de los secretos

Un cliente confidencial necesita demostrar quién es al pedir tokens. La forma más cómoda es un **secreto de cliente** (una contraseña de la aplicación), pero Microsoft la desaconseja en sus buenas prácticas: los secretos **se gestionan mal y se filtran con facilidad** (en repositorios, registros o ficheros de configuración), y además **caducan**, lo que provoca caídas si nadie los renueva a tiempo.

La recomendación oficial, por orden de preferencia:

| Preferencia | Credencial | Cuándo |
|---|---|---|
| 1 | **Identidad administrada** | La aplicación se ejecuta en Azure. Microsoft la considera la opción más segura y no requiere gestionar credenciales |
| 2 | **Federación de identidades de carga de trabajo** | La aplicación se ejecuta fuera de Azure con un proveedor que emite sus propios tokens (GitHub Actions, Kubernetes, Google Cloud) |
| 3 | **Certificado** | No hay ninguna de las anteriores. Guardado en un almacén seguro como Azure Key Vault |
| — | Secreto de cliente | Microsoft recomienda no usarlo |

## Identidades administradas

Una **identidad administrada** es una entidad de servicio especial que Azure gestiona para un recurso (una máquina virtual, una aplicación de App Service, una función). El código pide tokens a Azure sin guardar ninguna credencial: Azure las crea, las rota y las protege.

| Tipo | Ciclo de vida | Uso |
|---|---|---|
| **Asignada por el sistema** | Va ligada al recurso: al borrar el recurso, Azure borra la identidad. Solo ese recurso puede usarla | Un recurso con permisos propios |
| **Asignada por el usuario** | Es un recurso independiente que se asigna a uno o varios recursos | Varios recursos que comparten los mismos permisos, o identidades que deben sobrevivir al recurso |

## Federación de identidades de carga de trabajo

Fuera de Azure no hay identidades administradas, pero muchas plataformas ya emiten **tokens propios** para sus cargas de trabajo: GitHub Actions da un token OIDC a cada ejecución, Kubernetes a cada cuenta de servicio. Con la **federación de identidades de carga de trabajo**, un registro de aplicación (o una identidad administrada asignada por el usuario) se configura para **confiar** en los tokens de ese proveedor externo, con condiciones como el repositorio y la rama.

La carga de trabajo presenta su token externo a Entra ID y recibe un token de acceso de Entra ID. **No hay ningún secreto que guardar en GitHub** ni que rotar.

```mermaid
flowchart LR
    GH["<b>GitHub Actions</b><br/>emite un token OIDC"] -->|"1. token externo"| EN["<b>Entra ID</b><br/>comprueba la confianza"]
    EN -->|"2. token de Entra ID"| GH
    GH -->|"3. llama con el token"| R["<b>Recurso protegido</b>"]
    class GH actor
    class EN servicio
    class R dato
    class EN foco
```

```nodos
GH:
  titulo: Carga de trabajo externa
  texto: Una ejecución de GitHub Actions, un pod de Kubernetes o un servicio en otra nube, que ya tiene un token emitido por su plataforma.
EN:
  concepto: workload-identity-federation
R:
  titulo: Recurso protegido por Entra ID
  texto: Una API propia, Microsoft Graph o un recurso de Azure.
```

## Certificados

Si no hay otra opción, un **certificado** es preferible a un secreto: la clave privada nunca viaja; la aplicación firma una aserción (un JWT) con ella. Microsoft recomienda guardarlo en un almacén seguro como **Azure Key Vault** y usar certificados de una autoridad de confianza.

## Puntos clave

- Microsoft desaconseja los secretos de cliente: se filtran con facilidad y caducan.
- En Azure, usa identidades administradas: son la opción más segura y sin credenciales que gestionar.
- Las asignadas por el sistema viven y mueren con su recurso; las asignadas por el usuario son independientes y compartibles.
- Fuera de Azure, la federación de identidades de carga de trabajo cambia el token de la plataforma (GitHub, Kubernetes) por uno de Entra ID, sin secretos.
- Si no queda otra, certificado en un almacén seguro, nunca un secreto en el código.

## Referencias

- Microsoft Learn, [Security best practices for application properties](https://learn.microsoft.com/en-us/entra/identity-platform/security-best-practices-for-app-registration).
- Microsoft Learn, [Managed identities for Azure resources](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview).
- Microsoft Learn, [Workload identity federation](https://learn.microsoft.com/en-us/entra/workload-id/workload-identity-federation).
- Microsoft Learn, [Client credentials flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-client-creds-grant-flow).
