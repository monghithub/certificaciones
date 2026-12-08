# Terraform en equipo: CI, pruebas, secretos y OpenTofu

## Objetivos de aprendizaje

- **5.1** Comprobar el código antes del plan con fmt, validate y tflint, y saber qué detecta cada uno.
- **5.2** Integrar plan y apply en un flujo de CI con planes guardados y códigos de salida.
- **5.3** Probar módulos con terraform test, mock_provider y expect_failures.
- **5.4** Proteger los secretos sabiendo que el estado los guarda en claro.
- **5.5** Comparar Terraform y OpenTofu: licencia, compatibilidad y diferencias.

Se probó con Terraform 1.17.2, OpenTofu 1.13.9, TFLint 0.66.0 y actionlint 1.7.12. Los flujos de GitHub Actions se estudian en el tema de CI/CD; aquí solo se ve lo propio de Terraform.

## Comprobaciones estáticas

Antes de hablar con ningún proveedor, tres herramientas revisan el código:

| Herramienta | Qué detecta | En el laboratorio |
|---|---|---|
| `terraform fmt -check -recursive` | Formato distinto del canónico (sangría, alineación de `=`) | Con un `x=1` mal alineado devolvió 3 y, con `-diff`, el cambio exacto |
| `terraform validate` | Sintaxis, referencias a cosas que no existen, tipos | Dio por buena una variable sin tipo y sin usar |
| TFLint | Malas prácticas y reglas de cada proveedor | Sobre lo mismo dio 4 avisos y salió con 2 |

Los cuatro avisos de TFLint 0.66.0 (con el conjunto de reglas `terraform` 0.17.0 que trae incluido):

```text
Warning: `sin_usar` variable has no type (terraform_typed_variables)
Warning: [Fixable] variable "sin_usar" is declared but not used (terraform_unused_declarations)
Warning: terraform "required_version" attribute is required (terraform_required_version)
Warning: terraform "required_version" attribute is required (terraform_required_version)
```

`validate` comprueba que la configuración **es válida**; TFLint, que **es razonable**. Los *plugins* de TFLint para cada nube añaden reglas como tipos de instancia inexistentes, que ni `validate` ni el plan detectan hasta el apply.

## Plan y apply en CI

El flujo habitual en equipo: en cada *pull request* se calcula el plan y se publica para revisarlo; al integrar, se aplica **ese** plan.

```mermaid
flowchart LR
    PR["<b>Pull request</b>"]
    E["<b>fmt, validate,<br/>tflint, test</b>"]
    P["<b>plan -out=tfplan</b><br/>se publica para revisar"]
    R{"<b>¿Aprobado?</b>"}
    A["<b>apply tfplan</b><br/>tras integrar"]
    X["<b>Saved plan is stale</b><br/>volver a planificar"]
    PR --> E
    E --> P
    P --> R
    R -->|sí| A
    A -.->|el estado cambió| X
    X -.-> P
    class PR actor
    class E proceso
    class P dato
    class R decision
    class A accion
    class X aviso
    class P,A foco
```

```nodos
PR:
  titulo: Pull request
  texto: Cambio en los .tf. Nadie aplica desde su portátil; la CI es la única que tiene credenciales de escritura.
E:
  titulo: Comprobaciones
  texto: Lo barato y sin credenciales va primero. Si falla el formato, no hace falta planificar.
P:
  concepto: plan
R:
  titulo: Revisión
  texto: Una persona lee el plan, sobre todo los destroy y los must be replaced.
A:
  titulo: Aplicar el plan guardado
  texto: Se aplica exactamente lo revisado. Si el estado cambió entre medias, Terraform lo rechaza.
X:
  titulo: Plan obsoleto
  texto: En el laboratorio, un plan guardado y aplicado después de otro apply falló con «Saved plan is stale».
```

Piezas que lo hacen posible, todas comprobadas:

- **`-detailed-exitcode`**: el plan sale con 0 si no hay cambios, 1 si hay error y 2 si hay cambios. En el laboratorio salió 0 sin cambios y 2 tras borrar un contenedor a mano.
- **`terraform show -json tfplan`**: el plan en JSON, para que un script compruebe, por ejemplo, que no hay ningún `delete`. En el laboratorio dio `[('module.web.docker_container.this', ['create'])]`.
- **Plan obsoleto**: se guardó un plan, otro apply cambió el estado, y al aplicar el guardado: «Error: Saved plan is stale. The given plan file can no longer be applied because the state was changed by another operation after the plan was created.»
- **`init -lockfile=readonly`**: la CI usa las versiones del fichero de bloqueo y no lo modifica.

Un trabajo de GitHub Actions que comprueba y planifica (pasó actionlint 1.7.12 sin avisos; no se ejecutó en GitHub):

```yaml
jobs:
  plan:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: infra
    steps:
      - uses: actions/checkout@v7
      - uses: hashicorp/setup-terraform@v4
        with:
          terraform_version: 1.17.2
      - uses: terraform-linters/setup-tflint@v6
      - run: terraform fmt -check -recursive
      - run: terraform init -input=false -lockfile=readonly
      - run: terraform validate
      - run: tflint --recursive
      - run: terraform test
      - run: terraform plan -input=false -out=tfplan
      - uses: actions/upload-artifact@v7
        with:
          name: tfplan
          path: infra/tfplan
```

El fichero `tfplan` contiene valores del estado, secretos incluidos. En el laboratorio, el plan guardado de una configuración con un `random_password` era un ZIP con `tfplan`, `tfstate`, `tfstate-prev`, la configuración y el fichero de bloqueo, y la contraseña aparecía 6 veces en claro. Como artefacto, necesita la misma protección que el estado.

## terraform test

`terraform test` (1.6+) ejecuta los ficheros `*.tftest.hcl` del directorio `tests/`. Cada bloque `run` hace un `plan` o un `apply` y comprueba condiciones con `assert`. Desde la 1.7, `mock_provider` sustituye un proveedor por uno falso que no llama a ninguna API y genera valores para los atributos calculados.

```hcl
mock_provider "docker" {}

variables {
  nombre = "lab-terraform-prueba"
  imagen = "nginx:1.27-alpine"
}

run "publica_los_puertos_pedidos" {
  command = plan

  module {
    source = "./modules/servicio"
  }

  variables {
    puertos = [
      { interno = 80, externo = 18300 },
      { interno = 443, externo = 18301 },
    ]
  }

  assert {
    condition     = length(docker_container.this.ports) == 2
    error_message = "Se esperaban dos bloques ports."
  }
}

run "rechaza_nombres_sin_prefijo" {
  command = plan

  module {
    source = "./modules/servicio"
  }

  variables {
    nombre = "web"
  }

  expect_failures = [var.nombre]
}
```

Resultado, con un tercer `run` en modo `apply` contra el *mock*:

```text
tests/servicio.tftest.hcl... in progress
  run "publica_los_puertos_pedidos"... pass
  run "rechaza_nombres_sin_prefijo"... pass
  run "sin_puertos_no_publica_nada"... pass
tests/servicio.tftest.hcl... pass

Success! 3 passed, 0 failed.
```

Ningún contenedor llegó a crearse: el `apply` del tercer `run` se hizo contra el proveedor simulado. Al romper a propósito una aserción, la salida mostró la diferencia entre lo obtenido y lo esperado, y `terraform test` salió con código 1. Al quitar `expect_failures`, el segundo `run` falló con el error de validación «El nombre debe empezar por lab-terraform-.»: `expect_failures` convierte el fallo esperado en éxito.

| Situación | Opción |
|---|---|
| Comprobar la lógica de un módulo (expresiones, `dynamic`, validaciones) | `command = plan` con `mock_provider`: rápido y sin credenciales |
| Comprobar que el proveedor acepta de verdad la configuración | `run` en modo `apply` con el proveedor real en una cuenta o un entorno de pruebas; Terraform destruye lo creado al terminar |
| Comprobar que una entrada inválida se rechaza | `expect_failures` con la variable o el recurso que debe fallar |
| Comprobar algo en producción de forma continua | Bloques `check` o un plan programado, no `terraform test` |

## Secretos y estado

Marcar un valor como `sensitive` lo oculta en la salida, pero **no lo cifra**:

```hcl
resource "random_password" "db" {
  length  = 20
  special = false
}

output "password_db" {
  value     = random_password.db.result
  sensitive = true
}
```

En el laboratorio:

| Dónde | Qué se vio |
|---|---|
| Plan y salida del apply | `password_db = (sensitive value)` y `<sensitive>` |
| `terraform output` | `password_db = <sensitive>` |
| `terraform output password_db` | La contraseña entre comillas, en claro |
| `terraform.tfstate` | La contraseña en claro dos veces: en el atributo `result` del recurso y en el `value` del output, que solo lleva `"sensitive": true` como etiqueta |

Por eso el estado se trata como un secreto: un backend con cifrado en reposo y acceso restringido, nunca en Git.

Terraform 1.10 añadió los **valores efímeros**, que no se guardan ni en el plan ni en el estado. Una fuente efímera como `ephemeral "random_password"` genera un valor que solo puede ir a sitios que tampoco lo persisten. Al pasarlo al `content` de un `local_file`, `validate` lo rechazó: «Ephemeral values are not valid for "content", because it is not a write-only attribute and must be persisted to state». Los **argumentos de solo escritura** (1.11+, con sufijo `_wo`, como `password_wo`) son los que sí lo aceptan: el proveedor recibe el valor y no lo guarda. Ninguno de los proveedores del laboratorio tiene argumentos de este tipo, así que esa parte no se pudo probar aquí.

| Situación | Opción |
|---|---|
| Una contraseña que Terraform debe pasar a un recurso | Un argumento `_wo` si el proveedor lo ofrece, con el valor de una fuente efímera o de un gestor de secretos |
| Ocultar un valor en la salida de la CI | `sensitive = true`, sabiendo que sigue en el estado |
| Estado con secretos inevitables | Backend con cifrado y acceso mínimo; o el cifrado del estado de OpenTofu |
| Credenciales del proveedor | Variables de entorno o identidad de la CI, no en los `.tf` |

## Terraform frente a OpenTofu

En agosto de 2023 HashiCorp cambió la licencia de Terraform de la MPL 2.0 a la **Business Source License 1.1** (BSL). Su fichero de licencia la aplica a «Terraform Version 1.6.0 or later», y permite el uso en producción salvo para ofrecer a terceros un producto que compita con las versiones de pago. Cada versión pasa a MPL 2.0 a los cuatro años de publicarse. Hoy el licenciante que figura es IBM, que compró HashiCorp.

**OpenTofu** es la bifurcación creada en respuesta por varias empresas del sector a partir del código MPL. Mantiene la MPL 2.0, se aloja en la Linux Foundation y su binario es `tofu`.

Lo que se comprobó con OpenTofu 1.13.9:

- La configuración del laboratorio funcionó sin cambios. `tofu init` descargó los mismos proveedores desde `registry.opentofu.org` y `tofu plan` sobre el estado escrito por Terraform 1.17.2 dijo «No changes».
- El **cifrado del estado** (OpenTofu 1.7+) dejó un `terraform.tfstate` con `serial`, `lineage` y metadatos de la clave (PBKDF2 con SHA-512 y 600 000 iteraciones) y el resto cifrado con AES-GCM: la contraseña ya no aparecía. Con otra frase de paso, `tofu plan` falló con «decryption failed … cipher: message authentication failed».
- Terraform 1.17.2 rechaza ese bloque: «Unsupported block type» en `encryption`. Un estado cifrado ata el proyecto a OpenTofu.

```hcl
terraform {
  encryption {
    key_provider "pbkdf2" "clave" {
      passphrase = var.frase
    }
    method "aes_gcm" "metodo" {
      keys = key_provider.pbkdf2.clave
    }
    state {
      method = method.aes_gcm.metodo
    }
  }
}
```

| Situación | Opción |
|---|---|
| La organización no puede aceptar una licencia que no sea de código abierto | OpenTofu |
| Se usa HCP Terraform o funciones que solo tiene Terraform | Terraform |
| Se necesita cifrar el estado en la propia herramienta | OpenTofu |
| Se quiere cambiar más adelante | Evitar mientras tanto funciones exclusivas de una de las dos; las versiones se han ido separando |

## Puntos clave

- `fmt` comprueba la forma, `validate` la validez y TFLint las buenas prácticas: validate aceptó una variable sin tipo y sin usar que TFLint marcó.
- En CI se planifica en el *pull request*, se revisa el plan y se aplica ese plan guardado; si el estado cambió, falla con «Saved plan is stale».
- `-detailed-exitcode` distingue sin cambios (0), error (1) y cambios (2); `show -json` permite revisar el plan con un script.
- `terraform test` prueba módulos con `run` y `assert`; `mock_provider` evita crear nada y `expect_failures` prueba las validaciones.
- `sensitive` oculta en la salida, pero el estado guarda la contraseña en claro y `terraform output NOMBRE` la muestra.
- Los valores efímeros (1.10+) y los argumentos `_wo` (1.11+) evitan que el secreto llegue al estado, si el proveedor los ofrece.
- Terraform 1.6+ tiene licencia BSL; OpenTofu sigue con MPL 2.0, leyó el estado de Terraform 1.17.2 sin cambios y puede cifrarlo.

## Referencias

- HashiCorp, [terraform fmt](https://developer.hashicorp.com/terraform/cli/commands/fmt), [terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate) y [TFLint](https://github.com/terraform-linters/tflint).
- HashiCorp, [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan) y [terraform apply](https://developer.hashicorp.com/terraform/cli/commands/apply).
- HashiCorp, [Tests](https://developer.hashicorp.com/terraform/language/tests), [Mocks](https://developer.hashicorp.com/terraform/language/tests/mocking) y [terraform test](https://developer.hashicorp.com/terraform/cli/commands/test).
- HashiCorp, [Sensitive data in state](https://developer.hashicorp.com/terraform/language/state/sensitive-data), [Ephemeral resources](https://developer.hashicorp.com/terraform/language/resources/ephemeral) y [Write-only arguments](https://developer.hashicorp.com/terraform/language/resources/ephemeral/write-only).
- Licencias: [Terraform (BSL 1.1)](https://github.com/hashicorp/terraform/blob/main/LICENSE) y [OpenTofu (MPL 2.0)](https://github.com/opentofu/opentofu/blob/main/LICENSE).
- OpenTofu, [FAQ](https://opentofu.org/faq/), [State encryption](https://opentofu.org/docs/language/state/encryption/) y [Migrating from Terraform](https://opentofu.org/docs/intro/migration/).
