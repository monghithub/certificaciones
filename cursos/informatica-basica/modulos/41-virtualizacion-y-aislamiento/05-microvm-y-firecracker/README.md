# MicroVM y Firecracker

## Objetivos de aprendizaje

- **5.1** Explicar qué es una microVM y qué elimina de una máquina virtual.
- **5.2** Describir cómo se configura y arranca una microVM con Firecracker.
- **5.3** Explicar sus capas de defensa: KVM, seccomp y jailer.
- **5.4** Usar las instantáneas con criterio y conocer sus riesgos.

## Qué es una microVM

**Definición.** Una máquina virtual con lo **mínimo** para ejecutar una carga concreta: pocos dispositivos, sin BIOS y con arranque directo del núcleo.

**Por qué existe.** El artículo de Firecracker (NSDI 2020) lo plantea así: se creía que había que elegir entre virtualización segura pero pesada y contenedores ligeros pero menos aislados. Un proveedor que mezcla cargas de muchos clientes necesita las dos cosas.

| | VM completa (QEMU, máquina q35) | MicroVM (Firecracker) |
|---|---|---|
| Objetivo | Ejecutar casi cualquier sistema | Cargas breves o densas con Linux |
| Dispositivos | Muchos: PCI, USB, gráficos… | virtio (red, bloque, vsock…), consola serie y un teclado mínimo para reiniciar |
| Arranque | Normalmente con firmware | Directo del núcleo |
| Invitados | Windows, Linux, BSD… | Linux, sobre todo |
| Superficie de ataque | Mayor | Reducida a propósito |

**MicroVM no es sinónimo de Firecracker.** También lo son los VMM Cloud Hypervisor y libkrun, en distinto grado, y QEMU tiene un tipo de máquina `microvm` **inspirado en Firecracker**, sin PCI ni ACPI.

## Firecracker

**Firecracker** es un VMM escrito en Rust, de código abierto, creado en AWS para servicios como Lambda y Fargate. Ocupa el lugar de QEMU: usa **KVM** y ejecuta **una sola microVM por proceso**. Desde la versión 1.18 (noviembre de 2026) admite además, en EC2, *Nitro Sandboxes* como alternativa a KVM.

Se maneja con una **API HTTP sobre un *socket* Unix**: primero se configura y después se arranca.

```mermaid
sequenceDiagram
    participant U as Operador
    participant F as Firecracker
    participant K as KVM
    participant G as Invitado
    U->>F: PUT /boot-source (núcleo)
    U->>F: PUT /drives/rootfs (disco)
    U->>F: PUT /machine-config (CPU y memoria)
    U->>F: PUT /actions (InstanceStart)
    F->>K: crear VM y CPU virtual
    K->>G: KVM_RUN
    Note over G: arranca Linux y ejecuta init
    G-->>F: E/S por virtio
```

```nodos
U:
  titulo: Operador
  texto: Una persona o un programa (un orquestador) que llama a la API por el socket Unix.
F:
  concepto: firecracker
K:
  concepto: kvm
G:
  titulo: Invitado
  texto: Un Linux con su propio núcleo. Firecracker trata sus CPU como código malicioso desde que arrancan.
```

Necesita dos cosas que Docker no te pide: **un núcleo** sin comprimir y **un disco** (o un *initrd*). No entiende imágenes OCI; esa integración la ponen otros proyectos, como Kata.

### Cifras: lo que promete el proyecto y lo medido

| Qué | Especificación del proyecto |
|---|---|
| Memoria añadida por el VMM | ≤ 5 MiB, con 1 CPU y 128 MiB |
| De `InstanceStart` a `/sbin/init` | ≤ 125 ms, con consola serie desactivada y núcleo y disco mínimos |
| Creación sostenida | 5 microVM por núcleo del anfitrión y segundo |

En la práctica de esta lección (Firecracker 1.18, núcleo 6.18 de su CI, AMD Ryzen AI MAX+ 395, **con consola serie**) el invitado llegó a `init` con unos 0,13 s de *uptime*, y restaurar una instantánea de 128 MiB tardó unos 5 ms. El proceso ocupaba unos 58 MB, que **incluyen la memoria que usa el invitado**: no es el sobrecoste.

## Las capas de defensa

```mermaid
flowchart TB
    subgraph J["<b>Jailer</b><br/>chroot, namespaces, cgroups, sin privilegios"]
        subgraph S["<b>Filtros seccomp</b>"]
            subgraph F["<b>Firecracker</b>"]
                G["<b>Invitado</b><br/>no fiable"]
            end
        end
    end
    J --> N["<b>Núcleo del anfitrión</b>"]
    class G aviso
    class N capa
    class G foco
```

```nodos
J:
  concepto: jailer
S:
  concepto: seccomp
F:
  concepto: firecracker
G:
  titulo: Invitado
  texto: Para salir tendría que romper la frontera de KVM, después Firecracker y después las restricciones del proceso.
N:
  titulo: Núcleo del anfitrión
  texto: Solo ve a un proceso sin privilegios con muy pocas llamadas permitidas.
```

1. **KVM y el VMM:** la primera frontera.
2. **seccomp:** Firecracker instala sus filtros por hilo antes de ejecutar código del invitado.
3. **Jailer:** prepara lo que exige privilegios (cgroups, *chroot*), los suelta y ejecuta Firecracker. En producción, el proyecto pide arrancarlo **solo** con él.

Las piezas de la lección 4 no desaparecen: aquí protegen **al VMM**. Dos cosas que Firecracker **no** hace: no filtra el tráfico de red (hay que hacerlo en el anfitrión) y no gestiona las imágenes ni el almacenamiento.

## Instantáneas

Una **instantánea** guarda el estado de la microVM y su memoria; los discos los gestionas tú. Al restaurar, la memoria se carga **bajo demanda** con copia al escribir, y por eso es tan rápida.

| Riesgo | Por qué | Qué hacer |
|---|---|---|
| Clones iguales | Dos copias comparten semillas aleatorias, identificadores y *tokens* | Regenerarlos al restaurar; seguir la guía de aleatoriedad del proyecto |
| Fichero manipulado | Solo se comprueba un CRC, que detecta errores pero no ataques | Cifrar y autenticar los ficheros |
| Conexiones | Las de red pueden perderse y las de vsock se cierran | Reconectar |

## Cuándo usarla y cuándo no

| Situación | Opción |
|---|---|
| Funciones o tareas breves de muchos clientes | MicroVM |
| Ejecutar código generado por un agente de IA | MicroVM, o gVisor si no hay virtualización disponible |
| Escritorio, Windows o dispositivos variados | VM completa |
| Aplicación propia en un clúster de confianza | Contenedor con runc |
| Pods de Kubernetes con núcleo propio | Kata Containers, antes que manejar Firecracker a mano |

## Puntos clave

- Una microVM es una VM recortada: núcleo propio, pocos dispositivos y arranque directo.
- Firecracker es un VMM: un proceso por microVM, con una API por *socket* Unix.
- KVM aísla al invitado; seccomp y el jailer aíslan a Firecracker.
- No usa imágenes OCI ni filtra la red.
- Las instantáneas arrancan en milisegundos, pero clonan los secretos.

## Referencias

- [Diseño](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md), [especificación](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md), [jailer](https://github.com/firecracker-microvm/firecracker/blob/main/docs/jailer.md) e [instantáneas](https://github.com/firecracker-microvm/firecracker/blob/main/docs/snapshotting/snapshot-support.md) de Firecracker.
- [Novedades de la versión 1.18](https://github.com/firecracker-microvm/firecracker/releases/tag/v1.18.0).
- [Firecracker: Lightweight Virtualization for Serverless Applications](https://www.usenix.org/conference/nsdi20/presentation/agache), NSDI 2020.
- [Máquina microvm de QEMU](https://www.qemu.org/docs/master/system/i386/microvm.html).

## Práctica: arrancar, congelar y restaurar una microVM

**Objetivo:** manejar Firecracker por su API. Ejecutada el 2026-11-30 con Firecracker 1.18.0.

Necesitas `/dev/kvm`. Se omite el jailer por sencillez: **no lo hagas en producción**. La lección 8 es un manual más largo, con disco, red y jailer.

### 1. Descargar

```bash
mkdir lab-fc && cd lab-fc
V=v1.18.0; B=https://github.com/firecracker-microvm/firecracker/releases/download/$V
curl -fsSLO $B/firecracker-$V-x86_64.tgz
curl -fsSL $B/firecracker-$V-x86_64.tgz.sha256.txt | sha256sum -c
tar -xzf firecracker-$V-x86_64.tgz && cp release-$V-x86_64/firecracker-$V-x86_64 firecracker
# núcleo de la integración continua del proyecto
S3=https://s3.amazonaws.com/spec.ccfc.min
P=$(curl -fsSL "$S3?list-type=2&prefix=firecracker-ci/&delimiter=/" \
  | grep -oP '(?<=<Prefix>)firecracker-ci/[0-9]{8}-[^/]+/(?=</Prefix>)' | sort | tail -1)
K=$(curl -fsSL "$S3?list-type=2&prefix=${P}x86_64/vmlinux-" \
  | grep -oP "(?<=<Key>)${P}x86_64/vmlinux-[0-9.]+(?=</Key>)" | sort -V | tail -1)
curl -fsSLo vmlinux "$S3/$K"
docker run --rm -it --device /dev/kvm -v "$PWD":/dl:ro debian:13-slim bash
```

### 2. Un initrd con latidos

```bash
apt-get update && apt-get install -y --no-install-recommends busybox-static cpio curl procps
cd /tmp && mkdir -p r/bin r/proc r/dev && cp /bin/busybox r/bin/ && ln -s busybox r/bin/sh
cat > r/init <<'I'
#!/bin/sh
/bin/busybox mount -t devtmpfs d /dev
echo "NUCLEO INVITADO: $(/bin/busybox uname -r)"
n=0; while :; do n=$((n+1)); echo "latido $n"; /bin/busybox sleep 1; done
I
chmod +x r/init && (cd r && find . | cpio -o -H newc > ../i.cpio)
```

### 3. Configurar y arrancar

```bash
A=/tmp/fc.sock
/dl/firecracker --api-sock $A </dev/null > uno.log 2>&1 &
sleep 1
put() { curl -s -w '%{http_code}\n' -X PUT --unix-socket $A -d "$2" http://localhost$1; }
put /boot-source '{"kernel_image_path":"/dl/vmlinux","initrd_path":"/tmp/i.cpio","boot_args":"console=ttyS0 quiet reboot=k panic=1"}'
put /machine-config '{"vcpu_count":1,"mem_size_mib":128}'
put /actions '{"action_type":"InstanceStart"}'
sleep 4; tail uno.log
```

Cada orden responde `204`.

### 4. Congelar y restaurar

```bash
curl -X PATCH --unix-socket $A -d '{"state":"Paused"}' http://localhost/vm
put /snapshot/create '{"snapshot_type":"Full","snapshot_path":"/tmp/s.state","mem_file_path":"/tmp/s.mem"}'
ls -la s.state s.mem; pkill -x firecracker; rm $A
/dl/firecracker --api-sock $A </dev/null > dos.log 2>&1 &
sleep 1
put /snapshot/load '{"snapshot_path":"/tmp/s.state","mem_backend":{"backend_path":"/tmp/s.mem","backend_type":"File"},"resume_vm":true}'
sleep 3; cat dos.log
```

### 5. Preguntas

- ¿Por qué el segundo proceso no empieza en «latido 1»?
- ¿Cuánto ocupa `s.mem` y por qué?
- Si restaurases la instantánea dos veces, ¿qué tendrían en común las copias?

**Solución orientativa:** continúa donde se quedó (en la prueba, «latido 5»), porque la memoria se restaura tal cual. `s.mem` ocupa 128 MiB, la memoria de la microVM. Las copias compartirían todo su estado, incluidos los secretos y las semillas aleatorias que hubiera en memoria.
