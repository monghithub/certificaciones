# Qué es la infraestructura como código

## Objetivos de aprendizaje

- **1.1** Explicar qué problema resuelve la infraestructura como código.
- **1.2** Distinguir el enfoque declarativo del imperativo y explicar la idempotencia.
- **1.3** Reconocer la deriva y explicar cómo la reduce la infraestructura inmutable.
- **1.4** Elegir una herramienta según la situación: Terraform, OpenTofu, Pulumi, Ansible o las nativas de cada nube.
- **1.5** Explicar el cambio de licencia de Terraform y el origen de OpenTofu.

> **Herramientas de este tema, en una línea**
>
> | Herramienta | Qué problema resuelve | La idea en una línea |
> |---|---|---|
> | [Terraform](#terraform-y-opentofu) | Crear y cambiar infraestructura de cualquier plataforma | Declarativo con HCL y estado; licencia BSL desde la 1.6 |
> | [OpenTofu](#terraform-y-opentofu) | Lo mismo, con licencia abierta | *Fork* de Terraform con MPL 2.0, en la Linux Foundation |
> | [Pulumi](#pulumi) | Infraestructura con un lenguaje de programación | TypeScript, Python, Go… en vez de HCL |
> | [Ansible](#ansible) | Configurar máquinas que ya existen | Tareas idempotentes por SSH, sin agentes |
> | [Nativas de cada nube](#herramientas-nativas-y-crossplane) | Infraestructura de una sola nube | CloudFormation (AWS), Bicep (Azure) |

## El problema: servidores que nadie sabe rehacer

Imagina una tienda en línea con un servidor que un compañero montó hace tres años: instaló paquetes, abrió puertos y retocó ficheros de configuración a mano. Funciona, pero nadie sabe exactamente qué tiene. Si se rompe, rehacerlo lleva días; si hace falta un segundo servidor igual para pruebas, saldrá parecido, no igual. Martin Fowler llama a esto un **servidor copo de nieve**: único e irrepetible.

La **infraestructura como código** (*infrastructure as code*, IaC) consiste en describir servidores, redes, bases de datos y permisos en ficheros de texto que se tratan como el código de la aplicación: se guardan en Git, se revisan en una *pull request*, se prueban y se aplican con una herramienta. Fowler resume sus prácticas, tomadas del libro *Infrastructure as Code* de Kief Morris (O'Reilly; la 3.ª edición es de 2025): ficheros de definición en vez de cambios a mano, todo versionado, pruebas continuas, cambios pequeños y servicios disponibles durante los cambios.

| Sin infraestructura como código | Con infraestructura como código |
|---|---|
| Cambios a mano en una consola web o por SSH | Cambios en un fichero, revisados en una *pull request* |
| «¿Quién abrió este puerto y por qué?» | El historial de Git dice quién, cuándo y por qué |
| Crear el entorno de pruebas lleva días y sale distinto | El mismo código crea entornos iguales en minutos |
| Recuperarse de un desastre depende de la memoria de alguien | Se vuelve a aplicar el código |

**Cuándo no compensa:** un experimento de usar y tirar que nadie va a repetir. Ahí basta la consola o la línea de órdenes; en cuanto el recurso tenga que durar o repetirse, se pasa a código.

## Declarativo frente a imperativo

Con el enfoque **imperativo** se escriben los pasos. Este *script* crea un servidor web con Docker:

```bash
docker run -d --name web -p 127.0.0.1:18081:80 nginx:1.29-alpine
```

La primera vez funciona. La segunda falla, porque el contenedor ya existe:

```text
docker: Error response from daemon: Conflict. The container name "/web" is already in use by container "03a59b…".
```

Para que el *script* sea seguro de repetir hay que añadir comprobaciones («si existe, no lo crees; si existe pero con otro puerto, bórralo y créalo»), y cada recurso nuevo multiplica los casos.

Con el enfoque **declarativo** se describe el resultado y la herramienta calcula los pasos:

```hcl
resource "docker_container" "web" {
  name  = "iac-web"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = 18081
    ip       = "127.0.0.1"
  }
}
```

Al aplicarlo por primera vez, Terraform crea el contenedor. La segunda vez compara lo que hay con lo que pide el código y responde:

```text
No changes. Your infrastructure matches the configuration.
```

Esa propiedad se llama **idempotencia**: aplicar lo mismo una o diez veces deja el sistema igual. Es lo que permite ejecutar la herramienta desde un *pipeline* sin miedo. El ejemplo completo está en la [práctica](practica.md) y se explica en la lección 2.

| Situación | Enfoque |
|---|---|
| Crear y mantener recursos que deben existir de forma estable | Declarativo |
| Una tarea puntual con orden fijo (migrar datos, rotar una clave) | Imperativo, con un *script* revisado |
| Configurar paquetes y ficheros dentro de una máquina | Herramienta con tareas idempotentes (Ansible) |

## Deriva e infraestructura inmutable

La **deriva** (*drift*) es la diferencia entre lo que dice el código y lo que hay de verdad, casi siempre por un cambio manual «urgente». Las herramientas declarativas la detectan: antes de proponer cambios leen el estado real.

```mermaid
flowchart LR
    COD[("<b>Código en Git</b><br/>estado deseado")]
    HER["<b>Terraform / OpenTofu</b><br/>compara y planifica"]
    REAL["<b>Infraestructura real</b>"]
    MAN["<b>Cambio manual</b><br/>urgente, sin revisar"]
    PLAN["<b>Plan</b><br/>diferencias a corregir"]
    COD --> HER
    REAL -->|"lee lo que hay"| HER
    HER --> PLAN
    PLAN -->|"apply"| REAL
    MAN -.->|"provoca deriva"| REAL
    class COD dato
    class HER servicio
    class REAL componente
    class MAN aviso
    class PLAN proceso
    class HER,MAN foco
```

```nodos
COD:
  concepto: declarativo
  seccion: 44-infraestructura-como-codigo/01-que-es-la-iac#declarativo-frente-a-imperativo
HER:
  concepto: terraform
REAL:
  titulo: Infraestructura real
  texto: Lo que existe de verdad. La herramienta la lee antes de cada plan para comparar.
MAN:
  concepto: deriva
PLAN:
  concepto: plan
```

Si la deriva se corrige volviendo a aplicar el código, el cambio manual se pierde. Si el cambio era bueno, hay que llevarlo al código. Por eso la regla es que **los cambios entran por el código**.

La **infraestructura inmutable** va un paso más allá: no se modifica un servidor que ya existe. Cada cambio construye una imagen nueva (por ejemplo, una imagen de contenedor) y sustituye las instancias antiguas. No hay nada que derive, y volver atrás es desplegar la imagen anterior. Es la misma idea que el tema *Contenedores y Docker* aplica a las imágenes.

| Situación | Opción |
|---|---|
| Servidores o contenedores sin estado, construidos desde una imagen | Inmutable: reemplazar en vez de modificar |
| Una base de datos con datos locales | No se reemplaza a la ligera: se separan los datos (volumen, servicio gestionado) y el resto se trata como inmutable |
| Una corrección urgente en producción | Se hace en el código y se aplica por el *pipeline*; si no hay más remedio que tocar a mano, se lleva al código en el mismo día |

## Terraform y OpenTofu

**Terraform** describe la infraestructura con el lenguaje **HCL** y habla con cada plataforma mediante **proveedores** (*providers*): hay proveedores para nubes, Kubernetes, Docker, GitHub, DNS y cientos de servicios más. Guarda un **estado** con lo que gestiona (lección 3).

**OpenTofu** es una bifurcación (*fork*) de Terraform con el mismo lenguaje, los mismos comandos (`tofu` en vez de `terraform`) y acceso a los mismos proveedores. Todos los ejemplos de este tema se ejecutaron con las dos herramientas.

### El cambio de licencia y el origen de OpenTofu

| Fecha | Hecho | Fuente |
|---|---|---|
| 10-08-2023 | HashiCorp anuncia que sus productos pasan de la licencia abierta MPL 2.0 a la **Business Source License 1.1** (BSL) en las versiones futuras | Blog de HashiCorp |
| 25-08-2023 | Al no revertirse el cambio, la comunidad publica el *fork*, entonces llamado OpenTF | Blog de OpenTofu |
| 07-09-2023 | Terraform 1.5.7, la última versión con MPL 2.0 | Versiones en GitHub |
| 20-09-2023 | La Linux Foundation acoge el proyecto con el nombre **OpenTofu**, con apoyo comprometido de más de 140 organizaciones | Nota de prensa de la Linux Foundation |
| 04-10-2023 | Terraform 1.6.0, la primera con BSL 1.1 | Versiones y `LICENSE` en GitHub |
| 10-01-2024 | OpenTofu 1.6.0, primera versión estable | Versiones en GitHub |
| 27-02-2025 | IBM completa la compra de HashiCorp | Nota de prensa de IBM |
| 23-04-2025 | La CNCF acepta OpenTofu como proyecto *sandbox* | Ficha de la CNCF |

Qué permite la BSL de Terraform, según su fichero `LICENSE` (consultado el 2026-12-05): se puede usar en producción, también dentro de una empresa, siempre que no se ofrezca a terceros como producto alojado o integrado que **compita** con las versiones de pago de IBM. Cada versión pasa a MPL 2.0 **cuatro años** después de publicarse. La BSL no está en la lista de licencias aprobadas por la Open Source Initiative (OSI), y esa pérdida de la licencia abierta es lo que motivó el *fork*.

| Situación | Herramienta |
|---|---|
| Quieres licencia abierta y gobierno neutral | OpenTofu |
| Necesitas cifrar el estado sin un servicio externo | OpenTofu (lección 3) |
| La organización usa HCP Terraform o funciones exclusivas de Terraform | Terraform |
| Vendes un producto que gestiona Terraform para terceros | OpenTofu, o consulta la licencia con tu departamento legal antes de usar Terraform |

Las dos versiones vigentes al escribir esta lección son **Terraform 1.17.3** (2 de diciembre de 2026) y **OpenTofu 1.13.11** (30 de noviembre de 2026). Desde la bifurcación cada una añade funciones propias, así que la compatibilidad es alta pero no total: comprueba las notas de versión antes de cambiar de una a otra.

## Pulumi

**Pulumi** (Apache 2.0) describe la infraestructura con lenguajes de programación generales: TypeScript, Python, Go, .NET o Java, además de YAML. También es declarativo (el programa construye el estado deseado y el motor calcula la diferencia) y también guarda un estado, en su servicio Pulumi Cloud o en un almacenamiento propio (S3, PostgreSQL, un directorio local…).

**Cuándo sí:** el equipo prefiere su lenguaje habitual, con funciones, clases y pruebas unitarias. **Cuándo no:** si quieres un lenguaje limitado que fuerce configuraciones simples y que lean igual personas sin perfil de desarrollo, Terraform u OpenTofu encajan mejor.

## Ansible

**Ansible** (GPL 3.0) automatiza tareas sobre máquinas que ya existen: se conecta por SSH sin instalar agentes y ejecuta *playbooks* en YAML con módulos idempotentes («este paquete instalado», «este fichero con este contenido»). Es **gestión de la configuración** más que aprovisionamiento.

**Cuándo sí:** instalar y configurar software en servidores o equipos de red. **Cuándo no:** para crear y destruir recursos y llevar la cuenta de lo que existe, usa Terraform u OpenTofu, que guardan un estado; Ansible no sabe qué creó la vez anterior. Es habitual combinarlos: Terraform crea las máquinas y Ansible las configura. Con infraestructura inmutable, la configuración se hace al construir la imagen.

## Herramientas nativas y Crossplane

Cada nube tiene su herramienta: **AWS CloudFormation** (plantillas JSON o YAML) y **Bicep** en Azure. Solo sirven para su nube y el estado lo guarda el propio servicio. Los servicios de AWS y Azure quedan fuera de esta biblioteca; basta con reconocerlas.

**Crossplane** (proyecto de la CNCF) gestiona infraestructura externa como recursos de Kubernetes que unos controladores reconcilian sin parar, al estilo de GitOps. Tiene sentido si la organización ya lo opera todo con Kubernetes; si no, Terraform u OpenTofu en un *pipeline* es más sencillo (lección 6).

| Situación | Herramienta |
|---|---|
| Infraestructura de varias plataformas con un lenguaje sencillo y revisable | Terraform u OpenTofu |
| El equipo quiere programar la infraestructura en TypeScript o Python | Pulumi |
| Configurar software en máquinas existentes | Ansible |
| Todo en una sola nube y el equipo ya conoce su herramienta | CloudFormation o Bicep |
| Todo se opera desde Kubernetes con GitOps | Crossplane |

## Puntos clave

- La infraestructura como código trata la infraestructura como software: ficheros en Git, revisión, pruebas y aplicación automática.
- Declarativo describe el resultado; la herramienta calcula los pasos y es idempotente: repetir no cambia nada.
- La deriva aparece con los cambios manuales; la herramienta la detecta al leer el estado real, y la solución es que los cambios entren por el código.
- La infraestructura inmutable reemplaza en vez de modificar, y así no deriva.
- Terraform pasó de MPL 2.0 a BSL 1.1 en la versión 1.6.0 (octubre de 2023); OpenTofu es el *fork* abierto (MPL 2.0) en la Linux Foundation y la CNCF.
- Pulumi usa lenguajes de programación; Ansible configura máquinas existentes; CloudFormation y Bicep sirven para una sola nube.

## Referencias

Consultadas el 2026-12-05.

- Martin Fowler, [InfrastructureAsCode](https://martinfowler.com/bliki/InfrastructureAsCode.html), [SnowflakeServer](https://martinfowler.com/bliki/SnowflakeServer.html) e [ImmutableServer](https://martinfowler.com/bliki/ImmutableServer.html).
- Kief Morris, *Infrastructure as Code*, 3.ª edición, O'Reilly, 2025 ([ficha de Thoughtworks](https://www.thoughtworks.com/insights/books/infrastructure-as-code-3rd-ed)).
- HashiCorp, [HashiCorp adopts the Business Source License](https://www.hashicorp.com/en/blog/hashicorp-adopts-business-source-license) (10-08-2023) y [fichero LICENSE de Terraform](https://github.com/hashicorp/terraform/blob/main/LICENSE).
- OpenTofu, [OpenTofu announces fork of Terraform](https://opentofu.org/blog/opentofu-announces-fork-of-terraform/) (25-08-2023) y [manifiesto](https://opentofu.org/manifesto/).
- Linux Foundation, [Announcing OpenTofu](https://www.linuxfoundation.org/press/announcing-opentofu) (20-09-2023).
- CNCF, [ficha de OpenTofu](https://www.cncf.io/projects/opentofu/).
- IBM, [IBM completes acquisition of HashiCorp](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform) (27-02-2025).
- Versiones en GitHub: [Terraform](https://github.com/hashicorp/terraform/releases) y [OpenTofu](https://github.com/opentofu/opentofu/releases).
- Pulumi, [lenguajes](https://www.pulumi.com/docs/iac/languages-sdks/) y [estado y backends](https://www.pulumi.com/docs/iac/concepts/state-and-backends/).
- Ansible, [Introduction to Ansible](https://docs.ansible.com/projects/ansible/latest/getting_started/introduction.html).
- [Crossplane](https://www.crossplane.io/).

## Práctica: el mismo servidor web, imperativo y declarativo

**Objetivo:** comprobar en tu equipo la diferencia entre un *script* imperativo y una configuración declarativa, y ver cómo la herramienta detecta un cambio manual.

**Requisitos:** Docker y conexión a Internet para descargar las imágenes. No hace falta instalar Terraform: se usa su imagen oficial. Se comprobó con Docker 29.1, Terraform 1.17.3 y el proveedor `kreuzwerker/docker` 4.7.0 el 2026-12-05.

### 1. Preparar la orden `tf`

Terraform se ejecuta en un contenedor con tu usuario, la carpeta actual montada en `/w` y acceso al Docker de tu equipo (para que pueda crear contenedores):

```bash
mkdir -p ~/lab-iac/01 && cd ~/lab-iac/01
alias tf='docker run --rm -it -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -v "$PWD":/w -w /w \
  -v /var/run/docker.sock:/var/run/docker.sock --group-add "$(stat -c %g /var/run/docker.sock)" \
  hashicorp/terraform:1.17.3'
tf version
```

> Dar a un contenedor el *socket* de Docker equivale a darle control total de Docker en tu equipo. Hazlo solo con imágenes oficiales y en tu máquina de prácticas. Para usar OpenTofu, cambia la imagen por `ghcr.io/opentofu/opentofu:1.13.11`.

### 2. El *script* imperativo

```bash
docker run -d --name web -p 127.0.0.1:18080:80 nginx:1.29-alpine
docker run -d --name web -p 127.0.0.1:18080:80 nginx:1.29-alpine
```

Anota qué pasa la segunda vez. Después, borra el contenedor:

```bash
docker rm -f web
```

### 3. La configuración declarativa

Crea `main.tf`:

```hcl
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.7"
    }
  }
}

provider "docker" {
  host = "unix:///var/run/docker.sock"
}

variable "puerto" {
  type    = number
  default = 18081
}

resource "docker_image" "nginx" {
  name         = "nginx:1.29-alpine"
  keep_locally = true
}

resource "docker_container" "web" {
  name  = "iac-web"
  image = docker_image.nginx.image_id

  ports {
    internal = 80
    external = var.puerto
    ip       = "127.0.0.1"
  }
}

output "url" {
  value = "http://127.0.0.1:${var.puerto}"
}
```

Aplícala **dos veces** y comprueba que el servidor responde:

```bash
tf init
tf apply          # escribe yes
tf apply          # escribe yes de nuevo si te lo pide
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:18081
```

### 4. Provocar deriva

Para el contenedor a mano, como haría alguien con prisa, y pide un plan:

```bash
docker stop iac-web
tf plan
```

Después, vuelve a aplicar y comprueba que el servidor responde otra vez.

### 5. Limpieza

```bash
tf destroy        # escribe yes
docker ps -a --filter name=iac-web     # no debe salir nada
```

`keep_locally = true` deja la imagen `nginx:1.29-alpine` en tu equipo; bórrala con `docker image rm nginx:1.29-alpine` si no la quieres. Borra también la carpeta `~/lab-iac/01` cuando acabes.

### Preguntas

1. ¿Qué responde Docker al segundo `docker run`, y qué responde Terraform al segundo `apply`?
2. ¿Qué propone el plan tras `docker stop`, y por qué?
3. Si el cambio manual hubiera sido bueno (por ejemplo, otro puerto), ¿qué tendrías que hacer para no perderlo?

### Solución orientativa

1. Docker falla con `Conflict. The container name "/web" is already in use`: el *script* no es idempotente. Terraform responde `No changes. Your infrastructure matches the configuration.`: compara lo que hay con lo que pide el código y no hace nada.
2. El plan dice `docker_container.web must be replaced` y `Plan: 1 to add, 0 to change, 1 to destroy`. El proveedor ve que el contenedor ya no está en marcha (`must_run` pasa de `false` a `true`) y, como no puede arrancarlo sin recrearlo, propone reemplazarlo. Es deriva: la realidad ya no coincide con el código.
3. Llevar el cambio al código (cambiar `puerto`), revisarlo y aplicarlo. Si solo se aplica el código antiguo, Terraform deshace el cambio manual.
