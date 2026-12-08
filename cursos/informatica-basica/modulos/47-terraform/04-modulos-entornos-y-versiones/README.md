# Módulos, entornos y versiones

## Objetivos de aprendizaje

- **4.1** Escribir y usar un módulo con entradas, salidas y validaciones.
- **4.2** Separar entornos con workspaces o con carpetas, y elegir entre ellos.
- **4.3** Fijar las versiones de Terraform y de los proveedores, y entender el fichero de bloqueo de dependencias.
- **4.4** Refactorizar sin destruir con moved, removed y terraform state mv.

Se probó con Terraform 1.17.2 y los mismos proveedores de la lección 1.

## Módulos

Un **módulo** es un directorio con ficheros `.tf` que se usa como una unidad. Toda configuración es ya un módulo, el **módulo raíz**; desde él se llama a otros con un bloque `module`. Las variables del módulo son sus entradas y sus outputs, sus salidas.

**Por qué existen.** Para no copiar y pegar el mismo grupo de recursos en cada servicio o entorno, y para esconder detrás de unas pocas entradas las decisiones que se repiten (aquí, publicar siempre en 127.0.0.1 y exigir un prefijo en el nombre).

```hcl
# modules/servicio/main.tf
variable "nombre" {
  type = string

  validation {
    condition     = can(regex("^lab-terraform-", var.nombre))
    error_message = "El nombre debe empezar por lab-terraform-."
  }
}

variable "imagen" {
  type = string
}

variable "puertos" {
  type = list(object({
    interno = number
    externo = number
  }))
  default = []
}

resource "docker_container" "this" {
  name  = var.nombre
  image = var.imagen

  dynamic "ports" {
    for_each = var.puertos
    content {
      internal = ports.value.interno
      external = ports.value.externo
      ip       = "127.0.0.1"
    }
  }
}

output "nombre" {
  value = docker_container.this.name
}
```

```hcl
# main.tf (módulo raíz)
module "web" {
  source  = "./modules/servicio"
  nombre  = "lab-terraform-${local.entorno}-web"
  imagen  = data.docker_image.nginx.repo_digest
  puertos = [{ interno = 80, externo = local.base }]
}

output "web" {
  value = module.web.nombre
}
```

Dentro del estado, el contenedor tiene la dirección `module.web.docker_container.this`. El módulo raíz no puede leer los recursos del hijo; solo sus outputs.

```mermaid
flowchart LR
    subgraph RA["<b>Módulo raíz</b>"]
        L["<b>locals</b><br/>entorno y puerto base"]
        D["<b>data.docker_image</b>"]
        subgraph MW["<b>module.web</b>"]
            V["<b>variables</b><br/>nombre, imagen, puertos"]
            C["<b>docker_container.this</b>"]
            O["<b>outputs</b><br/>nombre"]
        end
        R["<b>output web</b>"]
    end
    L --> V
    D --> V
    V --> C
    C --> O
    O --> R
    class L,D dato
    class V,O dato
    class C componente
    class R dato
    class RA,MW capa
    class V,O foco
```

```nodos
RA:
  titulo: Módulo raíz
  texto: El directorio donde se ejecuta terraform. Tiene el backend, la configuración de los proveedores y las llamadas a módulos.
MW:
  concepto: modulo
L:
  titulo: locals del raíz
  texto: Calculan el entorno a partir de terraform.workspace y el puerto base de cada entorno.
D:
  concepto: fuente-de-datos
V:
  titulo: Entradas del módulo
  texto: Su interfaz pública. Tipos estrictos y validaciones hacen que un error se vea en el plan del que llama.
C:
  titulo: Recurso interno
  texto: Solo el módulo lo ve. Llamarlo this es una convención cuando el módulo gestiona un único recurso principal.
O:
  titulo: Salidas del módulo
  texto: Lo único que el raíz puede leer del módulo, como module.web.nombre.
R:
  titulo: Output del raíz
  texto: Lo muestra terraform output y lo pueden leer scripts.
```

| Situación | Opción |
|---|---|
| El mismo grupo de recursos se repite en varios servicios o entornos | Un módulo local en `modules/` |
| Un patrón compartido por varios repositorios | Un módulo en su propio repositorio o en un registro, con versión (`?ref=v1.2.0` en Git, `version` en un registro) |
| Un módulo que solo envuelve un recurso y pasa todos sus argumentos | No compensa: añade una capa sin decisiones propias |
| Módulos que llaman a módulos que llaman a módulos | Mejor pocos niveles: cada nivel es una interfaz más que mantener |

## Entornos: workspaces o carpetas

Hay dos formas habituales de tener `dev` y `pro` con la misma configuración.

**Workspaces.** Una configuración, un backend y varios estados con nombre. En el laboratorio:

```text
$ terraform workspace new dev && terraform apply
web = "lab-terraform-dev-web"
$ terraform workspace new pro && terraform apply
web = "lab-terraform-pro-web"
$ find terraform.tfstate.d -type f
terraform.tfstate.d/dev/terraform.tfstate
terraform.tfstate.d/pro/terraform.tfstate
```

La expresión `terraform.workspace` dio el nombre en cada caso, y el `local` que elegía el puerto publicó dev en 18100 y pro en 18200.

**Carpetas.** Un directorio por entorno (`entornos/dev`, `entornos/pro`), cada uno con su backend y sus variables, que llaman a los mismos módulos.

```text
entornos/
  dev/   main.tf  backend.tf  terraform.tfvars
  pro/   main.tf  backend.tf  terraform.tfvars
modules/
  servicio/
```

| Situación | Opción |
|---|---|
| Copias paralelas y temporales, como un entorno por rama para probar | Workspaces |
| Entornos con credenciales, permisos o aprobaciones distintas (dev frente a pro) | Carpetas con backend propio |
| Entornos que difieren en más que unas variables (pro tiene réplicas y dev no) | Carpetas: cada una dice lo que tiene sin condicionales por todas partes |
| Se quiere ver el entorno activo sin preguntar a la herramienta | Carpetas; con workspaces es fácil aplicar en el que no era |

La propia documentación de HashiCorp advierte de que los workspaces de la CLI comparten backend y **no son un mecanismo de aislamiento** para despliegues con credenciales y controles de acceso distintos.

## Versiones y fichero de bloqueo de dependencias

Hay dos niveles de versión:

- `required_version` restringe la versión de Terraform que puede usar la configuración.
- `version` en `required_providers` restringe la de cada proveedor. `~> 3.0` admite cualquier 3.x; `~> 3.2.0`, cualquier 3.2.x.

La restricción no basta: `~> 3.0` admite la 3.9.0 de hoy y la 3.10 de mañana. Por eso `terraform init` escribe la versión exacta elegida en **`.terraform.lock.hcl`**, que se sube al repositorio:

```hcl
provider "registry.terraform.io/hashicorp/local" {
  version     = "2.9.1"
  constraints = "~> 2.5"
  hashes = [
    "h1:qGLHCuYSus+uHNnoEL4SuJqOs5yrNOcB7gnuHoVqizo=",
    "zh:25606c7a5e308144fb627f6e31611bb52ff72bb9ae2d27af39673ab1a6b3c1bf",
    # ...
  ]
}
```

Lo que se comprobó en el laboratorio:

- Con el fichero ya creado, `init` reutiliza las versiones bloqueadas aunque haya otras más nuevas.
- Al cambiar la restricción de `hashicorp/null` a `~> 3.2.0` con la 3.3.2 bloqueada, `init` falló: «locked provider … 3.3.2 does not match configured version constraint ~> 3.2.0; must use terraform init -upgrade». Con `-upgrade` eligió la 3.2.4 y actualizó el fichero.
- `init` solo guarda el hash `h1:` de la plataforma donde se ejecuta. `terraform providers lock -platform=linux_amd64 -platform=darwin_arm64 -platform=windows_amd64` pasó de 1 a 3 hashes `h1:`, para que quien trabaje en otro sistema no tenga que modificar el fichero.

El fichero de bloqueo **solo cubre proveedores**. Los módulos remotos se fijan con una versión exacta en el bloque `module`.

## Refactorizar sin destruir

Cambiar la dirección de un recurso (renombrarlo, pasarlo a `for_each`, meterlo en un módulo) es, para Terraform, borrar uno y crear otro. En el laboratorio, pasar `docker_container.web` a `docker_container.servicio["web"]` con `for_each` dio:

```text
  # docker_container.servicio["web"] will be created
  # docker_container.web will be destroyed
  # (because docker_container.web is not in configuration)
Plan: 1 to add, 0 to change, 1 to destroy.
```

Con un bloque **moved** el plan cambió a:

```hcl
moved {
  from = docker_container.web
  to   = docker_container.servicio["web"]
}
```

```text
  # docker_container.web has moved to docker_container.servicio["web"]
Plan: 0 to add, 0 to change, 0 to destroy.
```

El bloque **removed** (1.7+) hace lo contrario: deja de gestionar un recurso. Con `destroy = false`, el contenedor importado en la lección 3 desapareció del estado y siguió funcionando en Docker; el plan avisó con «Some objects will no longer be managed by Terraform».

```hcl
removed {
  from = docker_container.importado

  lifecycle {
    destroy = false
  }
}
```

`terraform state mv` hace un movimiento como `moved`, pero desde la terminal: renombrar el bloque a `docker_container.importado` proponía destruir y crear, y tras `terraform state mv docker_container.manual docker_container.importado` («Successfully moved 1 object(s)») el plan salió sin cambios. `terraform state rm` es el equivalente de `removed` con `destroy = false`.

```mermaid
flowchart TB
    Q{"<b>¿Qué cambia?</b>"}
    M["<b>moved</b><br/>la dirección"]
    R["<b>removed</b><br/>deja de gestionarse"]
    S["<b>state mv / state rm</b><br/>desde la terminal"]
    P["<b>Revisión en el plan</b><br/>y en el pull request"]
    E["<b>Sin rastro en el código</b><br/>cada copia del estado a mano"]
    Q -->|renombrar, for_each, módulo| M
    Q -->|dejar de gestionar| R
    Q -.->|urgencia puntual| S
    M --> P
    R --> P
    S --> E
    class Q decision
    class M,R accion
    class S aviso
    class P idea
    class E aviso
    class M,P foco
```

```nodos
Q:
  titulo: El tipo de refactorización
  texto: Renombrar un recurso, convertirlo a for_each, moverlo a un módulo o dejar de gestionarlo.
M:
  concepto: moved
R:
  titulo: removed
  texto: Con destroy = false, Terraform olvida el objeto sin borrarlo. Útil al pasar un recurso a otra configuración.
  enlaces:
    - texto: Removing resources
      url: https://developer.hashicorp.com/terraform/language/resources/syntax
S:
  titulo: terraform state mv y state rm
  texto: Cambian el estado al instante, sin plan. Sirven, pero no quedan en el código y cada entorno y cada copia del estado necesita su comando.
  enlaces:
    - texto: terraform state mv
      url: https://developer.hashicorp.com/terraform/cli/commands/state/mv
P:
  titulo: Cambio revisable
  texto: moved y removed viajan con el código; se aplican en cada entorno cuando se aplica la configuración, y el plan lo muestra.
E:
  titulo: Cambio manual
  texto: Hay que acordarse de repetirlo en dev, pre y pro, y no deja nada que revisar.
```

| Situación | Opción |
|---|---|
| Renombrar, pasar a `for_each` o mover a un módulo, en una configuración con varios entornos | `moved` |
| Un módulo publicado que cambia direcciones internas | `moved` dentro del módulo, para que lo apliquen sus usuarios |
| Pasar un recurso a otra configuración sin destruirlo | `removed` con `destroy = false` aquí e `import` allí |
| Arreglo urgente en un solo estado | `terraform state mv` o `state rm`, con copia del estado antes |

## Puntos clave

- Un módulo es un directorio de `.tf`; sus variables son la interfaz de entrada y sus outputs lo único que ve quien lo llama.
- Un módulo compensa cuando esconde decisiones; uno que solo pasa argumentos a un recurso añade una capa sin valor.
- Los workspaces son estados con nombre sobre un mismo backend: sirven para copias temporales, no para aislar dev de pro.
- Las carpetas por entorno, con backend propio, separan credenciales y dejan claro qué se aplica.
- `required_version` y `version` restringen; `.terraform.lock.hcl` fija la versión exacta y los hashes, y se sube al repositorio.
- `init -upgrade` es la forma prevista de cambiar una versión bloqueada; `providers lock -platform` añade los hashes de otros sistemas.
- Un cambio de dirección sin `moved` destruye y crea; con `moved`, el plan fue «0 to add, 0 to change, 0 to destroy».
- `removed` y `state rm` olvidan un recurso sin borrarlo; `moved` y `removed` quedan en el código y `state mv` no.

## Referencias

- HashiCorp, [Modules](https://developer.hashicorp.com/terraform/language/modules) y [Creating modules](https://developer.hashicorp.com/terraform/language/modules/develop).
- HashiCorp, [Workspaces](https://developer.hashicorp.com/terraform/cli/workspaces) y [State: workspaces](https://developer.hashicorp.com/terraform/language/state/workspaces).
- HashiCorp, [Dependency lock file](https://developer.hashicorp.com/terraform/language/files/dependency-lock), [Version constraints](https://developer.hashicorp.com/terraform/language/expressions/version-constraints) y [providers lock](https://developer.hashicorp.com/terraform/cli/commands/providers/lock).
- HashiCorp, [Refactoring](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring), [moved](https://developer.hashicorp.com/terraform/language/moved) y [state mv](https://developer.hashicorp.com/terraform/cli/commands/state/mv).
