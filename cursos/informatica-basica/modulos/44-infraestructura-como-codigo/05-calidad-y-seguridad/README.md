# Calidad, seguridad y pruebas

## Objetivos de aprendizaje

- **5.1** Usar `fmt`, `validate` y TFLint para detectar errores antes de planificar.
- **5.2** Analizar la configuración con Checkov o Trivy y tratar sus hallazgos.
- **5.3** Escribir políticas como código con Conftest sobre el plan en JSON.
- **5.4** Probar un módulo con `terraform test` o `tofu test`, con y sin proveedores simulados.
- **5.5** Ordenar las comprobaciones de la más barata a la más cara.

> **Herramientas de esta lección**
>
> | Herramienta | Qué problema resuelve | La idea en una línea |
> |---|---|---|
> | [`fmt` y `validate`](#formato-y-validación) | Estilo y errores de sintaxis o de tipos | Incluidas en Terraform y OpenTofu |
> | [TFLint](#tflint) | Malas prácticas que `validate` no ve | Variables sin usar, versiones sin fijar, reglas por plataforma |
> | [Checkov y Trivy](#análisis-de-seguridad) | Configuraciones inseguras | Cientos de reglas sobre el código, sin ejecutarlo |
> | [Conftest](#política-como-código) | Reglas propias de la organización | Políticas en Rego sobre el plan en JSON |
> | [`terraform test`](#pruebas-con-terraform-test) | Que el módulo haga lo que promete | Bloques `run` con `assert`, reales o simulados |

Versiones con las que se comprobó todo, el 2026-12-05, en sus imágenes oficiales de Docker: Terraform 1.17.3, OpenTofu 1.13.11, TFLint 0.66.0 (con el conjunto de reglas `terraform` 0.17.0), Checkov 3.4.14, Trivy 0.77.0 y Conftest 0.71.1.

## Formato y validación

`terraform fmt` deja los ficheros con el formato canónico (sangría, alineación de `=`). En la CI se usa `terraform fmt -check -recursive`, que no cambia nada y falla si algún fichero no está formateado; así las revisiones no se pierden en espacios.

`terraform validate` comprueba que la configuración es coherente: sintaxis, referencias a cosas que existen, tipos de los argumentos. No accede a la infraestructura ni necesita credenciales, pero sí `init` (al menos `init -backend=false`), porque necesita los esquemas de los proveedores.

Lo que **no** ve: un nombre de imagen que no existe, un puerto ocupado, un permiso que falta. Eso solo aparece en el plan o en el `apply`.

## TFLint

**TFLint** (MPL 2.0) añade reglas que `validate` no aplica. Con su conjunto de reglas recomendado, sobre el módulo de la lección 4 con una variable de más:

```bash
docker run --rm -v "$PWD":/data -w /data ghcr.io/terraform-linters/tflint:v0.66.0 --init
docker run --rm -v "$PWD":/data -w /data ghcr.io/terraform-linters/tflint:v0.66.0
```

```text
2 issue(s) found:

Warning: terraform "required_version" attribute is required (terraform_required_version)
  on main.tf line 1:
   1: terraform {

Warning: [Fixable] variable "propietario" is declared but not used (terraform_unused_declarations)
  on variables.tf line 27:
  27: variable "propietario" {
```

La orden termina con código 2 cuando hay hallazgos, así que la CI falla. Con *plugins* se añaden reglas de cada plataforma (por ejemplo, tipos de máquina que no existen en una nube), que `validate` no puede conocer porque el valor es una cadena válida.

## Análisis de seguridad

**Checkov** (Apache 2.0) y **Trivy** (Apache 2.0, con `trivy config`) leen los ficheros `.tf` y buscan configuraciones inseguras con reglas ya escritas. Sus reglas cubren sobre todo las nubes y Kubernetes; para el proveedor de Docker apenas tienen. Por eso el ejemplo es un grupo de seguridad de AWS que **solo se analiza**: no se ejecuta `init` ni `apply` y no hace falta cuenta.

```hcl
resource "aws_security_group" "ssh" {
  name        = "ssh-abierto"
  description = "Acceso SSH"

  ingress {
    description = "SSH desde cualquier sitio"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
```

```bash
docker run --rm -v "$PWD":/tf -w /tf bridgecrew/checkov:3.4.14 -d /tf --framework terraform --compact --quiet
docker run --rm -v "$PWD":/tf -w /tf aquasec/trivy:0.77.0 config --quiet .
```

```text
Check: CKV_AWS_24: "Ensure no security groups allow ingress from 0.0.0.0:0 to port 22"
    FAILED for resource: aws_security_group.ssh
Check: CKV2_AWS_5: "Ensure that Security Groups are attached to another resource"
    FAILED for resource: aws_security_group.ssh

AWS-0107 (HIGH): Security group rule allows unrestricted ingress from any IP address.
 main.tf:11
```

Los dos detectan el SSH abierto a Internet. Checkov encuentra además un grupo que no se usa: no todas las reglas importan igual. Trivy absorbió a tfsec, cuyo repositorio pide migrar a Trivy.

Cómo tratar los hallazgos:

| Hallazgo | Qué hacer |
|---|---|
| Real y grave (puerto de administración abierto, almacenamiento público) | Corregirlo; la CI no deja fusionar |
| No aplica a tu caso (un *bucket* que es público a propósito, para una web estática) | Suprimir **esa** regla en **ese** recurso, con un comentario que diga por qué (ver abajo) |
| Una regla que no aplica a nadie en la organización | Desactivarla en la configuración de la herramienta, de forma revisada |

Así se suprimieron las dos reglas del SSH en el ejemplo. El comentario de Checkov va **dentro** del bloque, y el de Trivy, justo encima:

```hcl
#trivy:ignore:AWS-0107
resource "aws_security_group" "ssh" {
  #checkov:skip=CKV_AWS_24:Bastión de prácticas, se borra al terminar
  # …
}
```

Checkov pasó a dar `SKIPPED` en `CKV_AWS_24` (y siguió fallando `CKV2_AWS_5`, que no se había suprimido), y Trivy, `0` hallazgos. Suprimir sin explicar es la forma más rápida de que el análisis deje de servir.

| Situación | Herramienta |
|---|---|
| Ya usas Trivy para imágenes de contenedor | Trivy, con una herramienta menos |
| No usas Trivy y quieres un analizador centrado en infraestructura como código, con reglas en Python o YAML propias | Checkov |
| Reglas propias de tu organización (etiquetas obligatorias, regiones permitidas) | Política como código (siguiente apartado) |

## Política como código

Las reglas de la organización («ningún fichero escribible por todos», «nada se destruye sin una segunda revisión») se escriben como **política como código** y se evalúan sobre el **plan en JSON**, que dice exactamente qué va a cambiar, con los valores ya calculados.

**Conftest** (Apache 2.0) aplica políticas escritas en **Rego**, el lenguaje de Open Policy Agent:

```rego
package main

import rego.v1

# Ningún fichero puede ser escribible por todos los usuarios.
deny contains msg if {
    some cambio in input.resource_changes
    cambio.type == "local_file"
    permiso := cambio.change.after.file_permission
    endswith(permiso, "6")
    msg := sprintf("%s: permiso %s escribible por todos", [cambio.address, permiso])
}

# Un plan que destruye recursos necesita revisión humana.
warn contains msg if {
    some cambio in input.resource_changes
    "delete" in cambio.change.actions
    msg := sprintf("%s se destruirá", [cambio.address])
}
```

```bash
terraform plan -out=plan.bin
terraform show -json plan.bin > plan.json
docker run --rm -v "$PWD":/project -w /project openpolicyagent/conftest:v0.71.1 test plan.json
```

Con un `local_file` con `file_permission = "0666"`:

```text
FAIL - plan.json - main - local_file.config: permiso 0666 escribible por todos

2 tests, 1 passed, 0 warnings, 1 failure, 0 exceptions
```

Conftest termina con código 1 y la CI se para. Con `0644`: `2 tests, 2 passed`. Las reglas `deny` paran; las `warn` avisan sin parar.

HashiCorp tiene su propio lenguaje de políticas, **Sentinel**, que se usa en sus productos comerciales; aquí solo se menciona. Conftest con OPA es libre, funciona igual con Terraform y con OpenTofu, y sirve también para manifiestos de Kubernetes o Dockerfiles.

## Pruebas con `terraform test`

Terraform (desde la 1.6) y OpenTofu incluyen un marco de pruebas. Los ficheros `.tftest.hcl` (en la carpeta del módulo o en `tests/`) tienen bloques `run`: cada uno hace un `plan` o un `apply` y comprueba condiciones con `assert`. Al terminar, destruye lo que creó.

```hcl
# modulos/servicio/tests/servicio.tftest.hcl
variables {
  nombre     = "pedidos"
  entorno    = "dev"
  directorio = "salida-test"
}

run "nombre_con_entorno" {
  command = plan

  assert {
    condition     = startswith(local_file.config.filename, "salida-test/pedidos")
    error_message = "El fichero debe llamarse como el servicio."
  }
}

run "rechaza_cero_replicas" {
  command = plan

  variables {
    replicas = 0
  }

  expect_failures = [var.replicas]
}

run "crea_la_configuracion" {
  assert {
    condition     = jsondecode(local_file.config.content).replicas == 1
    error_message = "Por defecto debe haber una réplica."
  }

  assert {
    condition     = can(regex("^dev-pedidos-[0-9a-f]{6}$", output.nombre_completo))
    error_message = "El nombre debe tener entorno, servicio y un sufijo de 6 cifras hexadecimales."
  }
}
```

```text
$ terraform test
tests/servicio.tftest.hcl... in progress
  run "nombre_con_entorno"... pass
  run "rechaza_cero_replicas"... pass
  run "crea_la_configuracion"... pass
tests/servicio.tftest.hcl... tearing down
tests/servicio.tftest.hcl... pass

Success! 3 passed, 0 failed.
```

`expect_failures` prueba que la validación **rechaza** lo que debe: la prueba pasa porque `replicas = 0` falla. El tercer `run` no tiene `command`, así que hace `apply` de verdad. `tofu test` dio el mismo resultado.

### Proveedores simulados

Con infraestructura real, una prueba puede tardar minutos y costar dinero. Desde Terraform 1.7, `mock_provider` sustituye un proveedor por uno simulado que no llama a ninguna API y devuelve valores inventados, o los que se le indiquen:

```hcl
# modulos/servicio/tests/simulado.tftest.hcl
mock_provider "local" {}

mock_provider "random" {
  mock_resource "random_id" {
    defaults = {
      hex = "abc123"
    }
  }
}

variables {
  nombre     = "pagos"
  entorno    = "pro"
  directorio = "no-se-crea"
}

run "nombre_predecible" {
  assert {
    condition     = output.nombre_completo == "pro-pagos-abc123"
    error_message = "Nombre inesperado: ${output.nombre_completo}"
  }
}
```

La prueba hace `apply`, pero no se creó ningún fichero ni carpeta. Al cambiar el valor esperado por `pro-pagos-abc999`, `tofu test` mostró la diferencia:

```text
Error: Test assertion failed
    │ output.nombre_completo is "pro-pagos-abc123"
    │ Diff:
    │     "pro-pagos-abc123" -> "pro-pagos-abc999"
Nombre inesperado: pro-pagos-abc123

Failure! 0 passed, 1 failed.
```

| Situación | Tipo de prueba |
|---|---|
| Lógica del módulo: nombres, condiciones, `for_each`, validaciones | `command = plan` o proveedores simulados: rápidas y gratis |
| Que el proveedor acepte la combinación de argumentos | `apply` real en una cuenta o un Docker de pruebas, y destrucción al terminar |
| Un módulo compartido por varios equipos | Las dos, en la CI del repositorio del módulo, antes de publicar una versión |
| Una configuración de un solo entorno, sin lógica | Basta con `validate`, el análisis y revisar el plan |

## Del más barato al más caro

```mermaid
flowchart LR
    FMT["<b>fmt -check</b><br/>segundos"]
    VAL["<b>validate</b><br/>tras init"]
    LINT["<b>TFLint</b>"]
    SEG["<b>Checkov / Trivy</b>"]
    TEST["<b>terraform test</b><br/>simulado"]
    PLAN["<b>plan</b><br/>necesita credenciales"]
    POL["<b>Conftest</b><br/>sobre el plan en JSON"]
    FMT --> VAL --> LINT --> SEG --> TEST --> PLAN --> POL
    class FMT,VAL,LINT accion
    class SEG,POL aviso
    class TEST proceso
    class PLAN dato
    class SEG,POL foco
```

```nodos
FMT:
  titulo: terraform fmt -check
  texto: Formato canónico. Falla si algún fichero no está formateado, sin cambiarlo.
VAL:
  titulo: terraform validate
  texto: Sintaxis, referencias y tipos. Necesita init (puede ser -backend=false), pero no credenciales.
LINT:
  concepto: tflint
SEG:
  concepto: checkov
POL:
  concepto: conftest
TEST:
  concepto: terraform-test
PLAN:
  concepto: plan
```

Las primeras comprobaciones no necesitan credenciales ni acceso a nada y tardan segundos: se ejecutan en local (con un *hook* de *pre-commit*) y en la CI. El plan necesita credenciales y estado, y la política sobre el plan va después. La lección 6 las junta en un *pipeline*.

## Puntos clave

- `fmt -check` y `validate` son gratis y rápidos; `validate` no accede a la infraestructura.
- TFLint encuentra lo que `validate` no ve: variables sin usar, `required_version` que falta, valores imposibles en una plataforma.
- Checkov y Trivy detectan configuraciones inseguras sin ejecutar nada; los hallazgos se corrigen o se suprimen uno a uno con su motivo.
- La política como código evalúa el plan en JSON: `deny` para, `warn` avisa.
- `terraform test` y `tofu test` prueban módulos con `run` y `assert`; `expect_failures` prueba las validaciones y `mock_provider` evita crear infraestructura.
- Ordena de lo más barato (formato) a lo más caro (plan con credenciales).

## Referencias

Consultadas el 2026-12-05.

- HashiCorp, [terraform fmt](https://developer.hashicorp.com/terraform/cli/commands/fmt), [terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate) y [terraform test](https://developer.hashicorp.com/terraform/cli/commands/test).
- HashiCorp, [Tests](https://developer.hashicorp.com/terraform/language/tests) y [Provider mocking](https://developer.hashicorp.com/terraform/language/tests/mocking).
- OpenTofu, [tofu test](https://opentofu.org/docs/cli/commands/test/).
- [TFLint](https://github.com/terraform-linters/tflint) y su [conjunto de reglas de Terraform](https://github.com/terraform-linters/tflint-ruleset-terraform).
- [Checkov](https://www.checkov.io/) y [Trivy](https://trivy.dev/); [aviso de migración de tfsec a Trivy](https://github.com/aquasecurity/tfsec).
- [Conftest](https://www.conftest.dev/) y Open Policy Agent, [Policy language (Rego)](https://www.openpolicyagent.org/docs/policy-language).
- HashiCorp, [Sentinel](https://developer.hashicorp.com/sentinel).

## Práctica: una batería de comprobaciones para el módulo

**Objetivo:** pasar al módulo `servicio` de la lección 4 todas las comprobaciones de esta lección, encontrar los fallos y corregirlos.

**Requisitos:** Docker y el módulo de la práctica 4 (si lo borraste, vuelve a copiar sus tres ficheros). Se comprobó el 2026-12-05 con Terraform 1.17.3, OpenTofu 1.13.11, TFLint 0.66.0, Checkov 3.4.14, Trivy 0.77.0 y Conftest 0.71.1.

### 1. Preparar

```bash
mkdir -p ~/lab-iac/05 && cd ~/lab-iac/05
cp -r ~/lab-iac/04/modulos/servicio . 2>/dev/null || echo "copia los ficheros del módulo en ~/lab-iac/05/servicio"
cd servicio
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w hashicorp/terraform:1.17.3'
alias tofu='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w ghcr.io/opentofu/opentofu:1.13.11'
alias tflint='docker run --rm -v "$PWD":/data -w /data ghcr.io/terraform-linters/tflint:v0.66.0'
```

### 2. Formato, validación y TFLint

Añade a `variables.tf` una variable que no se use:

```hcl
variable "propietario" {
  type    = string
  default = "equipo-a"
}
```

```bash
tf fmt -check -recursive; echo "fmt: $?"
tf init -backend=false && tf validate
tflint --init && tflint; echo "tflint: $?"
```

Corrige lo que diga TFLint: borra la variable y añade `required_version = ">= 1.7"` al bloque `terraform` del módulo. Repite hasta que `tflint` termine con código 0.

### 3. Pruebas

Crea `tests/servicio.tftest.hcl` y `tests/simulado.tftest.hcl` con el contenido de la lección.

```bash
tf test
tofu init -backend=false && tofu test
```

Después, cambia en `simulado.tftest.hcl` el valor esperado `"pro-pagos-abc123"` por `"pro-pagos-abc999"` y vuelve a ejecutar `tf test -filter=tests/simulado.tftest.hcl`. Deja el valor bueno al terminar.

### 4. Política sobre el plan

Crea una configuración raíz que use el módulo con un permiso inseguro. En `~/lab-iac/05/raiz/main.tf`:

```hcl
terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.9"
    }
  }
}

resource "local_file" "config" {
  filename        = "${path.module}/salida/app.conf"
  content         = "modo=prueba\n"
  file_permission = "0666"
}
```

Guarda la política de la lección en `~/lab-iac/05/raiz/policy/terraform.rego` y ejecuta, desde `~/lab-iac/05/raiz` (redefine el *alias* `tf` en esa carpeta, porque monta `$PWD` al definirse):

```bash
cd ~/lab-iac/05/raiz
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w hashicorp/terraform:1.17.3'
tf init && tf plan -out=plan.bin
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w hashicorp/terraform:1.17.3 show -json plan.bin > plan.json
docker run --rm -v "$PWD":/project -w /project openpolicyagent/conftest:v0.71.1 test plan.json; echo "conftest: $?"
```

Corrige el permiso a `0644`, vuelve a generar el plan y el JSON, y repite.

### 5. Análisis de seguridad

```bash
docker run --rm -v "$PWD":/tf -w /tf bridgecrew/checkov:3.4.14 -d /tf --framework terraform --compact --quiet
docker run --rm -v "$PWD":/tf -w /tf aquasec/trivy:0.77.0 config .
```

Repite con el ejemplo de AWS de la lección en otra carpeta (solo se analiza: no ejecutes `init`).

### 6. Limpieza

```bash
cd ~ && rm -rf ~/lab-iac/05
```

No se ha creado infraestructura fuera de la carpeta: `terraform test` destruye lo que crea, y la configuración raíz no se aplicó.

### Preguntas

1. ¿Qué detecta TFLint que `validate` no detecta?
2. ¿Por qué pasa `rechaza_cero_replicas` si la validación falla?
3. ¿Qué dice Conftest con `0666` y con `0644`, y con qué código termina en cada caso?
4. ¿Qué encuentran Checkov y Trivy en el módulo `servicio`, y por qué?

### Solución orientativa

1. La variable `propietario` sin usar (`terraform_unused_declarations`) y la falta de `required_version` (`terraform_required_version`). Para `validate`, las dos cosas son correctas.
2. Porque declara `expect_failures = [var.replicas]`: la prueba comprueba que la validación **rechaza** el valor. Si la validación no fallara, la prueba fallaría.
3. Con `0666`: `FAIL - plan.json - main - local_file.config: permiso 0666 escribible por todos` y código 1. Con `0644`: `2 tests, 2 passed` y código 0.
4. Nada que señalar: sus reglas cubren nubes, Kubernetes y otros formatos, no los proveedores `local` y `random`. Un análisis limpio no significa que el código sea seguro, solo que ninguna de sus reglas aplica; por eso las reglas propias van en la política.
