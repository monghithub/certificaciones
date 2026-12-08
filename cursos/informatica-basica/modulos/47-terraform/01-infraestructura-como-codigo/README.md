# Infraestructura como código y el ciclo de Terraform

## Objetivos de aprendizaje

- **1.1** Explicar qué es la infraestructura como código y qué problema resuelve frente a la configuración manual.
- **1.2** Distinguir el enfoque declarativo de Terraform del imperativo de un script y relacionarlo con la idempotencia.
- **1.3** Recorrer el ciclo init, plan, apply y destroy y decir qué hace cada paso.
- **1.4** Leer un plan: crear, actualizar, sustituir y destruir, y qué fuerza una sustitución.
- **1.5** Decidir cuándo Terraform es la herramienta adecuada y cuándo conviene otra.

Todo lo que muestra el tema se ejecutó con **Terraform 1.17.2** (linux_amd64) y Docker 29.9.3, con los proveedores kreuzwerker/docker 3.9.0, hashicorp/random 3.9.1, hashicorp/local 2.9.1 y hashicorp/null 3.3.2. No hay ninguna nube: el proveedor de Docker crea contenedores y redes locales, y se gestionan con el mismo ciclo que una máquina virtual o un balanceador en la nube.

## Qué es la infraestructura como código

La **infraestructura como código** (IaC, *infrastructure as code*) consiste en describir servidores, redes, bases de datos, DNS o permisos en ficheros de texto que se guardan en Git, y dejar que una herramienta los cree y los mantenga.

**Por qué existe.** La infraestructura creada a mano en una consola web tiene tres problemas:

| Problema a mano | Con infraestructura como código |
|---|---|
| Nadie sabe exactamente qué se configuró ni por qué | El fichero es la documentación, y Git guarda quién cambió qué |
| Repetir el entorno de pruebas en producción es otra tanda de clics, con otros errores | La misma configuración, con otras variables, crea el otro entorno |
| Un cambio se ve cuando ya está hecho | El cambio se revisa en un *pull request* y su efecto se ve en un plan antes de aplicarlo |

Terraform es una herramienta de IaC de HashiCorp. Su configuración se escribe en **HCL** (HashiCorp Configuration Language) en ficheros `.tf`, y habla con cada plataforma a través de **proveedores**: *plugins* que traducen los bloques de Terraform en llamadas a la API de Docker, de una nube, de GitHub o de Kubernetes.

## Declarativo frente a imperativo

Un script de shell es **imperativo**: dice los pasos. Si se ejecuta dos veces, repite los pasos:

```bash
docker network create lab-terraform-red
docker run -d --name lab-terraform-web --network lab-terraform-red \
  -p 127.0.0.1:18080:80 nginx:1.27-alpine
```

En el laboratorio, repetir un `docker run` con el mismo nombre falló con `Conflict. The container name "/…" is already in use by container …`. Para que el script sea repetible hay que añadir comprobaciones («si no existe, créalo; si existe con otro puerto, bórralo y créalo»), y eso es justo lo que hace Terraform.

Terraform es **declarativo**: se describe el resultado y Terraform calcula los pasos.

```hcl
resource "docker_network" "red" {
  name = "${var.prefijo}-red"
}

resource "docker_container" "web" {
  name  = "${var.prefijo}-web"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.puerto_web
    ip       = "127.0.0.1"
  }

  networks_advanced {
    name = docker_network.red.name
  }
}
```

La consecuencia es la **idempotencia**: aplicar dos veces la misma configuración deja el sistema igual que aplicarla una. En el laboratorio, tras el primer `apply`, un segundo `terraform plan -detailed-exitcode` respondió «No changes. Your infrastructure matches the configuration.» con código de salida 0.

| Situación | Opción |
|---|---|
| Infraestructura que vive meses y se cambia a menudo | Declarativo (Terraform) |
| Tarea puntual de una sola vez, como copiar un fichero | Un comando o un script |
| Pasos que dependen del orden y del resultado del anterior (migrar datos, rotar una clave) | Un script o una herramienta de orquestación; Terraform no está pensado para flujos paso a paso |

## El ciclo init, plan, apply y destroy

```mermaid
flowchart LR
    C["<b>Código .tf</b><br/>en Git"]
    I["<b>terraform init</b><br/>proveedores y backend"]
    P["<b>terraform plan</b><br/>qué cambiaría"]
    A["<b>terraform apply</b><br/>ejecuta el plan"]
    R["<b>Infraestructura real</b><br/>contenedores, redes"]
    E["<b>Estado</b><br/>terraform.tfstate"]
    D["<b>terraform destroy</b><br/>borra lo gestionado"]
    C --> I
    I --> P
    P --> A
    A --> R
    A --> E
    E -.-> P
    R -.-> P
    E -.-> D
    class C dato
    class I,P proceso
    class A accion
    class R servicio
    class E dato
    class D aviso
    class P,E foco
```

```nodos
C:
  titulo: Configuración
  texto: Ficheros .tf con bloques terraform, provider, resource, variable y output. Terraform lee todos los .tf del directorio como un solo conjunto.
I:
  titulo: terraform init
  texto: Descarga los proveedores, crea el fichero de bloqueo de dependencias y prepara el backend del estado. Se repite al cambiar proveedores, módulos o backend.
  enlaces:
    - texto: terraform init
      url: https://developer.hashicorp.com/terraform/cli/commands/init
P:
  concepto: plan
A:
  titulo: terraform apply
  texto: Ejecuta el plan. Sin argumentos calcula uno nuevo y pide confirmación; con un plan guardado (-out) aplica exactamente ese.
R:
  titulo: Infraestructura real
  texto: Lo que existe de verdad. Terraform la consulta en cada plan para detectar cambios hechos fuera.
  seccion: 47-terraform/03-el-estado#la-deriva
E:
  concepto: estado
D:
  titulo: terraform destroy
  texto: Destruye todo lo que figura en el estado. Es un apply con el modo destroy, y también muestra su plan antes.
```

| Paso | Qué hace | En el laboratorio |
|---|---|---|
| `terraform init` | Descarga los proveedores y crea `.terraform.lock.hcl` | Instaló los cuatro proveedores; los de HashiCorp aparecen como «signed by HashiCorp» y el de Docker como «self-signed», porque lo firma su propio autor |
| `terraform fmt` y `terraform validate` | Formato canónico y comprobación de la sintaxis y los tipos | `fmt -check` devolvió 0 y `validate`, «Success! The configuration is valid.» |
| `terraform plan -out=plan.bin` | Calcula los cambios y los guarda | «Plan: 5 to add, 0 to change, 0 to destroy.» |
| `terraform apply plan.bin` | Aplica ese plan sin volver a preguntar | 5 recursos en 2,9 s; `curl` a 127.0.0.1:18080 devolvió 200 |
| `terraform destroy` | Borra lo que está en el estado | «Destroy complete! Resources: 6 destroyed.» |

Un detalle del proveedor de Docker: `docker_image` borra la imagen del equipo al destruirse, salvo que lleve `keep_locally = true`. En el laboratorio se usó así para no borrar una imagen que usaban otros contenedores del servidor, y tras el `destroy` la imagen `nginx:1.27-alpine` seguía allí.

## Leer un plan

El plan es lo más importante que produce Terraform, porque es lo que se revisa antes de tocar nada. Cada recurso lleva un símbolo:

| Símbolo | Acción | Cuándo |
|---|---|---|
| `+` | *create* | Está en la configuración y no en el estado |
| `~` | *update in-place* | Cambia un atributo que el proveedor puede modificar sin recrear |
| `-/+` | *replace* (destruir y crear) | Cambia un atributo que la API no deja modificar; el plan lo marca con `# forces replacement` |
| `-` | *destroy* | Está en el estado y ya no en la configuración |
| `<=` | *read* | Una fuente de datos que se lee durante el apply |

```mermaid
flowchart TB
    E{"<b>¿Está en el estado?</b>"}
    F{"<b>¿Sigue en la configuración?</b>"}
    G{"<b>¿Hay diferencias?</b>"}
    H{"<b>¿Algún atributo fuerza<br/>la sustitución?</b>"}
    C["<b>+ crear</b>"]
    D["<b>- destruir</b>"]
    N["<b>Sin cambios</b>"]
    U["<b>~ actualizar</b>"]
    S["<b>-/+ sustituir</b><br/>forces replacement"]
    E -->|no| C
    E -->|sí| F
    F -->|no| D
    F -->|sí| G
    G -->|no| N
    G -->|sí| H
    H -->|no| U
    H -->|sí| S
    class E,F,G,H decision
    class C,U accion
    class D,S aviso
    class N idea
    class H,S foco
```

```nodos
E:
  titulo: Recurso en el estado
  texto: Terraform compara cada dirección de la configuración con las del estado, después de refrescar el estado con la realidad.
F:
  titulo: Recurso en la configuración
  texto: Si se borra un bloque resource, Terraform entiende que hay que destruir el objeto, salvo que un bloque moved o removed diga otra cosa.
  seccion: 47-terraform/04-modulos-entornos-y-versiones#refactorizar-sin-destruir
G:
  titulo: Diferencias
  texto: Se comparan los argumentos de la configuración con los atributos guardados. Sin diferencias, el recurso no aparece en el plan.
H:
  titulo: Atributos que fuerzan la sustitución
  texto: Lo decide el proveedor según lo que permite la API. En Docker casi todo lo de un contenedor fuerza la sustitución, porque un contenedor no se reconfigura en caliente.
C:
  titulo: Crear
  texto: El símbolo + y la línea «will be created».
D:
  titulo: Destruir
  texto: El símbolo - y la línea «will be destroyed». Conviene leerla dos veces.
N:
  titulo: Sin cambios
  texto: La infraestructura coincide con la configuración; es el resultado de la idempotencia.
U:
  titulo: Actualizar en el sitio
  texto: El objeto se modifica sin perder su identidad (mismo id).
S:
  titulo: Sustituir
  texto: Se destruye y se vuelve a crear, con id nuevo. Para una base de datos o un disco puede significar perder datos.
```

En el laboratorio, cambiar solo el valor de una etiqueta (`labels`) del contenedor dio:

```text
  # docker_container.web must be replaced
-/+ resource "docker_container" "web" {
      - labels { # forces replacement
      + labels { # forces replacement
Plan: 1 to add, 0 to change, 1 to destroy.
```

Un cambio de una etiqueta parece inocente, pero el proveedor de Docker no puede cambiar etiquetas de un contenedor existente y lo sustituye. El `local_file` que usaba el nombre del contenedor no aparecía en el plan, porque el nombre no cambiaba. Por eso se lee el plan entero y no solo el resumen: «1 to destroy» no dice si es un contenedor sin estado o una base de datos.

## Cuándo usar Terraform

| Situación | Opción |
|---|---|
| Crear y mantener redes, máquinas, bases de datos gestionadas, DNS, colas, permisos | Terraform: es su caso principal |
| Arrancar los servicios de una aplicación en un equipo de desarrollo | Docker Compose es más sencillo y está pensado para eso |
| Instalar paquetes y configurar ficheros dentro de un servidor ya creado | Una herramienta de configuración (Ansible, cloud-init) o una imagen preparada |
| Desplegar aplicaciones en un clúster de Kubernetes que cambian varias veces al día | Manifiestos con Helm o GitOps; Terraform puede crear el clúster |
| Infraestructura de un proyecto que solo usa una nube y quiere su herramienta nativa | Se puede usar la de la nube, pero se pierde un flujo común para el resto (DNS, GitHub, monitorización) |

## Puntos clave

- La infraestructura como código describe la infraestructura en ficheros versionados que una herramienta aplica de forma repetible.
- Terraform es declarativo: se describe el resultado y calcula los pasos. Por eso es idempotente: un segundo apply sin cambios no hace nada.
- El ciclo es init (proveedores y backend), plan (qué cambiaría), apply (ejecutar) y destroy (borrar lo gestionado).
- Los proveedores son *plugins* que traducen los recursos en llamadas a la API de cada plataforma.
- En el plan, `+` crea, `~` actualiza, `-/+` sustituye y `-` destruye; `# forces replacement` dice qué atributo obliga a recrear.
- Cambiar una etiqueta de un contenedor Docker lo sustituye: lo que se puede cambiar en el sitio lo decide el proveedor, no Terraform.
- El plan se lee entero antes de aplicarlo; el resumen no dice qué se va a destruir.

## Referencias

- HashiCorp, [What is Terraform?](https://developer.hashicorp.com/terraform/intro) y [The Core Terraform Workflow](https://developer.hashicorp.com/terraform/cli/run).
- HashiCorp, comandos [init](https://developer.hashicorp.com/terraform/cli/commands/init), [plan](https://developer.hashicorp.com/terraform/cli/commands/plan), [apply](https://developer.hashicorp.com/terraform/cli/commands/apply) y [destroy](https://developer.hashicorp.com/terraform/cli/commands/destroy).
- Terraform Registry, [docker_container](https://registry.terraform.io/providers/kreuzwerker/docker/latest/docs/resources/container) del proveedor kreuzwerker/docker.
