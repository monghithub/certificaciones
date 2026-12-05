# Módulos y entornos

## Objetivos de aprendizaje

- **4.1** Escribir un módulo propio con variables, salidas y validación, y llamarlo desde un módulo raíz.
- **4.2** Usar módulos del registro y de Git con versiones fijadas.
- **4.3** Crear varias instancias con `for_each` y explicar por qué suele ser mejor que `count`.
- **4.4** Elegir entre entornos por directorios y *workspaces*.
- **4.5** Aplicar DRY sin perder claridad.

Se comprobó el 2026-12-05 con Terraform 1.17.3 y OpenTofu 1.13.11, con los proveedores `random` 3.9.1 y `local` 2.9.1 y el módulo `cloudposse/label/null` 0.25.0.

## Qué es un módulo

Un **módulo** es una carpeta con ficheros `.tf`. Toda configuración ya es un módulo: el **módulo raíz**, desde el que se ejecutan `init`, `plan` y `apply`. Un módulo raíz puede llamar a otros con un bloque `module`, igual que un programa llama a funciones: las **variables** son los parámetros, las **salidas** son lo que devuelve y los recursos quedan dentro.

Este módulo crea la configuración de un servicio: un sufijo aleatorio y un fichero JSON.

```text
modulos/servicio/
├── main.tf
├── variables.tf
└── outputs.tf
```

```hcl
# modulos/servicio/variables.tf
variable "nombre" {
  type        = string
  description = "Nombre corto del servicio"
}

variable "entorno" {
  type        = string
  description = "Entorno: dev, pre o pro"
}

variable "replicas" {
  type        = number
  description = "Número de réplicas"
  default     = 1

  validation {
    condition     = var.replicas >= 1 && var.replicas <= 10
    error_message = "Las réplicas deben estar entre 1 y 10."
  }
}

variable "directorio" {
  type        = string
  description = "Carpeta donde se escribe la configuración"
}
```

```hcl
# modulos/servicio/main.tf
terraform {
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

resource "random_id" "sufijo" {
  byte_length = 3
}

locals {
  nombre_completo = "${var.entorno}-${var.nombre}-${random_id.sufijo.hex}"
}

resource "local_file" "config" {
  filename        = "${var.directorio}/${var.nombre}.json"
  file_permission = "0644"
  content = jsonencode({
    nombre   = local.nombre_completo
    entorno  = var.entorno
    replicas = var.replicas
  })
}
```

```hcl
# modulos/servicio/outputs.tf
output "nombre_completo" {
  description = "Nombre con entorno y sufijo aleatorio"
  value       = local.nombre_completo
}

output "fichero" {
  value = local_file.config.filename
}
```

Un módulo declara en `required_providers` qué proveedores y versiones acepta, pero no debe configurarlos (bloque `provider`): eso lo hace el módulo raíz, que es quien sabe a qué cuenta o a qué Docker se conecta.

El módulo raíz de desarrollo lo llama así:

```hcl
# entornos/dev/main.tf
module "pedidos" {
  source = "../../modulos/servicio"

  nombre     = "pedidos"
  entorno    = "dev"
  directorio = "${path.root}/salida"
}

output "pedidos" {
  value = module.pedidos.nombre_completo
}
```

```text
$ terraform -chdir=entornos/dev apply
Outputs:
pedidos = "dev-pedidos-4794ee"
```

Desde fuera solo se ve lo que el módulo expone: `module.pedidos.nombre_completo` funciona; `module.pedidos.random_id.sufijo`, no. Los recursos tienen direcciones con el módulo delante: `module.pedidos.local_file.config`.

| Situación | Opción |
|---|---|
| Un grupo de recursos que se repite en varios sitios con pocas diferencias | Módulo propio |
| Un solo recurso con dos o tres argumentos | Escribir el recurso; un módulo que solo lo envuelve añade una capa sin aportar |
| Un componente estándar que mantiene la comunidad (redes, etiquetas, clústeres) | Módulo del registro, revisado y con versión fijada |

## Módulos del registro y de Git

Un módulo del **registro** se cita como `espacio/nombre/proveedor` y con `version`. Este, muy usado, solo genera nombres y etiquetas coherentes, sin crear nada en ninguna nube:

```hcl
module "etiqueta" {
  source  = "cloudposse/label/null"
  version = "0.25.0"

  namespace = "tienda"
  stage     = "pro"
  name      = "pedidos"
}

output "id" {
  value = module.etiqueta.id
}
```

```text
Downloading registry.terraform.io/cloudposse/label/null 0.25.0 for etiqueta...
id = "tienda-pro-pedidos"
```

OpenTofu lo descarga de su registro (`registry.opentofu.org/cloudposse/label/null 0.25.0`) con el mismo resultado.

Para un módulo propio en otro repositorio, la fuente es Git con una etiqueta (el repositorio del ejemplo es ficticio, así que este bloque no se ejecutó):

```hcl
module "servicio" {
  source = "git::https://github.com/mi-empresa/modulos-infra.git//servicio?ref=v1.4.0"
  # …
}
```

El fichero de bloqueo **no** registra los módulos (lección 2). Por eso:

| Fuente | Cómo se fija la versión |
|---|---|
| Registro | `version = "0.25.0"` exacta en producción, o `"~> 0.25.0"` si se aceptan correcciones |
| Git | `?ref=` con una etiqueta (`v1.4.0`) o un *commit*; nunca una rama, que cambia sin avisar |
| Carpeta local (`../../modulos/servicio`) | Va con el mismo *commit* que el módulo raíz |

Los módulos de terceros se revisan antes de usarlos, como cualquier dependencia: qué recursos crean, con qué permisos y quién los mantiene. Al subir de versión, `terraform init -upgrade` y un plan para ver qué cambia.

## Varias instancias: `for_each` frente a `count`

El módulo raíz de producción crea dos servicios con un mapa:

```hcl
# entornos/pro/main.tf
locals {
  servicios = {
    pedidos = 3
    pagos   = 2
  }
}

module "servicio" {
  source   = "../../modulos/servicio"
  for_each = local.servicios

  nombre     = each.key
  entorno    = "pro"
  replicas   = each.value
  directorio = "${path.root}/salida"
}

output "nombres" {
  value = { for clave, m in module.servicio : clave => m.nombre_completo }
}
```

```text
module.servicio["pagos"].local_file.config
module.servicio["pagos"].random_id.sufijo
module.servicio["pedidos"].local_file.config
module.servicio["pedidos"].random_id.sufijo
```

Cada instancia se identifica por su **clave**. Con `count` se identifica por su **posición**, y eso tiene un coste. Con una lista `["pedidos", "pagos", "envios"]` y `count`, quitar `pedidos` produjo:

```text
  # terraform_data.servicio[0] will be updated in-place
      ~ input  = "pedidos" -> "pagos"
  # terraform_data.servicio[1] will be updated in-place
      ~ input  = "pagos" -> "envios"
  # terraform_data.servicio[2] will be destroyed
Plan: 0 to add, 2 to change, 1 to destroy.
```

Todos se desplazan una posición: se tocan dos servicios que no habían cambiado y se destruye `envios`, el que se quería conservar. Con `for_each = toset(var.servicios)`, el mismo cambio dio `terraform_data.servicio["pedidos"] will be destroyed` y `Plan: 0 to add, 0 to change, 1 to destroy`.

| Situación | Meta-argumento |
|---|---|
| Instancias con identidad propia (servicios, usuarios, entornos) | `for_each` con un mapa o un conjunto |
| N copias idénticas e intercambiables | `count` |
| Crear un recurso o no según una condición | `count = var.activar ? 1 : 0` |

Si un módulo pasa de una sola instancia a `for_each`, un bloque `moved` evita recrearla (lección 3). Se comprobó así:

```hcl
moved {
  from = module.pedidos
  to   = module.servicio["pedidos"]
}
```

```text
  # module.pedidos.local_file.config has moved to module.servicio["pedidos"].local_file.config
  # module.pedidos.random_id.sufijo has moved to module.servicio["pedidos"].random_id.sufijo
Plan: 0 to add, 0 to change, 0 to destroy.
```

## Entornos: directorios o *workspaces*

Hay dos formas de tener desarrollo y producción con el mismo código.

```mermaid
flowchart TB
    subgraph REPO["<b>Repositorio de infraestructura</b>"]
        subgraph MOD["<b>modulos/</b>"]
            SERV["<b>servicio</b><br/>variables, recursos, salidas"]
        end
        subgraph ENT["<b>entornos/</b>"]
            DEV["<b>dev</b><br/>backend y valores de dev"]
            PRO["<b>pro</b><br/>backend y valores de pro"]
        end
    end
    EDEV[("<b>Estado de dev</b>")]
    EPRO[("<b>Estado de pro</b>")]
    DEV -->|"llama"| SERV
    PRO -->|"llama"| SERV
    DEV --> EDEV
    PRO --> EPRO
    class SERV componente
    class DEV,PRO capa
    class EDEV,EPRO dato
    class SERV,PRO foco
```

```nodos
REPO:
  titulo: Repositorio de infraestructura
  texto: Un solo repositorio con los módulos reutilizables y un módulo raíz por entorno.
MOD:
  concepto: modulo
ENT:
  titulo: entornos/
  texto: Una carpeta por entorno. Cada una es un módulo raíz con su backend, sus credenciales y sus valores.
SERV:
  concepto: modulo
  seccion: 44-infraestructura-como-codigo/04-modulos-y-entornos#qué-es-un-módulo
DEV:
  concepto: modulo-raiz
PRO:
  titulo: entornos/pro
  texto: Módulo raíz de producción. Llama a los mismos módulos con otros valores, y su estado y sus permisos están separados de los de dev.
EDEV:
  concepto: estado
EPRO:
  titulo: Estado de producción
  texto: Separado del de desarrollo, con su propio control de acceso. Un error en dev no puede tocarlo.
```

Un **workspace** es una copia con nombre del estado de la misma configuración y el mismo *backend*. La configuración puede leer su nombre:

```hcl
locals {
  replicas = terraform.workspace == "pro" ? 3 : 1
}
```

```text
$ terraform workspace new pro
Created and switched to workspace "pro"!
$ terraform apply
resumen = "pro: 3 réplicas"
```

Con el *backend* local, cada *workspace* guarda su estado en `terraform.tfstate.d/<nombre>/terraform.tfstate`. Lo que no separa: el código, el *backend* y las credenciales son los mismos. Un `apply` en el *workspace* equivocado cambia producción, y nada en el código lo impide.

La documentación de Terraform lo dice expresamente: los *workspaces* **no** sirven para descomponer un sistema ni para despliegues que necesitan **credenciales y controles de acceso separados**. Como alternativa propone una configuración por despliegue que llame a módulos compartidos, que es lo que hacen las carpetas `entornos/dev` y `entornos/pro`.

| Situación | Opción |
|---|---|
| Desarrollo, preproducción y producción con permisos distintos | Un directorio (módulo raíz) por entorno, cada uno con su *backend* |
| Una copia temporal de la misma infraestructura, por ejemplo por rama, para probar | *Workspaces* |
| Componentes distintos (red, base de datos, aplicaciones) | Configuraciones separadas, cada una con su estado, que se pasan datos por salidas y fuentes de datos |

Separar componentes en varios estados tiene otra ventaja: un plan de la aplicación no puede proponer, por error, destruir la red. Cuanto más pequeño es un estado, más rápido es el plan y menor el daño de un error.

## DRY sin perder claridad

DRY (*don't repeat yourself*) invita a sacar todo lo común a módulos. Llevado al extremo, el resultado es peor que la repetición:

| Señal de exceso | Mejor así |
|---|---|
| Un módulo que envuelve un solo recurso y reexpone todos sus argumentos | Usar el recurso directamente |
| Módulos que llaman a módulos que llaman a módulos | Composición plana: el módulo raíz llama a módulos pequeños y les pasa las salidas de unos a otros |
| Un módulo con veinte variables booleanas para cubrir cada caso | Dos módulos más simples, o el recurso escrito en el entorno que lo necesita |
| El entorno se entiende solo leyendo cuatro ficheros de otra carpeta | Que el módulo raíz de cada entorno se lea de un vistazo: qué módulos, con qué valores |

Repetir tres llamadas a módulos en `entornos/dev`, `pre` y `pro` es aceptable: cada fichero dice claramente qué hay en su entorno. Herramientas como Terragrunt generan esa repetición a partir de una sola definición; tienen sentido con decenas de entornos, a cambio de otra herramienta que aprender.

## Puntos clave

- Un módulo es una carpeta: variables de entrada, recursos y salidas. El módulo raíz configura los proveedores y llama a los módulos.
- Fija la versión de los módulos: `version` en el registro, `?ref=` con una etiqueta en Git. El fichero de bloqueo no lo hace.
- `for_each` identifica instancias por clave; `count`, por posición, y quitar un elemento desplaza todos los siguientes.
- Un entorno con permisos propios es un directorio con su *backend*; los *workspaces* comparten *backend* y credenciales.
- Estados pequeños por componente limitan el daño de un error.
- DRY con medida: cada entorno se debe leer de un vistazo.

## Referencias

Consultadas el 2026-12-05.

- HashiCorp, [Modules](https://developer.hashicorp.com/terraform/language/modules), [Module sources](https://developer.hashicorp.com/terraform/language/modules/sources) y [Module composition](https://developer.hashicorp.com/terraform/language/modules/develop/composition).
- HashiCorp, [for_each](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each) y [count](https://developer.hashicorp.com/terraform/language/meta-arguments/count).
- HashiCorp, [Workspaces](https://developer.hashicorp.com/terraform/language/state/workspaces) y [Manage workspaces](https://developer.hashicorp.com/terraform/cli/workspaces) (cuándo no usarlos y alternativas).
- Registro: [cloudposse/label/null 0.25.0](https://registry.terraform.io/modules/cloudposse/label/null/0.25.0).

## Práctica: un módulo, dos entornos

**Objetivo:** escribir el módulo `servicio` de la lección, usarlo desde dos entornos con estados separados, pasar de una instancia a `for_each` sin recrear nada y comparar con los *workspaces*.

**Requisitos:** Docker. Se comprobó el 2026-12-05 con Terraform 1.17.3 y OpenTofu 1.13.11.

### 1. Estructura

```bash
mkdir -p ~/lab-iac/04/{modulos/servicio,entornos/dev,entornos/pro} && cd ~/lab-iac/04
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w hashicorp/terraform:1.17.3'
```

La carpeta montada es la raíz del laboratorio, para que los entornos vean `../../modulos`. Cada orden se lanza con `-chdir`.

Copia `variables.tf`, `main.tf` y `outputs.tf` del módulo, y `entornos/dev/main.tf` y `entornos/pro/main.tf` de la lección (la versión de dev con `module "pedidos"`, sin `for_each`).

### 2. Aplicar los dos entornos

```bash
tf fmt -check -recursive
for e in dev pro; do
  tf -chdir=entornos/$e init
  tf -chdir=entornos/$e apply -auto-approve
done
cat entornos/pro/salida/*.json; echo
tf -chdir=entornos/pro state list
```

### 3. Pasar dev a `for_each` sin recrear

Sustituye en `entornos/dev/main.tf` el bloque `module "pedidos"` y su salida por:

```hcl
module "servicio" {
  source   = "../../modulos/servicio"
  for_each = toset(["pedidos"])

  nombre     = each.key
  entorno    = "dev"
  directorio = "${path.root}/salida"
}
```

Ejecuta `tf -chdir=entornos/dev init` y `plan`. Después añade el bloque `moved` de la lección y vuelve a planificar.

### 4. Probar la validación del módulo

En `entornos/pro/main.tf`, pon `pagos = 0` y planifica. Vuelve a dejar `2`.

### 5. *Workspaces*

```bash
mkdir -p ws && cat > ws/main.tf <<'EOF'
locals {
  replicas = terraform.workspace == "pro" ? 3 : 1
}

resource "terraform_data" "servicio" {
  input = "${terraform.workspace}: ${local.replicas} réplicas"
}

output "resumen" {
  value = terraform_data.servicio.output
}
EOF
tf -chdir=ws init
tf -chdir=ws apply -auto-approve
tf -chdir=ws workspace new pro
tf -chdir=ws apply -auto-approve
find ws -name '*.tfstate'
```

### 6. Limpieza

```bash
tf -chdir=ws destroy -auto-approve
tf -chdir=ws workspace select default
tf -chdir=ws destroy -auto-approve
for e in dev pro; do tf -chdir=entornos/$e destroy -auto-approve; done
cd ~ && rm -rf ~/lab-iac/04
```

### Preguntas

1. ¿Qué propone el plan del paso 3 sin `moved`, y con él?
2. ¿Qué responde el plan del paso 4?
3. ¿Dónde guarda el estado cada *workspace*? ¿Qué impide aplicar en `pro` por error?
4. ¿Por qué el *workspace* `default` también hay que destruirlo?

### Solución orientativa

1. Sin `moved`, destruir `module.pedidos` y crear `module.servicio["pedidos"]` (dos recursos de cada). Con `moved`: `module.pedidos.local_file.config has moved to module.servicio["pedidos"].local_file.config`, lo mismo con `random_id.sufijo`, y `Plan: 0 to add, 0 to change, 0 to destroy`.
2. Falla la validación del módulo: `Las réplicas deben estar entre 1 y 10.`, sin tocar nada.
3. `default` en `ws/terraform.tfstate` y `pro` en `ws/terraform.tfstate.d/pro/terraform.tfstate`. Nada lo impide: el código, el *backend* y las credenciales son los mismos, y solo cambia el *workspace* seleccionado. Por eso los entornos con permisos distintos van en directorios.
4. Cada *workspace* tiene su estado y sus recursos: destruir uno no toca los del otro.
