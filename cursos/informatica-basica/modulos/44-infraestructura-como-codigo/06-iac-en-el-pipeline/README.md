# Infraestructura como código en el *pipeline*

## Objetivos de aprendizaje

- **6.1** Diseñar el flujo de una *pull request* de infraestructura: plan visible, revisión, aprobación y `apply` del plan revisado.
- **6.2** Detectar la deriva con una ejecución programada y `-detailed-exitcode`.
- **6.3** Dar al *pipeline* credenciales efímeras con OIDC en vez de claves guardadas.
- **6.4** Relacionar la infraestructura como código con GitOps y conocer las alternativas al *pipeline* propio.
- **6.5** Reconocer cuándo no compensa automatizar el `apply` y qué hacer en su lugar.

El flujo de trabajo de esta lección se validó con **actionlint 1.7.12** el 2026-12-05, con las versiones vigentes de las acciones (`actions/checkout` v7, `hashicorp/setup-terraform` v4, `aws-actions/configure-aws-credentials` v6, `actions/upload-artifact` v7 y `actions/download-artifact` v8). **No se ha ejecutado** en GitHub contra una cuenta de nube: necesita una cuenta y un rol configurados. Los comportamientos de Terraform en que se apoya (códigos de salida de `plan` y rechazo de un plan obsoleto) sí se comprobaron con Terraform 1.17.3. Los conceptos de CI/CD y de GitHub Actions se explican en el tema *CI/CD y GitOps*; aquí solo se aplican a la infraestructura.

## El flujo de una *pull request* de infraestructura

En una aplicación, la CI compila y prueba. En infraestructura, lo que hay que revisar es **el plan**: qué se va a crear, cambiar o destruir. El flujo habitual:

```mermaid
sequenceDiagram
    actor DEV as Desarrollador
    participant GH as Pull request
    participant CI as Pipeline
    actor REV as Revisor
    participant NUBE as Plataforma
    DEV->>GH: abre la PR con el cambio en .tf
    GH->>CI: fmt, validate, análisis y plan
    CI->>NUBE: lee el estado real (rol de solo lectura)
    CI-->>GH: publica el plan
    REV->>GH: revisa el código y el plan, y aprueba
    DEV->>GH: fusiona en main
    GH->>CI: plan de main, guardado como artefacto
    REV->>CI: aprueba el entorno de producción
    CI->>NUBE: apply del plan guardado (rol de despliegue)
    Note over CI,NUBE: si el estado cambió desde el plan, Terraform lo rechaza
```

```nodos
DEV:
  titulo: Desarrollador
  texto: Propone el cambio en código. No necesita permisos de escritura en producción.
GH:
  titulo: Pull request
  texto: Donde se ven a la vez el cambio de código y el plan que produce.
CI:
  titulo: Pipeline
  texto: Ejecuta las comprobaciones de la lección 5, el plan y, tras la aprobación, el apply. Obtiene credenciales efímeras con OIDC.
REV:
  titulo: Revisor
  texto: Aprueba la PR y, aparte, el despliegue en producción (regla de protección del entorno).
NUBE:
  titulo: Plataforma
  texto: La nube, el clúster o el servicio que gestiona la configuración.
```

Tres decisiones de diseño, con su motivo:

| Decisión | Por qué |
|---|---|
| El plan se publica en la PR (en el resumen del trabajo o como comentario) | El revisor aprueba lo que va a pasar, no solo el diff del código |
| El `apply` usa el **plan guardado** (`plan.bin`), no uno nuevo | Se aplica exactamente lo que se revisó. Si el estado cambió entretanto, Terraform responde `Error: Saved plan is stale` y no aplica nada (comprobado con Terraform 1.17.3) |
| Un solo `apply` a la vez por entorno (`concurrency` en GitHub Actions) | El bloqueo del estado haría fallar al segundo; mejor que espere su turno |

El plan guardado contiene los valores en claro, igual que el estado (lección 3): se guarda como artefacto con retención corta (un día) y con OpenTofu se puede cifrar con el bloque `encryption`.

### El flujo de trabajo

```yaml
name: infraestructura

on:
  pull_request:
    paths: ["infra/**"]
  push:
    branches: [main]
    paths: ["infra/**"]
  schedule:
    - cron: "0 6 * * 1-5"

permissions:
  contents: read

concurrency:
  group: infra-pro
  cancel-in-progress: false

env:
  TF_IN_AUTOMATION: "1"
  TF_INPUT: "0"

defaults:
  run:
    working-directory: infra/entornos/pro

jobs:
  plan:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    outputs:
      cambios: ${{ steps.plan.outputs.cambios }}
    steps:
      - uses: actions/checkout@v7
      - uses: hashicorp/setup-terraform@v4
        with:
          terraform_version: 1.17.3
          terraform_wrapper: false
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/infra-solo-lectura
          aws-region: eu-south-2
      - run: terraform fmt -check -recursive
      - run: terraform init
      - run: terraform validate
      - id: plan
        run: |
          set +e
          terraform plan -detailed-exitcode -no-color -out=plan.bin
          codigo=$?
          set -e
          if [ "$codigo" -eq 1 ]; then exit 1; fi
          echo "cambios=$([ "$codigo" -eq 2 ] && echo si || echo no)" >> "$GITHUB_OUTPUT"
          terraform show -no-color plan.bin > plan.txt
          { echo '```text'; cat plan.txt; echo '```'; } >> "$GITHUB_STEP_SUMMARY"
      - name: Avisar de la deriva
        if: github.event_name == 'schedule' && steps.plan.outputs.cambios == 'si'
        run: |
          echo "::error::Hay deriva: producción no coincide con el código"
          exit 1
      - if: github.event_name == 'push' && steps.plan.outputs.cambios == 'si'
        uses: actions/upload-artifact@v7
        with:
          name: plan-pro
          path: infra/entornos/pro/plan.bin
          retention-days: 1

  apply:
    needs: plan
    if: github.event_name == 'push' && needs.plan.outputs.cambios == 'si'
    runs-on: ubuntu-latest
    environment: produccion
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@v7
      - uses: hashicorp/setup-terraform@v4
        with:
          terraform_version: 1.17.3
          terraform_wrapper: false
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/infra-despliegue
          aws-region: eu-south-2
      - uses: actions/download-artifact@v8
        with:
          name: plan-pro
          path: infra/entornos/pro
      - run: terraform init
      - run: terraform apply plan.bin
```

Las piezas que importan:

| Pieza | Qué hace |
|---|---|
| `TF_IN_AUTOMATION` y `TF_INPUT=0` | Salida pensada para automatización y error inmediato si faltara un valor, en vez de quedarse esperando una respuesta |
| `terraform_wrapper: false` | La acción de HashiCorp envuelve `terraform` por defecto para exponer su salida como *outputs* del paso; sin el envoltorio, el *script* recibe directamente la salida y el código de salida de Terraform |
| `-detailed-exitcode` | `plan` termina con **0** si no hay cambios, **1** si hay un error y **2** si hay cambios (comprobado con Terraform 1.17.3) |
| `environment: produccion` | El trabajo de `apply` espera a que un revisor apruebe el entorno, si se configuraron revisores obligatorios en él |
| Dos roles | El plan solo necesita leer (y escribir el bloqueo del estado); solo el `apply`, tras la aprobación, asume el rol que puede cambiar cosas |
| `terraform apply plan.bin` | Aplica el plan guardado sin volver a preguntar: la aprobación ya se dio en el entorno |

Con OpenTofu el flujo es el mismo, con `opentofu/setup-opentofu@v2` (entradas `tofu_version` y `tofu_wrapper`) y `tofu` en vez de `terraform`.

Un detalle de seguridad: en las *pull requests* que vienen de un *fork*, GitHub no pasa los secretos y el `GITHUB_TOKEN` solo tiene permisos de lectura, así que el trabajo no obtiene `id-token: write` ni puede pedir credenciales a la nube. Es lo que se quiere: un plan ejecuta el código de la PR, y los proveedores pueden ejecutar programas (por ejemplo, la fuente de datos `external`), así que alguien de fuera podría usar las credenciales del plan.

## Detectar la deriva

El trabajo programado (`schedule`, de lunes a viernes a las 6:00 UTC) ejecuta el mismo plan sobre `main`. Si el código de salida es **2**, hay diferencias entre `main` y la realidad: alguien cambió algo a mano, o un cambio se fusionó y no se aplicó. El trabajo falla y GitHub avisa.

| Resultado | Qué hacer |
|---|---|
| Código 0 | Nada: la realidad coincide con `main` |
| Código 2 por un cambio manual bueno | Llevarlo al código con una PR |
| Código 2 por un cambio manual malo | Aplicar `main` por el flujo normal para deshacerlo |
| Código 2 por algo que cambia solo (una etiqueta que pone la plataforma) | Ignorar ese atributo con `lifecycle { ignore_changes = [...] }`, con un comentario que diga por qué |
| Código 1 | El plan falló (credenciales caducadas, API caída): investigar, no es deriva |

## Credenciales efímeras con OIDC

La forma antigua era guardar una clave de acceso de larga duración como secreto del repositorio. Si se filtra, sirve hasta que alguien la revoque. Con **OIDC** (OpenID Connect), GitHub emite para cada ejecución un token firmado que dice qué repositorio, rama o entorno lo pide. El proveedor de nube confía en GitHub, comprueba esas condiciones y entrega credenciales que caducan en poco tiempo.

```mermaid
flowchart LR
    JOB["<b>Trabajo de GitHub Actions</b><br/>permissions: id-token: write"]
    TOK["<b>Token OIDC</b><br/>repo, rama, entorno"]
    NUBE["<b>Proveedor de nube</b><br/>confía en GitHub"]
    ROL["<b>Rol de despliegue</b><br/>solo environment produccion"]
    CRED["<b>Credenciales temporales</b><br/>caducan solas"]
    JOB -->|"pide"| TOK
    TOK -->|"presenta"| NUBE
    NUBE -->|"comprueba las condiciones"| ROL
    ROL --> CRED
    CRED -.->|"usa"| JOB
    class JOB proceso
    class TOK,CRED dato
    class NUBE servicio
    class ROL decision
    class TOK,ROL foco
```

```nodos
JOB:
  titulo: Trabajo de GitHub Actions
  texto: Necesita el permiso id-token write para pedir el token. Sin él, la acción de credenciales falla.
TOK:
  concepto: oidc
NUBE:
  titulo: Proveedor de nube
  texto: Tiene registrado a GitHub como proveedor de identidad y valida la firma del token.
ROL:
  titulo: Condiciones del rol
  texto: El rol solo se entrega si el token viene del repositorio, la rama o el entorno indicados. Así, una rama cualquiera no puede desplegar en producción.
CRED:
  titulo: Credenciales temporales
  texto: Sirven para esta ejecución y caducan solas. No hay ninguna clave guardada que se pueda filtrar.
```

| Situación | Opción |
|---|---|
| La plataforma admite OIDC (las grandes nubes, HashiCorp Vault, muchos servicios) | OIDC, con condiciones por repositorio y entorno |
| Un servicio que solo admite claves de API | Un secreto del entorno, con el mínimo permiso posible, rotado con regularidad y solo disponible tras la aprobación |
| Pruebas en local | Tus credenciales personales, nunca las del *pipeline* |

El ejemplo usa AWS solo porque es el caso más documentado; los servicios de AWS quedan fuera de esta biblioteca. La idea es la misma en cualquier plataforma que admita OIDC.

## Infraestructura como código y GitOps

El tema *CI/CD y GitOps* define GitOps con cuatro principios: estado declarativo, versionado en Git, **extraído** por un agente y **reconciliado continuamente**. El flujo de esta lección cumple los dos primeros, pero el *pipeline* **empuja** los cambios y solo reconcilia cuando se fusiona algo o cuando se ejecuta el trabajo programado.

| | *Pipeline* con Terraform u OpenTofu | Agente al estilo GitOps |
|---|---|---|
| Quién aplica | La CI, tras una aprobación | Un controlador que corre de forma continua |
| Deriva | Se detecta en el plan programado y se corrige por PR | Se corrige sola en minutos |
| Revisión del cambio | El plan en la PR, con aprobación explícita | El diff de Git; el plan no siempre se ve antes |
| Ejemplos | GitHub Actions, Atlantis, HCP Terraform | Crossplane; Flux con tofu-controller |

Para infraestructura, la corrección automática es un arma de doble filo: deshacer en segundos un cambio de red hecho a mano durante una incidencia puede empeorarla. Por eso lo más común es el *pipeline* con aprobación y la deriva como aviso. Si la organización ya lo gestiona todo con Kubernetes y GitOps, **Crossplane** o el **tofu-controller** de Flux llevan la reconciliación a la infraestructura.

Otras formas de ejecutar el mismo flujo sin escribirlo:

| Herramienta | Idea |
|---|---|
| **Atlantis** (Apache 2.0) | Servidor propio que ejecuta `plan` y `apply` desde comentarios de la PR y bloquea cada directorio mientras la PR está abierta |
| **HCP Terraform** | Servicio de HashiCorp que guarda el estado, ejecuta los planes y aplica políticas Sentinel |
| Plataformas comerciales compatibles con OpenTofu | Lo mismo para OpenTofu; se eligen por coste y por dónde quieres guardar el estado |

## Cuándo no compensa

Automatizar el `apply` tiene un coste: el *pipeline*, los roles, los entornos y su mantenimiento.

| Situación | En vez de un *pipeline* con `apply` automático |
|---|---|
| Un laboratorio personal o una prueba de concepto de una semana | `plan` y `apply` en local, con el estado en un *backend* remoto si lo comparte alguien |
| Una sola persona cambia la infraestructura dos veces al año | Comprobaciones de la lección 5 en la CI, y `apply` manual desde un equipo de confianza, anotado en la PR |
| Recursos que no se pueden recrear y cambian muy poco (la cuenta raíz, el DNS principal) | Código y plan en la PR, pero `apply` manual por dos personas |
| Recursos de vida muy corta creados por las propias aplicaciones (entornos efímeros por PR) | Que los cree la plataforma de despliegue, no el repositorio de infraestructura |

En todos los casos se mantiene lo esencial: el código en Git y el plan revisado antes de aplicar.

## Puntos clave

- Lo que se revisa en una PR de infraestructura es el plan; publícalo junto al diff.
- Aplica el plan guardado tras la aprobación del entorno; si el estado cambió, Terraform lo rechaza como `stale`.
- `plan -detailed-exitcode` devuelve 0, 1 o 2: un trabajo programado lo usa para avisar de la deriva.
- OIDC da credenciales temporales condicionadas al repositorio y al entorno; nada de claves guardadas. Separa el rol del plan (lectura) del rol del `apply`.
- El plan guarda valores en claro: artefactos con retención corta, o cifrados con OpenTofu.
- El *pipeline* empuja; GitOps reconcilia. Para infraestructura, lo habitual es aprobar y avisar de la deriva, no corregirla sola.
- Si el cambio es raro o el riesgo es alto, `apply` manual revisado: lo que no se negocia es el código en Git y el plan revisado.

## Referencias

Consultadas el 2026-12-05.

- HashiCorp, [Running Terraform in automation](https://developer.hashicorp.com/terraform/tutorials/automation/automate-terraform), [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) (`-detailed-exitcode`, `-out`) y [variables de entorno](https://developer.hashicorp.com/terraform/cli/config/environment-variables).
- [hashicorp/setup-terraform](https://github.com/hashicorp/setup-terraform) y [opentofu/setup-opentofu](https://github.com/opentofu/setup-opentofu).
- GitHub, [eventos: pull_request desde forks](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect), [OIDC en AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) y [entornos de despliegue](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments).
- [aws-actions/configure-aws-credentials](https://github.com/aws-actions/configure-aws-credentials).
- [OpenGitOps](https://opengitops.dev/), [Crossplane](https://www.crossplane.io/), [tofu-controller](https://github.com/flux-iac/tofu-controller) y [Atlantis](https://github.com/runatlantis/atlantis).
- [actionlint](https://github.com/rhysd/actionlint).

## Práctica: el *pipeline* en tu equipo

**Objetivo:** reproducir en local las piezas del *pipeline* que no necesitan nube (plan guardado, plan obsoleto, códigos de salida para la deriva) y validar el flujo de trabajo de GitHub Actions con actionlint.

**Requisitos:** Docker y Git. Se comprobó el 2026-12-05 con Terraform 1.17.3, el proveedor `local` 2.9.1 y actionlint 1.7.12. El flujo de trabajo no se ejecuta en GitHub: necesitaría una cuenta de nube y un rol con OIDC.

### 1. Preparar

```bash
mkdir -p ~/lab-iac/06 && cd ~/lab-iac/06
alias tf='docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e TF_IN_AUTOMATION=1 -v "$PWD":/w -w /w hashicorp/terraform:1.17.3'
```

Sin `-it`: así se comporta como en la CI, sin preguntas. Crea `main.tf`:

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
  file_permission = "0644"
}
```

### 2. Códigos de salida

```bash
tf init
tf plan -detailed-exitcode > /dev/null; echo "sin aplicar: $?"
tf apply -auto-approve > /dev/null
tf plan -detailed-exitcode > /dev/null; echo "aplicado: $?"
echo "cambio manual" >> salida/app.conf
tf plan -detailed-exitcode > /dev/null; echo "con deriva: $?"
echo 'resource "x" {' > roto.tf
tf plan -detailed-exitcode > /dev/null; echo "con error: $?"
rm roto.tf
tf apply -auto-approve > /dev/null
```

Escribe un *script* `deriva.sh` (POSIX `sh`, porque la imagen de Terraform no trae `bash`) que haga lo mismo que el trabajo programado del flujo: termina con 0 si no hay cambios, avisa y termina con 1 si hay deriva, y termina con 1 si el plan falla. Pruébalo dentro de la imagen, sin y con deriva:

```bash
docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD":/w -w /w \
  --entrypoint sh hashicorp/terraform:1.17.3 deriva.sh; echo "deriva.sh: $?"
```

### 3. Aplicar el plan revisado

```bash
sed -i 's/modo=prueba/modo=real/' main.tf
tf plan -out=plan.bin
tf show plan.bin          # lo que revisaría el revisor
tf apply plan.bin
cat salida/app.conf
```

### 4. Un plan obsoleto

```bash
sed -i 's/modo=real/modo=final/' main.tf
tf plan -out=viejo.bin > /dev/null
tf apply -auto-approve > /dev/null     # otro cambio llega antes
tf apply viejo.bin
```

### 5. Validar el flujo de trabajo

```bash
git init -q .
mkdir -p .github/workflows
# copia en .github/workflows/infraestructura.yml el flujo de la lección
docker run --rm -v "$PWD":/repo -w /repo rhysd/actionlint:1.7.12 -no-color; echo "actionlint: $?"
```

Después, borra `id-token: write` del trabajo `apply` y quita `terraform_wrapper: false`. ¿Lo detecta actionlint? ¿Qué pasaría al ejecutarlo en GitHub?

### 6. Limpieza

```bash
tf destroy -auto-approve
cd ~ && rm -rf ~/lab-iac/06
```

### Preguntas

1. ¿Qué códigos de salida obtuviste en el paso 2?
2. ¿Qué responde `apply viejo.bin`? ¿Por qué es una buena noticia?
3. ¿Por qué el *pipeline* aplica `plan.bin` y no ejecuta `apply -auto-approve`?
4. ¿Qué detecta actionlint en el paso 5 y qué no?

### Solución orientativa

1. 2 sin aplicar (hay cambios), 0 tras aplicar, 2 con la deriva (el proveedor ve el fichero distinto y propone crearlo de nuevo) y 1 con el error de sintaxis.
2. `Error: Saved plan is stale` y `The given plan file can no longer be applied because the state was changed by another operation after the plan was created.` No se aplica nada: lo revisado ya no corresponde a la realidad, y hay que planificar otra vez.
3. Porque `apply -auto-approve` calcula un plan nuevo en ese momento, que puede no ser el que se revisó si alguien cambió algo entretanto. Con el plan guardado se aplica exactamente lo aprobado, o nada.
4. Es un flujo válido sin esas dos líneas, así que actionlint no se queja: valida la sintaxis, las expresiones y los *scripts*, no si los permisos bastan. En GitHub, sin `id-token: write` la acción de credenciales no podría pedir el token OIDC y el trabajo fallaría. Sin `terraform_wrapper: false`, el *script* del plan recibiría la salida y el código del envoltorio de la acción, no directamente los de Terraform; desactivarlo es la forma segura de leer el código de salida.

Una solución orientativa de `deriva.sh`, comprobada con ShellCheck; con deriva imprime `Hay deriva:` y `# local_file.config will be created`, y termina con 1:

```bash
#!/bin/sh
set -u
terraform plan -detailed-exitcode -no-color > plan.txt
codigo=$?
case "$codigo" in
  0) echo "Sin deriva" ;;
  2) echo "Hay deriva:"; grep -E '^  #' plan.txt; exit 1 ;;
  *) echo "El plan falló (código $codigo)"; exit 1 ;;
esac
```
