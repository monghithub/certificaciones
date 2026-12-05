# El estado

## Objetivos de aprendizaje

- **3.1** Explicar qué guarda el estado y por qué Terraform lo necesita.
- **3.2** Configurar un *backend* remoto con bloqueo y explicar para qué sirve el bloqueo.
- **3.3** Proteger los secretos que acaban en el estado.
- **3.4** Incorporar recursos existentes con `import` y reorganizar el código con `moved` y `removed` sin destruir nada.
- **3.5** Recuperarse de errores con las órdenes de `terraform state`, las copias del estado y `force-unlock`.

Se comprobó el 2026-12-05 con Terraform 1.17.3 y OpenTofu 1.13.11 en Docker, con un PostgreSQL 17 local como *backend*. El *backend* S3 solo se validó en sintaxis, porque necesita una cuenta de AWS.

## Qué es el estado

Tras cada `apply`, Terraform escribe el **estado**: un fichero JSON (`terraform.tfstate` en el *backend* local) que relaciona cada dirección de la configuración con el objeto real y sus atributos.

| Dirección en el código | Objeto real (lo que guarda el estado) |
|---|---|
| `random_pet.servicio` | `id = "dev-neutral-lamb"` |
| `docker_container.web` | El identificador del contenedor, su imagen, sus puertos… |

Sin él, Terraform no sabría qué objetos son suyos. Lo usa para:

- **Saber qué gestiona.** Si un recurso desaparece del código, el estado dice qué objeto hay que destruir. Ansible, que no guarda estado, no puede hacerlo (lección 1).
- **Calcular el plan.** Compara configuración, estado y la realidad refrescada.
- **Ir más rápido.** Guarda atributos que no hay que volver a pedir en cada operación.

Dos consecuencias prácticas: **nadie edita el estado a mano** (para eso están las órdenes y bloques de esta lección), y **el estado es tan sensible como lo que describe**.

## Backends remotos y bloqueo

Con el *backend* local, el estado vive en el portátil de quien aplicó. Si otra persona aplica desde su equipo, cada uno tiene una versión distinta y los dos pueden crear lo mismo dos veces. Un **backend remoto** guarda el estado en un sitio compartido, y casi todos ofrecen **bloqueo**: mientras una operación puede escribir el estado, nadie más puede.

```mermaid
sequenceDiagram
    participant A as Ana
    participant B as Bruno
    participant BE as Backend remoto
    A->>BE: apply: pide el bloqueo
    BE-->>A: bloqueo concedido
    B->>BE: plan: pide el bloqueo
    BE-->>B: Error acquiring the state lock
    Note over B: espera o reintenta con -lock-timeout
    A->>BE: escribe el estado nuevo y libera el bloqueo
    B->>BE: plan: pide el bloqueo
    BE-->>B: bloqueo concedido, lee el estado de Ana
```

```nodos
A:
  titulo: Ana
  texto: Aplica un cambio. Mientras dura, tiene el bloqueo del estado.
B:
  titulo: Bruno
  texto: Intenta planificar a la vez. El backend lo rechaza en vez de dejarle leer un estado a medio escribir.
BE:
  concepto: bloqueo-de-estado
```

Este *backend* guarda el estado en PostgreSQL. La cadena de conexión no va en el código: se da con la variable de entorno `PG_CONN_STR`.

```hcl
terraform {
  backend "pg" {}
}
```

```bash
docker network create iac-net
docker run -d --name iac-pg --network iac-net -e POSTGRES_PASSWORD=iac -e POSTGRES_DB=estado postgres:17-alpine
docker run --rm -it --network iac-net -v "$PWD":/w -w /w \
  -e PG_CONN_STR="postgres://postgres:iac@iac-pg/estado?sslmode=disable" \
  hashicorp/terraform:1.17.3 apply
```

Con un `apply` en marcha (un recurso `time_sleep` de 40 segundos), un segundo `plan` desde otra terminal respondió:

```text
Error: Error acquiring the state lock

Error message: Workspace is already locked: default
Lock Info:
  ID:        edfa5ed7-7459-b81e-6cee-33006aeccb96
  Operation: OperationTypePlan
  Version:   1.17.3
```

`Operation: OperationTypePlan` se refiere a la operación que tiene el bloqueo: `apply` empieza calculando un plan. Con `-lock-timeout=5m`, el segundo proceso espera en vez de fallar.

En una nube, lo habitual es el *backend* de su almacenamiento de objetos. Con S3, desde Terraform 1.11 el bloqueo se hace con un fichero en el propio *bucket* (`use_lockfile`), y los argumentos de DynamoDB que se usaban antes están obsoletos:

```hcl
terraform {
  backend "s3" {
    bucket       = "empresa-estado-terraform"
    key          = "pro/red/terraform.tfstate"
    region       = "eu-south-2"
    encrypt      = true
    use_lockfile = true
  }
}
```

Validado con `init -backend=false` y `validate` en Terraform 1.17.3 y OpenTofu 1.13.11; sin credenciales, `init` falla con `No valid credential sources found`, como se espera.

| Situación | *Backend* |
|---|---|
| Aprender o probar en solitario | Local |
| Un equipo en una nube | El almacenamiento de objetos de esa nube, con bloqueo y versiones del objeto activadas |
| Sin nube, con una base de datos disponible | `pg` |
| Se quiere un servicio que además ejecute los planes y guarde el historial | HCP Terraform u otra plataforma de automatización (lección 6) |

Un detalle de `init`: el bloque `backend` **no admite variables**. Los valores que cambian por entorno se pasan con `terraform init -backend-config=pro.hcl` o con variables de entorno, y nunca se escriben credenciales en él.

## Secretos en el estado

Este recurso genera una contraseña y la expone como salida sensible:

```hcl
resource "random_password" "bd" {
  length  = 20
  special = false
}

output "clave" {
  value     = random_password.bd.result
  sensitive = true
}
```

`terraform output` muestra `clave = <sensitive>`, pero el estado guardado en PostgreSQL la tiene en claro:

```text
"result": "rkqAnQL5f372A99KQA0f"
```

La documentación de Terraform lo dice expresamente: `sensitive` solo oculta el valor en la salida; el estado y los planes guardados lo contienen. Cómo protegerlo:

| Medida | Qué evita |
|---|---|
| *Backend* remoto cifrado en reposo y con acceso restringido | Que cualquiera con acceso al almacenamiento lo lea |
| Registro de auditoría de quién lee el estado | Accesos que nadie detecta |
| No versionar nunca `terraform.tfstate` ni los planes guardados | Que el secreto quede para siempre en el historial de Git |
| Valores efímeros (`ephemeral`, Terraform 1.10+) y argumentos de solo escritura (`*_wo`, Terraform 1.11+), si el proveedor los ofrece | Que el secreto llegue a guardarse |
| Generar y guardar el secreto en un gestor de secretos y que la aplicación lo lea de ahí | Que pase por Terraform |
| **Cifrado del estado** de OpenTofu | Que el *backend* vea el estado en claro |

### Cifrado del estado en OpenTofu

OpenTofu (desde la 1.7) puede cifrar el estado y los planes en el cliente, antes de enviarlos al *backend*:

```hcl
terraform {
  encryption {
    key_provider "pbkdf2" "clave" {
      passphrase = var.frase_estado
    }

    method "aes_gcm" "cifrado" {
      keys = key_provider.pbkdf2.clave
    }

    state {
      method = method.aes_gcm.cifrado
    }

    plan {
      method = method.aes_gcm.cifrado
    }
  }
}

variable "frase_estado" {
  type      = string
  sensitive = true
}
```

Con `TF_VAR_frase_estado` en el entorno, el estado quedó como `{"serial":1,…,"encrypted_data":"vtTKr7wp…"}`, sin rastro de la contraseña. Con otra frase, OpenTofu se negó a leerlo (`decryption failed for all provided methods`), y Terraform 1.17.3 rechaza el bloque (`Unsupported block type`), porque es exclusivo de OpenTofu. Si se pierde la frase, se pierde el estado: guárdala en un gestor de secretos. En producción es mejor un gestor de claves (`key_provider` como `aws_kms`, `gcp_kms`, `azure_vault` u `openbao`).

## Importar, mover y retirar sin destruir

Tres bloques cambian lo que gestiona el estado **desde el código**, con el cambio visible en el plan y revisable en la *pull request*:

| Bloque | Situación | Desde |
|---|---|---|
| `import` | Algo existe (creado a mano o por otra herramienta) y debe pasar a gestionarse | Terraform 1.5 |
| `moved` | Has renombrado un recurso o lo has metido en un módulo | Terraform 1.1 |
| `removed` | Un recurso sale del código, pero el objeto real debe seguir existiendo | Terraform 1.7 |

OpenTofu admite los tres. Las órdenes `terraform import`, `state mv` y `state rm` hacen lo mismo de forma inmediata, sin plan ni revisión: quedan para emergencias.

### `import`

Una contraseña de base de datos ya existe y se quiere gestionar. Se escribe el recurso como debe quedar y un bloque `import` con el identificador que pide el proveedor (para `random_password`, el propio valor; para otros recursos, su id en la plataforma):

```hcl
import {
  to = random_password.heredada
  id = "Clave-Heredada-2024"
}

resource "random_password" "heredada" {
  length = 19
}
```

```text
  # random_password.heredada will be imported
Plan: 1 to import, 0 to add, 0 to change, 0 to destroy.
```

Tras aplicar, un segundo plan no propone cambios. El bloque `import` se puede borrar o dejar como registro de dónde salió el recurso: una vez importado no hace nada.

`terraform plan -generate-config-out=generado.tf` escribe un **borrador** del bloque `resource` a partir del objeto real. Es experimental y hay que revisarlo: con un contenedor de Docker creado a mano, la configuración generada producía `Plan: 1 to import, 1 to add, 0 to change, 1 to destroy`, es decir, lo importaba y lo **reemplazaba** (ver [errores comunes](errores.md)). La regla: un plan de importación correcto solo tiene `to import`.

### `moved`

Renombrar `random_password.heredada` a `random_password.bd` sin más hace que Terraform destruya uno y cree otro (`Plan: 1 to add, 0 to change, 1 to destroy`), porque para él son direcciones distintas. Con `moved`:

```hcl
moved {
  from = random_password.heredada
  to   = random_password.bd
}
```

```text
  # random_password.heredada has moved to random_password.bd
Plan: 0 to add, 0 to change, 0 to destroy.
```

Los bloques `moved` se dejan en el código mientras alguien pueda tener un estado con la dirección antigua; en un módulo compartido, durante varias versiones.

### `removed`

Para que un recurso deje de gestionarse **sin destruirlo** (por ejemplo, porque pasa a otro equipo), se borra su bloque y se añade:

```hcl
removed {
  from = random_password.bd

  lifecycle {
    destroy = false
  }
}
```

```text
 # random_password.bd will no longer be managed by Terraform, but will not be destroyed
Plan: 0 to add, 0 to change, 0 to destroy.
```

OpenTofu lo cuenta aparte: `Plan: 0 to add, 0 to change, 0 to destroy, 1 to forget.`

| Situación | Herramienta |
|---|---|
| Adoptar algo creado a mano | Bloque `import`, con el plan revisado |
| Renombrar o mover a un módulo | Bloque `moved` |
| Dejar de gestionar sin destruir | Bloque `removed` con `destroy = false` |
| Destruir algo que ya no hace falta | Borrar su bloque y revisar el `-` del plan |
| Emergencia, sin tiempo para una *pull request* | `terraform state mv` / `state rm`, y llevar el cambio al código después |

## Recuperarse de errores

| Problema | Qué hacer |
|---|---|
| El estado quedó bloqueado porque un proceso murió | Comprobar que nadie está aplicando y `terraform force-unlock <ID>`, con el ID del mensaje de error |
| Un `apply` falló a medias | Volver a planificar: lo que se creó ya está en el estado y el plan propone solo lo que falta |
| Alguien cambió algo a mano y el cambio es bueno | Llevarlo al código. `terraform plan -refresh-only` muestra qué ha cambiado fuera de Terraform; `apply -refresh-only` actualiza el estado sin tocar la infraestructura |
| Se estropeó el estado | Recuperar una versión anterior: el *backend* local guarda `terraform.tfstate.backup` y cada orden `state` deja una copia con marca de tiempo; en S3 o similares, las versiones del objeto. `terraform state pull > copia.json` guarda una copia antes de cualquier operación delicada |
| Un recurso está en el estado pero ya no existe | Normalmente el refresco lo detecta solo y el plan propone crearlo. Si no debe crearse, `terraform state rm` |

Las órdenes de emergencia, probadas con un `terraform_data`:

```text
$ terraform state mv terraform_data.a terraform_data.b
Move "terraform_data.a" to "terraform_data.b"
Successfully moved 1 object(s).

$ terraform state rm terraform_data.b
Removed terraform_data.b
Successfully removed 1 resource instance(s).
```

Cada una dejó una copia `terraform.tfstate.<marca>.backup`. `state mv` sin cambiar también el código hace que el siguiente plan proponga destruir y crear: por eso es mejor `moved`, que cambia código y estado a la vez.

## Puntos clave

- El estado relaciona cada dirección del código con un objeto real. Sin él, Terraform no sabe qué gestiona.
- En equipo, *backend* remoto con bloqueo: solo una operación escribe a la vez.
- El estado guarda los secretos en claro; `sensitive` solo los oculta en pantalla. Protege el *backend*, no versiones el estado y, en OpenTofu, puedes cifrarlo.
- `import`, `moved` y `removed` cambian lo gestionado desde el código, con plan y revisión; `state mv`/`rm` son para emergencias.
- Un plan de importación correcto solo dice `to import`; si dice `destroy`, la configuración no coincide con lo real.
- Ante un error, primero `state pull` como copia y un plan; `force-unlock` solo si nadie está trabajando.

## Referencias

Consultadas el 2026-12-05.

- HashiCorp, [State](https://developer.hashicorp.com/terraform/language/state), [State locking](https://developer.hashicorp.com/terraform/language/state/locking) y [Manage sensitive data](https://developer.hashicorp.com/terraform/language/state/sensitive-data).
- HashiCorp, [Backends](https://developer.hashicorp.com/terraform/language/backend), [backend pg](https://developer.hashicorp.com/terraform/language/backend/pg) y [backend s3](https://developer.hashicorp.com/terraform/language/backend/s3).
- HashiCorp, [Import](https://developer.hashicorp.com/terraform/language/import), [Refactoring con moved](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring) y [bloque removed](https://developer.hashicorp.com/terraform/language/block/removed).
- HashiCorp, [state mv](https://developer.hashicorp.com/terraform/cli/commands/state/mv), [state rm](https://developer.hashicorp.com/terraform/cli/commands/state/rm) y [force-unlock](https://developer.hashicorp.com/terraform/cli/commands/force-unlock).
- Notas de versión de Terraform: [1.1](https://github.com/hashicorp/terraform/blob/v1.1/CHANGELOG.md) (`moved`), [1.5](https://github.com/hashicorp/terraform/blob/v1.5/CHANGELOG.md) (`import`), [1.7](https://github.com/hashicorp/terraform/blob/v1.7/CHANGELOG.md) (`removed`) y [1.11](https://github.com/hashicorp/terraform/blob/v1.11/CHANGELOG.md) (bloqueo nativo en S3).
- OpenTofu, [State encryption](https://opentofu.org/docs/language/state/encryption/) y [backend pg](https://opentofu.org/docs/language/settings/backends/pg/).

## Errores comunes

### «La configuración que genera `-generate-config-out` está lista para aplicar»

Es un borrador. Se probó a importar un contenedor de Docker creado a mano con `docker run -d --name heredado -p 127.0.0.1:18082:80 nginx:1.29-alpine`. El fichero generado tenía 63 líneas y le faltaba el bloque `ports`, y el plan decía:

```text
  # docker_container.heredado must be replaced
  # Warning: this will destroy the imported resource
      + env = (known after apply) # forces replacement
Plan: 1 to import, 1 to add, 0 to change, 1 to destroy.
```

Ni siquiera escribiendo el recurso a mano con nombre, imagen y puertos se evitó el reemplazo: el proveedor de Docker (4.7.0) no reconstruye bien algunos atributos de un contenedor importado. Aplicar ese plan habría destruido el contenedor que se quería adoptar. La corrección: revisar el plan hasta que solo diga `to import`; si el proveedor no lo permite, recrear el recurso con Terraform en una ventana de mantenimiento en vez de importarlo.

### «Renombro el recurso y Terraform lo entiende»

Para Terraform, `random_password.heredada` y `random_password.bd` son direcciones distintas: sin un bloque `moved`, el plan destruye uno y crea otro. Con una contraseña es un susto; con una base de datos, una pérdida de datos.

### «Si borro el bloque, el recurso deja de gestionarse»

Borrar el bloque `resource` hace que el siguiente `apply` **destruya** el objeto (`will be destroyed (because … is not in configuration)`). Para dejar de gestionarlo sin destruirlo, `removed` con `destroy = false`.

### «`sensitive = true` cifra el valor en el estado»

No cifra nada: solo lo oculta en pantalla. El estado y los planes guardados lo tienen en claro. Ver [Secretos en el estado](README.md#secretos-en-el-estado).

### «Si el estado está bloqueado, `force-unlock` y listo»

Si el bloqueo es de un `apply` que sigue en marcha (en otro equipo, en la CI), liberarlo permite dos escrituras a la vez y puede corromper el estado. Antes, comprueba quién lo tiene (`Who`, `Created` en el mensaje) y si sigue trabajando.

### «Edito el JSON del estado para arreglarlo»

Un error de formato o de `serial` deja el estado inservible. Para mover, quitar o importar recursos están los bloques y las órdenes `state`; si de verdad hace falta tocar el JSON, primero `state pull` como copia, y el cambio se sube con `state push` tras revisarlo con otra persona.

## Práctica: estado compartido, bloqueo, secretos y refactorización

**Objetivo:** guardar el estado en PostgreSQL, provocar un conflicto de bloqueo, encontrar un secreto en el estado y reorganizar el código sin destruir nada.

**Requisitos:** Docker. Se comprobó el 2026-12-05 con Terraform 1.17.3, OpenTofu 1.13.11, PostgreSQL 17 y los proveedores `random` 3.9.1 y `time` 0.14.2.

### 1. PostgreSQL como *backend*

```bash
mkdir -p ~/lab-iac/03 && cd ~/lab-iac/03
docker network create iac-net
docker run -d --name iac-pg --network iac-net -e POSTGRES_PASSWORD=iac -e POSTGRES_DB=estado postgres:17-alpine
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w --network iac-net \
  -e PG_CONN_STR="postgres://postgres:iac@iac-pg/estado?sslmode=disable" hashicorp/terraform:1.17.3'
```

La contraseña `iac` es solo para la práctica. Crea `main.tf`:

```hcl
terraform {
  backend "pg" {}

  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.9"
    }
    time = {
      source  = "hashicorp/time"
      version = "~> 0.13"
    }
  }
}

resource "random_password" "bd" {
  length  = 20
  special = false
}

resource "time_sleep" "lento" {
  create_duration = "40s"
}

output "clave" {
  value     = random_password.bd.result
  sensitive = true
}
```

```bash
tf init
tf apply -auto-approve
```

### 2. Provocar un conflicto de bloqueo

En una terminal, fuerza que el recurso lento se cree otra vez:

```bash
tf apply -replace=time_sleep.lento -auto-approve
```

Mientras espera, en **otra** terminal (en la misma carpeta y con el mismo `alias`), ejecuta `tf plan`.

### 3. Buscar el secreto

```bash
tf output
docker exec iac-pg psql -U postgres -d estado -tAc "select data from terraform_remote_state.states" | grep -o '"result": "[^"]*"'
```

### 4. Renombrar sin destruir

Cambia el nombre del recurso `random_password.bd` a `random_password.principal` (también en el `output`) y ejecuta `tf plan`. Después añade:

```hcl
moved {
  from = random_password.bd
  to   = random_password.principal
}
```

y vuelve a planificar. Aplica.

### 5. Dejar de gestionar sin destruir

Borra el bloque `resource "random_password" "principal"`, el `output` y el `moved`, y añade:

```hcl
removed {
  from = random_password.principal

  lifecycle {
    destroy = false
  }
}
```

Planifica y aplica. Comprueba con `tf state list` qué queda.

### 6. Limpieza

```bash
tf destroy -auto-approve
docker rm -f iac-pg && docker network rm iac-net
cd ~ && rm -rf ~/lab-iac/03
```

### Preguntas

1. ¿Qué responde el `plan` de la segunda terminal?
2. ¿Qué muestra `tf output` y qué hay en la base de datos?
3. ¿Qué propone el plan del paso 4 sin el bloque `moved`, y con él?
4. ¿Qué queda en el estado tras el paso 5? ¿Se destruyó la contraseña?

### Solución orientativa

1. `Error: Error acquiring the state lock` con `Workspace is already locked: default` y la información del bloqueo (ID, versión, fecha). Cuando termina el `apply`, el `plan` funciona.
2. `clave = <sensitive>`; en la base de datos, `"result": "…"` con la contraseña en claro. `sensitive` no protege el estado.
3. Sin `moved`: `Plan: 1 to add, 0 to change, 1 to destroy` (destruiría la contraseña y generaría otra). Con `moved`: `random_password.bd has moved to random_password.principal` y `Plan: 0 to add, 0 to change, 0 to destroy`.
4. Solo `time_sleep.lento`. La contraseña no se destruyó: el plan avisó de que `will no longer be managed by Terraform, but will not be destroyed`. Con `random_password` no hay ningún objeto externo, pero con un recurso real (una base de datos) seguiría existiendo y habría que gestionarla desde otro sitio o importarla de nuevo.
