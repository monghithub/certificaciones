# El estado: deriva, backends, bloqueo e import

## Objetivos de aprendizaje

- **3.1** Explicar qué guarda el estado y por qué Terraform lo necesita.
- **3.2** Detectar la deriva con un plan y decidir si se corrige o se acepta.
- **3.3** Configurar un backend remoto y explicar el bloqueo del estado.
- **3.4** Incorporar a Terraform un recurso que ya existe con el bloque import.

Todo se probó con Terraform 1.17.2. El backend remoto fue un PostgreSQL 17 en un contenedor del laboratorio.

## Qué guarda el estado

El **estado** es un fichero JSON (`terraform.tfstate` con el backend local) que relaciona cada dirección de la configuración con el objeto real que gestiona:

```text
docker_container.web  →  contenedor 8a8331ac7658… con todos sus atributos
random_pet.sufijo     →  "rare-iguana"
```

**Por qué existe.** Sin él, Terraform no sabría qué contenedor de los que hay en Docker es el suyo, ni si un recurso que ya no está en la configuración se creó con ella y hay que borrarlo. Además guarda los atributos que la API no devuelve o que se generan una sola vez, como el nombre aleatorio de `random_pet` o la contraseña de `random_password`: sin estado, cada plan generaría otro.

El fichero del laboratorio tenía estos campos de cabecera:

| Campo | Valor | Para qué |
|---|---|---|
| `version` | 4 | Formato del fichero |
| `terraform_version` | 1.17.2 | Versión que lo escribió por última vez |
| `serial` | 15 | Se incrementa en cada escritura; detecta estados viejos |
| `lineage` | afaed702… | Identifica la «historia» del estado; dos estados de lineage distinto no son el mismo |

Con el backend local, cada escritura deja la versión anterior en `terraform.tfstate.backup`. Para consultarlo están `terraform state list` y `terraform state show DIRECCIÓN`; **no se edita a mano**.

El estado guarda los **valores sensibles en claro**. En el laboratorio, la contraseña de `random_password` aparecía tal cual en `terraform.tfstate`, aunque el plan la mostraba como `(sensitive value)`. La lección 5 trata este riesgo.

## La deriva

La **deriva** (*drift*) es cualquier diferencia entre la realidad y el estado causada por cambios hechos fuera de Terraform. Antes de calcular el plan, Terraform **refresca** el estado: pregunta a la API por cada objeto. En el laboratorio se provocaron dos derivas:

**1. Borrar el contenedor a mano** con `docker rm -f lab-terraform-web`:

```text
Note: Objects have changed outside of Terraform
  # docker_container.web has been deleted
  ...
  # docker_container.web will be created
Plan: 1 to add, 0 to change, 0 to destroy.
```

Con `-detailed-exitcode`, el plan salió con código 2 (hay cambios), lo que permite detectar la deriva en una tarea programada.

**2. Editar a mano el fichero** que gestiona `local_file`: el plan dijo `local_file.inventario will be created`. El proveedor `local` comprueba el contenido y, si no coincide, considera que el fichero ya no existe y lo vuelve a escribir.

```mermaid
flowchart LR
    R["<b>Realidad</b><br/>contenedor borrado a mano"]
    S["<b>Estado</b><br/>dice que existe"]
    F["<b>Refresco</b><br/>al empezar el plan"]
    D{"<b>¿Se acepta<br/>el cambio?</b>"}
    A["<b>terraform apply</b><br/>vuelve a crearlo"]
    O["<b>Cambiar el código</b><br/>o apply -refresh-only"]
    R --> F
    S --> F
    F --> D
    D -->|no| A
    D -->|sí| O
    class R servicio
    class S dato
    class F proceso
    class D decision
    class A,O accion
    class F,D foco
```

```nodos
R:
  titulo: Cambio fuera de Terraform
  texto: Un docker rm, un cambio en la consola de la nube, otro script. Terraform no lo sabe hasta el siguiente refresco.
S:
  concepto: estado
F:
  titulo: Refresco
  texto: Cada plan lee los objetos reales y compara. Con -refresh=false se salta, y entonces el plan no ve la deriva.
D:
  concepto: deriva
A:
  titulo: Corregir la deriva
  texto: El apply vuelve a dejar la realidad como dice el código. Es lo normal si el cambio manual fue un error.
O:
  titulo: Aceptar la deriva
  texto: Si el cambio manual era correcto, se lleva al código. terraform apply -refresh-only actualiza el estado con la realidad sin cambiar la infraestructura.
  enlaces:
    - texto: Planning modes
      url: https://developer.hashicorp.com/terraform/cli/commands/plan
```

| Situación | Opción |
|---|---|
| Alguien cambió algo a mano por error | `terraform apply` lo deja como dice el código |
| El cambio manual era una corrección urgente que debe quedarse | Llevarlo al código; el siguiente plan sale sin cambios |
| Quieres ver qué ha cambiado fuera sin proponer nada | `terraform plan -refresh-only` |
| Detectar la deriva a diario | Una tarea programada con `plan -detailed-exitcode` que avise si sale 2 |

## Backends remotos y bloqueo

Con el backend local, el estado está en el disco de quien ejecuta Terraform. En equipo eso no sirve: cada persona tendría su copia y dos `apply` a la vez podrían pisarse. Un **backend remoto** guarda el estado en un sitio compartido y, en la mayoría, **lo bloquea** mientras alguien lo está escribiendo.

El laboratorio usó el backend `pg` con un PostgreSQL en un contenedor:

```hcl
terraform {
  backend "pg" {}
}
```

La conexión se pasó por la variable de entorno `PG_CONN_STR`, no en el código: la configuración de un backend no admite variables y no debe llevar contraseñas. El backend creó el esquema `terraform_remote_state` con la tabla `states`, una fila por workspace.

Se lanzaron dos `terraform apply` a la vez sobre una configuración con un `sleep 15`. El segundo falló al instante:

```text
Error: Error acquiring the state lock

Error message: Workspace is already locked: default
Lock Info:
  ID:        de1ef177-a468-48e1-f2eb-8ce7a00e35de
  Operation: OperationTypeApply
  Who:       …@titan
  Version:   1.17.2
```

Mientras tanto, `pg_locks` mostraba un *advisory lock* concedido: así bloquea este backend. Con `-lock-timeout=60s`, el segundo apply esperó a que el primero terminara y luego se ejecutó bien (unos 30 s en total).

```mermaid
sequenceDiagram
    participant A as Apply de Ana
    participant B as Backend pg
    participant L as Apply de Luis
    A->>B: tomar el bloqueo
    B-->>A: concedido
    L->>B: tomar el bloqueo
    B-->>L: ocupado
    alt sin lock-timeout
        Note over L: Error acquiring the state lock
    else con lock-timeout=60s
        L->>B: reintenta
        A->>B: escribe el estado y libera
        B-->>L: concedido
    end
```

```nodos
A:
  titulo: Primer apply
  texto: Toma el bloqueo antes de leer el estado y lo libera al terminar de escribirlo.
B:
  concepto: backend
L:
  concepto: bloqueo-del-estado
```

Con el backend **local** también hay bloqueo: el primer apply creó `.terraform.tfstate.lock.info` y el segundo falló con «Error acquiring the state lock» y «resource temporarily unavailable». Pero solo protege a quien trabaja en ese mismo disco.

| Backend | Comparte el estado | Bloqueo |
|---|---|---|
| `local` | No | Sí, en el mismo equipo |
| `pg` | Sí | Sí, con *advisory locks*; no admite `force-unlock` |
| `s3` | Sí | Con `use_lockfile = true` (desde la 1.10) o con DynamoDB, que va camino de retirarse |
| HCP Terraform | Sí | Sí, gestionado |

Si un proceso muere con el bloqueo tomado, `terraform force-unlock ID` lo libera con el ID que mostró el error. Hay que estar seguro de que nadie lo tiene de verdad: liberarlo con otro apply en marcha deja dos escritores. `-lock=false` desactiva el bloqueo y HashiCorp no lo recomienda.

## Importar lo que ya existe

Un contenedor creado a mano con `docker run --name lab-terraform-manual ...` no lo conoce Terraform. Desde la 1.5, se incorpora con un bloque **import**, que se revisa en el plan como cualquier otro cambio:

```hcl
import {
  to = docker_container.manual
  id = "0e8b73f5d0da254ab96ab73d8968fcc0a5505d0d839e8a750171215bf6dd9e0a"
}
```

`terraform plan -generate-config-out=generado.tf` escribe un borrador del `resource` a partir de lo que lee de la API: 67 líneas en el laboratorio. Pero el primer plan con ese borrador era peligroso:

```text
  # docker_container.manual must be replaced
  # (imported from "0e8b73f5d0da…")
  # Warning: this will destroy the imported resource
      + env = (known after apply) # forces replacement
Plan: 1 to import, 1 to add, 0 to change, 1 to destroy.
```

El proveedor de Docker 3.9.0 no lee `env` al importar, así que cualquier valor de `env` (incluso el del contenedor real, copiado de `docker inspect`) forzaba la sustitución. La solución fue `lifecycle { ignore_changes = [env] }`. Con eso, el plan pasó a «1 to import, 0 to add, 1 to change, 0 to destroy», el apply importó el contenedor **sin recrearlo** (mismo id) y el siguiente plan salió sin cambios.

```mermaid
flowchart LR
    M["<b>Objeto creado a mano</b>"]
    I["<b>Bloque import</b><br/>to + id"]
    G["<b>generate-config-out</b><br/>borrador del resource"]
    P{"<b>¿El plan sustituye<br/>o destruye?</b>"}
    C["<b>Corregir el resource</b><br/>hasta que no lo haga"]
    A["<b>apply</b><br/>queda en el estado"]
    M --> I
    I --> G
    G --> P
    P -->|sí| C
    C --> P
    P -->|no| A
    class M servicio
    class I,G proceso
    class P decision
    class C aviso
    class A accion
    class P,C foco
```

```nodos
M:
  titulo: Objeto existente
  texto: Creado a mano, por otra herramienta o por otra configuración que se está retirando.
I:
  concepto: import
G:
  titulo: Configuración generada
  texto: Un punto de partida, no la solución. Incluye valores por defecto que sobran y puede omitir atributos que el proveedor no lee.
  enlaces:
    - texto: Generating configuration
      url: https://developer.hashicorp.com/terraform/language/import/generating-configuration
P:
  titulo: Revisar el plan del import
  texto: El objetivo es «1 to import» sin destroy. Un «must be replaced» destruiría lo que se quería adoptar.
C:
  titulo: Ajustar el resource
  texto: Añadir lo que falta, quitar lo que sobra y, si un atributo no se lee bien, ignore_changes.
A:
  titulo: Aplicar
  texto: El import se hace en el apply. Después, el bloque import se puede borrar; dejarlo no vuelve a importar.
```

| Situación | Opción |
|---|---|
| Adoptar recursos existentes revisando el cambio en un *pull request* | Bloque `import` (1.5+) |
| Un caso puntual desde la terminal | `terraform import DIRECCIÓN ID`, que escribe en el estado sin pasar por un plan |
| Muchos recursos iguales | Bloques `import` con `for_each` |
| El recurso no importa bien con el proveedor | `ignore_changes` en lo que falle, o recrearlo con Terraform si se puede |

## Puntos clave

- El estado relaciona cada dirección con su objeto real y guarda atributos que no se pueden volver a leer; se consulta con `terraform state`, no a mano.
- `serial` y `lineage` permiten detectar estados viejos o ajenos; cada escritura deja un `.backup`.
- Cada plan refresca el estado: un contenedor borrado a mano aparece como «has been deleted» y el plan propone crearlo.
- La deriva se corrige con apply, o se acepta llevándola al código o con `-refresh-only`.
- Un backend remoto comparte el estado y lo bloquea: dos apply a la vez dieron «Error acquiring the state lock».
- `-lock-timeout` espera al bloqueo; `force-unlock` lo libera a mano, con cuidado; el backend pg no lo admite.
- Un bloque import se revisa en el plan; la configuración generada es un borrador, y en el laboratorio habría destruido el contenedor sin un ajuste.

## Referencias

- HashiCorp, [Purpose of Terraform State](https://developer.hashicorp.com/terraform/language/state/purpose), [State](https://developer.hashicorp.com/terraform/language/state) y [Sensitive data in state](https://developer.hashicorp.com/terraform/language/state/sensitive-data).
- HashiCorp, [Manage resource drift](https://developer.hashicorp.com/terraform/tutorials/state/resource-drift) y [terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan).
- HashiCorp, [Backends](https://developer.hashicorp.com/terraform/language/backend), [Backend pg](https://developer.hashicorp.com/terraform/language/backend/pg), [State locking](https://developer.hashicorp.com/terraform/language/state/locking) y [force-unlock](https://developer.hashicorp.com/terraform/cli/commands/force-unlock).
- HashiCorp, [Import](https://developer.hashicorp.com/terraform/language/import) y [Generating configuration](https://developer.hashicorp.com/terraform/language/import/generating-configuration).
