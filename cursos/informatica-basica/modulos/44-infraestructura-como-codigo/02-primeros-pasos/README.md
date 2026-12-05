# Primeros pasos con Terraform y OpenTofu

## Objetivos de aprendizaje

- **2.1** Reconocer los bloques de una configuración en HCL y cómo se referencian entre sí.
- **2.2** Declarar proveedores con restricciones de versión y explicar el fichero de bloqueo de dependencias.
- **2.3** Usar variables de entrada con tipo y validación, salidas y fuentes de datos.
- **2.4** Ejecutar el ciclo `init`, `plan`, `apply` y `destroy` e interpretar el plan.

Todo lo de esta lección se ejecutó el 2026-12-05 con **Terraform 1.17.3** y **OpenTofu 1.13.11** en sus imágenes oficiales de Docker (`hashicorp/terraform:1.17.3` y `ghcr.io/opentofu/opentofu:1.13.11`), con los proveedores `hashicorp/random` 3.9.1 y `hashicorp/local` 2.9.1. No hace falta ninguna nube: los recursos son nombres aleatorios y ficheros locales. Con OpenTofu, cambia `terraform` por `tofu` en cada orden; el resultado es el mismo.

## Una configuración completa

Una configuración es una carpeta con ficheros `.tf`. Terraform los lee todos juntos, así que el reparto entre ficheros (`main.tf`, `variables.tf`, `outputs.tf`) es solo para ordenar. Este ejemplo genera un nombre para un servicio y escribe un fichero de configuración a partir de una plantilla:

```hcl
terraform {
  required_version = ">= 1.6"

  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.9"
    }
    local = {
      source  = "hashicorp/local"
      version = "~> 2.9"
    }
  }
}

variable "entorno" {
  type        = string
  description = "Nombre del entorno: dev, pre o pro"
  default     = "dev"

  validation {
    condition     = contains(["dev", "pre", "pro"], var.entorno)
    error_message = "El entorno debe ser dev, pre o pro."
  }
}

data "local_file" "plantilla" {
  filename = "${path.module}/plantilla.txt"
}

resource "random_pet" "servicio" {
  prefix = var.entorno
  length = 2
}

resource "local_file" "config" {
  filename        = "${path.module}/salida/${var.entorno}.txt"
  file_permission = "0644"
  content = templatestring(data.local_file.plantilla.content, {
    nombre  = random_pet.servicio.id
    entorno = var.entorno
  })
}

output "nombre_servicio" {
  description = "Nombre generado para el servicio"
  value       = random_pet.servicio.id
}

output "fichero" {
  value = local_file.config.filename
}
```

Y `plantilla.txt`, en la misma carpeta:

```text
servicio=${nombre}
entorno=${entorno}
```

| Bloque | Para qué sirve | Cómo se referencia |
|---|---|---|
| `terraform` | Versión mínima de la herramienta, proveedores necesarios y, más adelante, el *backend* | No se referencia |
| `variable` | Parámetro de entrada con tipo, descripción, valor por defecto y validación | `var.entorno` |
| `data` | **Lee** algo que ya existe, sin crearlo | `data.local_file.plantilla.content` |
| `resource` | Objeto que Terraform **crea, cambia y destruye** | `random_pet.servicio.id` |
| `output` | Valor que se muestra al aplicar o que lee otro módulo | `terraform output nombre_servicio` |
| `locals` | Valores intermedios con nombre, para no repetir expresiones (lección 4) | `local.nombre` |

La dirección de un recurso es `tipo.nombre`: `random_pet.servicio`. El tipo lo define el proveedor (`random_pet` es del proveedor `random`) y el nombre lo eliges tú; solo tiene que ser único dentro del módulo.

`templatestring` sirve para plantillas que se leen con una fuente de datos, como aquí; está en Terraform desde la 1.9 y también en OpenTofu. Si la plantilla está en la propia carpeta, lo habitual es `templatefile("plantilla.tftpl", {…})`, sin fuente de datos.

### Las referencias crean el orden

No hay que decir en qué orden se crean los recursos. `local_file.config` usa `random_pet.servicio.id` y `data.local_file.plantilla.content`, así que Terraform construye un **grafo de dependencias** y crea primero lo que se necesita. Los recursos sin relación entre sí se crean en paralelo. Solo cuando una dependencia no se ve en las referencias (por ejemplo, un servicio que necesita que otro haya arrancado) se declara con `depends_on`.

## Proveedores y versiones

`required_providers` dice qué proveedores hacen falta, de dónde vienen (`source`) y qué versiones se aceptan:

| Restricción | Acepta | Uso |
|---|---|---|
| `"~> 3.9"` | 3.9 o superior, pero menor que 4.0 | Lo habitual: correcciones y novedades compatibles, sin cambios incompatibles de la versión mayor |
| `"~> 3.9.1"` | 3.9.1 o superior, menor que 3.10 | Solo correcciones |
| `"= 3.9.1"` | Exactamente esa | Casos excepcionales; complica actualizar |
| Sin `version` | Cualquiera | Evítalo: un `init` futuro puede traer una versión mayor incompatible |

`required_version = ">= 1.6"` hace lo mismo con la propia herramienta: si alguien usa una versión anterior, Terraform se niega a seguir.

### El fichero de bloqueo de dependencias

La restricción dice qué versiones se aceptan; el **fichero de bloqueo** (`.terraform.lock.hcl`) dice cuál se eligió. `init` lo crea la primera vez:

```text
- Finding hashicorp/random versions matching "~> 3.9"...
- Installed hashicorp/random v3.9.1 (signed by HashiCorp)

Terraform has created a lock file .terraform.lock.hcl to record the provider
selections it made above. Include this file in your version control repository
```

```hcl
provider "registry.terraform.io/hashicorp/local" {
  version     = "2.9.1"
  constraints = "~> 2.9"
  hashes = [
    "h1:qGLHCuYSus+uHNnoEL4SuJqOs5yrNOcB7gnuHoVqizo=",
    "zh:25606c7a5e308144fb627f6e31611bb52ff72bb9ae2d27af39673ab1a6b3c1bf",
    # …
  ]
}
```

- **Se versiona en Git.** Así todo el equipo y la CI usan la misma versión y comprueban los mismos *hashes*: un binario manipulado no pasaría la verificación.
- Los siguientes `init` **reutilizan** esa versión (`Reusing version 3.9.1 … from the dependency lock file`) aunque haya otra más nueva. Para actualizar a propósito: `terraform init -upgrade`, y el cambio del fichero se revisa en la *pull request*.
- **No registra los módulos**, solo los proveedores. Las versiones de los módulos se fijan con su argumento `version` (lección 4).
- Si el equipo trabaja en varios sistemas (Linux y macOS), `terraform providers lock -platform=linux_amd64 -platform=darwin_arm64` añade los *hashes* de cada plataforma.
- La carpeta `.terraform/`, donde `init` descarga los proveedores, **no** se versiona.

OpenTofu crea el mismo fichero, pero con su registro: `provider "registry.opentofu.org/hashicorp/local"`. Por eso, al pasar de una herramienta a otra se vuelve a ejecutar `init`.

## Variables, salidas y fuentes de datos

Una **variable de entrada** se da de varias formas. Si se dan varias, gana la de mayor precedencia:

| Precedencia | Forma | Ejemplo |
|---|---|---|
| Menor | Valor por defecto del bloque `variable` | `default = "dev"` |
| | Variable de entorno `TF_VAR_<nombre>` | `TF_VAR_entorno=pre` |
| | Fichero `terraform.tfvars` (y después los `*.auto.tfvars`) | `entorno = "pro"` |
| Mayor | `-var` y `-var-file` en la línea de órdenes, en su orden | `-var entorno=dev` |

Se comprobó con las tres a la vez (`TF_VAR_entorno=pre`, `terraform.tfvars` con `pro` y `-var entorno=dev`): el plan usó `dev`. Sin `-var`, usó `pro`; sin el fichero, `pre`.

La **validación** rechaza valores incorrectos antes de tocar nada:

```text
$ terraform apply -var entorno=test
│ Error: Invalid value for variable
│     │ var.entorno is "test"
│ El entorno debe ser dev, pre o pro.
```

Una variable con `sensitive = true` no se muestra en el plan ni en la salida, pero **sí se guarda en el estado** (lección 3).

Una **salida** expone un valor. Tras `apply`, `terraform output` las lista y `terraform output -raw nombre_servicio` da solo el valor, útil en *scripts*.

Una **fuente de datos** lee algo que no gestiona esta configuración: un fichero, una imagen existente, una red creada por otro equipo. Se lee durante el plan, siempre que sus argumentos se conozcan ya.

| Situación | Bloque |
|---|---|
| Lo crea y lo destruye esta configuración | `resource` |
| Existe y lo gestiona otro (otro equipo, otra configuración, a mano) | `data` |
| Un valor cambia según el entorno | `variable` |
| Un valor calculado se repite en varios sitios | `locals` |
| Otro módulo o una persona necesitan un valor tras aplicar | `output` |

## El ciclo de trabajo

```mermaid
flowchart LR
    COD[("<b>Ficheros .tf</b><br/>estado deseado")]
    INIT["<b>init</b><br/>descarga proveedores"]
    PLAN["<b>plan</b><br/>calcula la diferencia"]
    APPLY["<b>apply</b><br/>ejecuta el plan"]
    EST[("<b>Estado</b><br/>terraform.tfstate")]
    REAL["<b>Infraestructura real</b>"]
    COD --> INIT --> PLAN --> APPLY
    APPLY --> REAL
    APPLY -->|"registra"| EST
    EST -->|"lo que gestiona"| PLAN
    REAL -.->|"refresca"| PLAN
    class COD,EST dato
    class INIT,APPLY accion
    class PLAN proceso
    class REAL componente
    class PLAN foco
```

```nodos
COD:
  concepto: hcl
INIT:
  titulo: terraform init
  texto: Prepara la carpeta. Descarga proveedores y módulos y configura el backend. Se repite al cambiar de proveedores, módulos o backend.
PLAN:
  concepto: plan
APPLY:
  titulo: terraform apply
  texto: Calcula un plan (o usa uno guardado), pide confirmación y lo ejecuta. Al terminar, actualiza el estado.
EST:
  concepto: estado
  seccion: 44-infraestructura-como-codigo/03-el-estado
REAL:
  titulo: Infraestructura real
  texto: Lo que existe de verdad. Antes de planificar, Terraform la lee para detectar deriva.
```

| Orden | Qué hace |
|---|---|
| `terraform init` | Prepara la carpeta: proveedores, módulos y *backend*. Se puede repetir sin riesgo |
| `terraform fmt` | Da formato canónico a los ficheros (lección 5) |
| `terraform validate` | Comprueba la sintaxis y los tipos, sin acceder a la infraestructura |
| `terraform plan` | Lee el estado real y propone cambios. **No cambia nada** |
| `terraform apply` | Muestra el plan, pide `yes` y lo ejecuta |
| `terraform destroy` | Destruye todo lo que gestiona la configuración (es un `apply` que lo borra todo) |

### Leer un plan

El primer `plan` del ejemplo:

```text
Terraform will perform the following actions:

  # local_file.config will be created
  + resource "local_file" "config" {
      + content              = (known after apply)
      + file_permission      = "0644"
      + filename             = "./salida/dev.txt"
      + id                   = (known after apply)
    }

  # random_pet.servicio will be created
  + resource "random_pet" "servicio" {
      + id        = (known after apply)
      + length    = 2
      + prefix    = "dev"
      + separator = "-"
    }

Plan: 2 to add, 0 to change, 0 to destroy.
```

| Símbolo | Significado |
|---|---|
| `+` | Se crea |
| `~` | Se cambia sin recrear (*update in-place*) |
| `-/+` | Se destruye y se vuelve a crear (*must be replaced*); la línea culpable lleva `# forces replacement` |
| `-` | Se destruye |
| `(known after apply)` | El valor no se sabe hasta crear el recurso (aquí, el nombre aleatorio) |

Tras `apply`, un segundo `plan` responde `No changes. Your infrastructure matches the configuration.`. Si se cambia el entorno a `pre`, el plan muestra la **trampa** más cara de Terraform: algunos argumentos no se pueden cambiar en un objeto existente, y el cambio provoca un reemplazo.

```text
  # random_pet.servicio must be replaced
      ~ prefix    = "dev" -> "pre" # forces replacement
  # local_file.config must be replaced
      ~ filename             = "./salida/dev.txt" -> "./salida/pre.txt" # forces replacement
Plan: 2 to add, 0 to change, 2 to destroy.
```

Con un nombre aleatorio no pasa nada; con una base de datos, reemplazar significa perder los datos. **Antes de aplicar, busca `destroy` y `forces replacement` en el plan.**

## Puntos clave

- Una configuración es una carpeta de ficheros `.tf` con bloques `terraform`, `variable`, `data`, `resource`, `locals` y `output`.
- Las referencias (`random_pet.servicio.id`) crean el grafo de dependencias: no hay que ordenar los recursos.
- Restringe las versiones con `~>` y versiona `.terraform.lock.hcl`; actualiza a propósito con `init -upgrade`.
- `-var` gana a los `.tfvars`, que ganan a `TF_VAR_`, que gana al valor por defecto.
- `resource` crea y destruye; `data` solo lee lo que gestiona otro.
- `plan` no cambia nada; `apply` ejecuta. Busca `forces replacement` y `destroy` antes de confirmar.
- Terraform y OpenTofu dan el mismo resultado con los mismos ficheros; cada uno tiene su registro en el fichero de bloqueo.

## Referencias

Consultadas el 2026-12-05.

- HashiCorp, [Terraform language](https://developer.hashicorp.com/terraform/language), [Providers](https://developer.hashicorp.com/terraform/language/providers), [Resources](https://developer.hashicorp.com/terraform/language/resources) y [Data sources](https://developer.hashicorp.com/terraform/language/data-sources).
- HashiCorp, [Input variables](https://developer.hashicorp.com/terraform/language/values/variables) y [Output values](https://developer.hashicorp.com/terraform/language/values/outputs).
- HashiCorp, [Version constraints](https://developer.hashicorp.com/terraform/language/expressions/version-constraints) y [Dependency lock file](https://developer.hashicorp.com/terraform/language/files/dependency-lock).
- HashiCorp, [terraform init](https://developer.hashicorp.com/terraform/cli/commands/init), [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) y [terraform apply](https://developer.hashicorp.com/terraform/cli/commands/apply).
- HashiCorp, [templatestring](https://developer.hashicorp.com/terraform/language/functions/templatestring).
- Registro: proveedores [random](https://registry.terraform.io/providers/hashicorp/random/latest/docs) y [local](https://registry.terraform.io/providers/hashicorp/local/latest/docs).
- OpenTofu, [documentación](https://opentofu.org/docs/).

## Errores comunes

### «La carpeta .terraform y el estado van en Git, como todo lo demás»

No. `.terraform/` contiene los binarios de los proveedores que descarga `init` (cientos de megas, distintos por sistema) y `terraform.tfstate` contiene valores en claro, incluidos secretos (lección 3). Lo que sí se versiona es `.terraform.lock.hcl`. Un `.gitignore` mínimo:

```text
.terraform/
*.tfstate
*.tfstate.*
crash.log
```

Si un fichero `.tfvars` lleva secretos, tampoco se versiona: los secretos se pasan con variables de entorno `TF_VAR_` desde un gestor de secretos.

### «Sin `version` siempre tendré lo último, que es lo mejor»

Sin restricción, un `init` en una máquina nueva puede traer una versión mayor del proveedor con cambios incompatibles, y el mismo código deja de funcionar o propone reemplazos inesperados. Restringe con `~>` y actualiza a propósito con `init -upgrade`, revisando el cambio del fichero de bloqueo.

### «El orden de los bloques decide el orden de creación»

Terraform lee todos los `.tf` de la carpeta y ordena por el grafo de referencias. Si un recurso necesita otro y no lo referencia, no se arregla moviendo bloques, sino con `depends_on` o, mejor, usando un atributo del otro recurso.

### «`apply -auto-approve` ahorra tiempo»

Ahorra escribir `yes`, y quita la última ocasión de leer el plan. Úsalo solo en un *pipeline* que aplica un plan ya revisado (lección 6). En local, lee el plan y busca `destroy` y `forces replacement`.

### «`sensitive = true` protege el secreto»

Solo lo oculta en la salida del plan y de `apply`. El valor sigue en el estado y en los planes guardados, y `terraform output -raw` lo muestra en claro. Protegerlo es proteger el estado (lección 3).

### «Un `data` crea el recurso si no existe»

Una fuente de datos solo lee. Si lo que busca no existe, el plan falla. Si tu configuración debe crearlo, es un `resource`.

## Práctica: tu primera configuración, con Terraform y con OpenTofu

**Objetivo:** escribir la configuración de la lección, recorrer el ciclo completo y comprobar que OpenTofu da el mismo resultado.

**Requisitos:** Docker. Se comprobó el 2026-12-05 con Terraform 1.17.3, OpenTofu 1.13.11 y los proveedores `random` 3.9.1 y `local` 2.9.1.

### 1. Preparar las órdenes

```bash
mkdir -p ~/lab-iac/02 && cd ~/lab-iac/02
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w hashicorp/terraform:1.17.3'
alias tofu='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w ghcr.io/opentofu/opentofu:1.13.11'
```

Copia `main.tf` y `plantilla.txt` de la lección.

### 2. El ciclo con Terraform

```bash
tf init
tf fmt -check && tf validate
tf plan
tf apply                 # lee el plan y escribe yes
cat salida/dev.txt
tf output -raw nombre_servicio; echo
tf plan                  # segundo plan
```

### 3. Variables y validación

```bash
tf plan -var entorno=test
tf plan -var entorno=pre
```

Anota qué recursos se reemplazarían con `pre` y por qué. No apliques.

### 4. Deriva en un fichero

Edita `salida/dev.txt` a mano (añade una línea) y ejecuta `tf plan`. Después, `tf apply` y comprueba el contenido.

### 5. Limpieza y repetición con OpenTofu

```bash
tf destroy
rm -rf .terraform .terraform.lock.hcl terraform.tfstate* salida
tofu init
tofu apply
tofu plan
head -5 .terraform.lock.hcl
tofu destroy
cd ~ && rm -rf ~/lab-iac/02
```

### Preguntas

1. ¿Qué responde el segundo `plan` del paso 2?
2. ¿Qué pasa con `entorno=test` y con `entorno=pre`?
3. ¿Qué propone el plan tras editar el fichero a mano?
4. ¿Qué cambia en el fichero de bloqueo de OpenTofu?

### Solución orientativa

1. `No changes. Your infrastructure matches the configuration.`: la configuración es idempotente.
2. `test` falla en la validación (`El entorno debe ser dev, pre o pro.`) sin tocar nada. `pre` propone reemplazar los dos recursos: `prefix` y `filename` llevan `# forces replacement` (`Plan: 2 to add, 0 to change, 2 to destroy`).
3. El proveedor `local` compara la suma de comprobación del fichero; al no coincidir, lo da por desaparecido (`local_file.config has been deleted` al refrescar) y propone crearlo otra vez (`Plan: 1 to add`). `apply` lo deja como dice la plantilla.
4. El proveedor aparece como `registry.opentofu.org/hashicorp/local` en vez de `registry.terraform.io/hashicorp/local`: cada herramienta descarga de su registro. El resto (versiones, plan y resultado) es igual.
