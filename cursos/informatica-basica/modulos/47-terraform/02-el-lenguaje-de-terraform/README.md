# El lenguaje: recursos, variables y expresiones

## Objetivos de aprendizaje

- **2.1** Declarar proveedores y recursos, y entender la dirección de un recurso y las dependencias entre ellos.
- **2.2** Parametrizar una configuración con variables, validaciones, locals y outputs.
- **2.3** Leer objetos que ya existen con fuentes de datos.
- **2.4** Elegir entre count y for_each para crear varias instancias.
- **2.5** Generar bloques anidados con dynamic y ajustar el ciclo de vida con lifecycle.

La configuración de esta lección es la del laboratorio de la lección 1: un contenedor nginx en una red propia, un nombre aleatorio y un fichero de inventario. Se probó con Terraform 1.17.2.

## Proveedores y recursos

Un fichero `versions.tf` declara qué proveedores hacen falta, de dónde salen y qué versiones se aceptan:

```hcl
terraform {
  required_version = ">= 1.10"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

provider "docker" {}
```

`source` es la dirección en el registro (`registry.terraform.io/kreuzwerker/docker`) y `version` es una restricción; la lección 4 explica cómo se fija la versión exacta. El bloque `provider` configura el proveedor; el de Docker, sin argumentos, usa el *socket* local de Docker.

Un **recurso** es un objeto que Terraform crea y gestiona. Su **dirección** es `tipo.nombre`: `docker_container.web`. El tipo empieza por el nombre del proveedor (`docker_`), y el nombre solo existe dentro de Terraform; el nombre real del contenedor es el argumento `name`.

### Referencias y dependencias

Cuando un recurso usa un atributo de otro, como `docker_network.red.name`, Terraform sabe que tiene que crear primero la red. Con esas **dependencias implícitas** construye un grafo y crea en paralelo lo que no depende entre sí.

```mermaid
flowchart LR
    V["<b>var.prefijo</b><br/>variable"]
    I["<b>docker_image.nginx</b>"]
    N["<b>docker_network.red</b>"]
    P["<b>random_pet.sufijo</b>"]
    C["<b>docker_container.web</b>"]
    F["<b>local_file.inventario</b>"]
    V --> N
    V --> C
    I -->|image_id| C
    N -->|name| C
    C -->|name| F
    P -->|id| F
    class V dato
    class I,N,P componente
    class C,F componente
    class C foco
```

```nodos
V:
  concepto: variable-de-entrada
I:
  titulo: docker_image.nginx
  texto: Descarga la imagen si no está. El contenedor usa su atributo image_id, así que espera a que exista.
N:
  titulo: docker_network.red
  texto: No depende de nada más que de la variable; se crea en paralelo con la imagen y el nombre aleatorio.
P:
  titulo: random_pet.sufijo
  texto: "Un recurso que solo existe en el estado: genera un nombre como rare-iguana y lo guarda para que no cambie en cada plan."
C:
  titulo: docker_container.web
  texto: Usa la imagen y la red, así que se crea cuando las dos existen. Es el nodo con más dependencias.
F:
  titulo: local_file.inventario
  texto: Escribe un fichero con el nombre del contenedor y el sufijo. Se crea el último.
```

En el laboratorio, el apply creó la red, después el contenedor y por último el fichero, en ese orden. Si una dependencia no se ve en las referencias (un recurso necesita que otro haya terminado, pero no usa ninguno de sus atributos), se declara con `depends_on`.

## Variables, locals y outputs

Las **variables de entrada** parametrizan la configuración. Llevan tipo, valor por defecto y, si conviene, reglas de validación:

```hcl
variable "puerto_web" {
  type    = number
  default = 18080

  validation {
    condition     = var.puerto_web > 1024 && var.puerto_web < 65536
    error_message = "El puerto debe estar entre 1025 y 65535."
  }
}
```

Con `-var puerto_web=80`, el plan terminó con error y no se pudo aplicar:

```text
Error: Invalid value for variable
    │ var.puerto_web is 80
El puerto debe estar entre 1025 y 65535.
```

Los valores llegan, de menor a mayor prioridad, del `default`, de las variables de entorno `TF_VAR_nombre`, de `terraform.tfvars` y los `*.auto.tfvars`, y de `-var` o `-var-file` en la línea de órdenes.

Los **locals** son nombres para expresiones que se repiten dentro del módulo, y los **outputs** exponen valores hacia fuera:

```hcl
locals {
  entorno = terraform.workspace
  base    = local.entorno == "pro" ? 18200 : 18100
}

output "url" {
  value = "http://127.0.0.1:${var.puerto_web}"
}
```

| Necesidad | Bloque |
|---|---|
| Un valor que cambia entre entornos o que decide quien usa la configuración | `variable` |
| Una expresión que se repite o que conviene nombrar, calculada dentro | `locals` |
| Un dato que necesita una persona, un script u otro módulo | `output` |

## Fuentes de datos

Una **fuente de datos** (bloque `data`) lee algo que ya existe sin gestionarlo: Terraform no lo crea ni lo destruye.

```hcl
data "docker_image" "nginx" {
  name = "nginx:1.27-alpine"
}

module "web" {
  source = "./modules/servicio"
  imagen = data.docker_image.nginx.repo_digest
  # ...
}
```

| Situación | Opción |
|---|---|
| La imagen la construye otro proceso y esta configuración solo la usa | `data "docker_image"` |
| Esta configuración debe descargar la imagen y decidir si se borra | `resource "docker_image"` |
| El objeto lo gestiona otra configuración de Terraform del equipo | Una fuente de datos del proveedor o, si hace falta, `terraform_remote_state` |

## count y for_each

Los dos meta-argumentos crean varias instancias de un recurso. La diferencia está en cómo se identifica cada una:

- `count = 3` crea `recurso[0]`, `recurso[1]` y `recurso[2]`. La identidad es la posición.
- `for_each = toset(["ana", "luis"])` crea `recurso["ana"]` y `recurso["luis"]`. La identidad es la clave.

El laboratorio creó tres recursos con cada uno a partir de la lista `["ana", "luis", "marta"]` y después quitó `"ana"`:

```text
  # null_resource.con_count[0] must be replaced
  # null_resource.con_count[1] must be replaced
  # null_resource.con_count[2] will be destroyed
  # (because index [2] is out of range for count)
  # null_resource.con_for_each["ana"] will be destroyed
  # (because key ["ana"] is not in for_each map)
Plan: 2 to add, 0 to change, 4 to destroy.
```

Con `count`, quitar el primer elemento corre todas las posiciones: `[0]` pasa de ana a luis y `[1]` de luis a marta, así que se sustituyen, y `[2]` sobra. Con `for_each` solo desaparece `["ana"]`. Si fueran contenedores con datos, `count` habría recreado dos que no había que tocar.

```mermaid
flowchart LR
    subgraph CO["<b>count</b>: identidad por posición"]
        C0["<b>[0]</b><br/>ana pasa a luis"]
        C1["<b>[1]</b><br/>luis pasa a marta"]
        C2["<b>[2]</b><br/>sobra"]
    end
    subgraph FE["<b>for_each</b>: identidad por clave"]
        FA["<b>[ana]</b><br/>sobra"]
        FL["<b>[luis]</b><br/>sin cambios"]
        FM["<b>[marta]</b><br/>sin cambios"]
    end
    class C0,C1 aviso
    class C2,FA accion
    class FL,FM componente
    class CO,FE capa
    class C0,FA foco
```

```nodos
CO:
  titulo: count
  texto: "Numera las instancias. Bien para N copias idénticas o para un recurso opcional (count = var.activar ? 1 : 0)."
  enlaces:
    - texto: count
      url: https://developer.hashicorp.com/terraform/language/meta-arguments/count
FE:
  concepto: for-each
C0:
  titulo: count[0] sustituido
  texto: Su valor cambia de ana a luis, y como el valor fuerza la sustitución, se destruye y se crea.
C1:
  titulo: count[1] sustituido
  texto: Igual que el anterior, de luis a marta.
C2:
  titulo: count[2] destruido
  texto: La lista tiene ahora dos elementos y el índice 2 ya no existe.
FA:
  titulo: for_each["ana"] destruido
  texto: Es el único cambio necesario.
FL:
  titulo: for_each["luis"]
  texto: Su clave no cambia, así que no aparece en el plan.
FM:
  titulo: for_each["marta"]
  texto: Tampoco cambia.
```

| Situación | Opción |
|---|---|
| Instancias con identidad propia (un contenedor por servicio, un usuario por persona) | `for_each` sobre un mapa o un conjunto |
| N copias idénticas e intercambiables | `count` |
| Un recurso que existe o no según una variable | `count = var.activar ? 1 : 0` |
| Una lista que puede cambiar de orden o perder elementos del medio | `for_each`; un `count` sobre esa lista sustituiría instancias sin motivo |

## dynamic y lifecycle

Un bloque **dynamic** genera bloques anidados repetidos, como varios `ports` de un contenedor, a partir de una colección:

```hcl
dynamic "ports" {
  for_each = var.puertos
  content {
    internal = ports.value.interno
    external = ports.value.externo
    ip       = "127.0.0.1"
  }
}
```

Con dos puertos en `var.puertos`, el contenedor tiene dos bloques `ports`; la lección 5 lo comprueba con `terraform test`. Abusar de `dynamic` hace la configuración difícil de leer: si los bloques son fijos, se escriben tal cual.

El bloque **lifecycle** ajusta cómo trata Terraform un recurso:

| Argumento | Efecto | Ejemplo |
|---|---|---|
| `prevent_destroy = true` | Cualquier plan que destruya el recurso falla | Una base de datos de producción. En el laboratorio, `terraform destroy` falló con «Instance cannot be destroyed» |
| `create_before_destroy = true` | En una sustitución, crea el nuevo antes de borrar el viejo | Un recurso que no puede faltar ni un momento; si su nombre es único, el nuevo necesita otro nombre |
| `ignore_changes = [env]` | No propone cambios por diferencias en esos atributos | Un atributo que modifica otro sistema o que el proveedor no lee bien al importar (lección 3) |
| `replace_triggered_by` | Sustituye el recurso cuando cambia otro | Recrear un contenedor cuando cambia su fichero de configuración |

Para forzar una sustitución puntual sin tocar el código existe `terraform apply -replace=DIRECCIÓN`. Con `-replace=random_pet.sufijo`, el plan del laboratorio sustituyó también `local_file.inventario`, porque su contenido usa el sufijo: «Plan: 2 to add, 0 to change, 2 to destroy».

## Puntos clave

- `required_providers` fija origen y restricción de versión de cada proveedor; el bloque `provider` lo configura.
- La dirección de un recurso es `tipo.nombre`; con `count` o `for_each` lleva además `[índice]` o `["clave"]`.
- Las referencias entre recursos crean dependencias implícitas; `depends_on` solo hace falta para las que no se ven.
- Las variables llevan tipo y validación; `locals` nombra expresiones internas y `output` expone valores.
- Una fuente de datos lee algo que existe sin gestionarlo.
- Con `count`, quitar un elemento del medio de la lista sustituye los que van detrás; con `for_each`, solo se destruye el quitado.
- `dynamic` genera bloques anidados; `lifecycle` controla destrucciones, sustituciones y diferencias ignoradas.

## Referencias

- HashiCorp, [Resources](https://developer.hashicorp.com/terraform/language/resources/syntax), [Providers](https://developer.hashicorp.com/terraform/language/providers) y [References to values](https://developer.hashicorp.com/terraform/language/expressions/references).
- HashiCorp, [Input variables](https://developer.hashicorp.com/terraform/language/values/variables), [Output values](https://developer.hashicorp.com/terraform/language/values/outputs) y [Data sources](https://developer.hashicorp.com/terraform/language/data-sources).
- HashiCorp, [count](https://developer.hashicorp.com/terraform/language/meta-arguments/count), [for_each](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each), [dynamic blocks](https://developer.hashicorp.com/terraform/language/expressions/dynamic-blocks) y [lifecycle](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle).
