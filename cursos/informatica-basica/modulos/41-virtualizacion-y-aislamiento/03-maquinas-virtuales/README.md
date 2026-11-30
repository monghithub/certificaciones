# Máquinas virtuales

## Objetivos de aprendizaje

- **3.1** Explicar cómo el procesador ayuda a virtualizar.
- **3.2** Distinguir hipervisores de tipo 1 y de tipo 2, y los límites de esa clasificación.
- **3.3** Explicar el reparto de trabajo entre KVM y QEMU.
- **3.4** Distinguir emulación, virtualización asistida y paravirtualización (virtio).

## Qué es y por qué existe

Una **máquina virtual** (VM) es un ordenador completo simulado por software: CPU, memoria y dispositivos. Dentro arranca un sistema operativo **invitado** con su propio núcleo.

**Por qué existe.** Para compartir un servidor entre sistemas distintos con una frontera fuerte, ejecutar otro sistema operativo o conservar uno antiguo.

## La ayuda del procesador

Las extensiones **Intel VT-x** y **AMD-V** añaden un modo para el invitado. Su código se ejecuta **directamente** en la CPU hasta que hace algo que el anfitrión debe atender; entonces hay una **salida de la VM** (*VM exit*), el hipervisor la resuelve y el invitado continúa.

La memoria también tiene ayuda: con la traducción de direcciones de segundo nivel (SLAT), el procesador traduce de la memoria del invitado a la real. Hyper-V la exige desde Windows Server 2016.

## Tipo 1 y tipo 2

| | Tipo 1 (*bare metal*) | Tipo 2 (alojado) |
|---|---|---|
| Dónde se ejecuta | Directamente sobre el hardware | Sobre un sistema operativo |
| Ejemplos | Xen, Hyper-V | VirtualBox; QEMU con TCG |

La clasificación **no encaja bien con todos**. KVM convierte a Linux en hipervisor: el núcleo está sobre el hardware (parece tipo 1), pero es un sistema operativo general y cada VM es un proceso (parece tipo 2). La documentación de Kata clasifica QEMU y Firecracker sobre KVM como tipo 2; otros autores clasifican KVM como tipo 1. Lo importante es saber **qué código tiene privilegios**. Con Hyper-V ocurre algo parecido: el hipervisor está debajo, pero Windows, en la partición raíz, tiene acceso directo al hardware.

## KVM y QEMU

- **KVM** es parte del núcleo Linux. Expone `/dev/kvm`: un programa lo abre, crea una VM y sus CPU virtuales con `ioctl`, y las ejecuta con `KVM_RUN`.
- **QEMU** es un proceso de usuario. Reserva la memoria, emula los dispositivos y, en cada salida que le toca, hace de «placa base».

```mermaid
flowchart TB
    subgraph AN["<b>Anfitrión</b>"]
        subgraph Q["<b>Proceso QEMU</b><br/>el VMM"]
            subgraph VM["<b>Máquina virtual</b>"]
                APP["<b>Aplicación</b>"] --> NI["<b>Núcleo invitado</b>"]
            end
            D["<b>Dispositivos virtuales</b>"]
        end
        KVM["<b>KVM</b><br/>en el núcleo Linux"]
        CPU["<b>CPU</b><br/>VT-x o AMD-V"]
    end
    NI -->|"virtio"| D
    D -->|"KVM_RUN"| KVM
    KVM --> CPU
    class APP actor
    class NI capa
    class D componente
    class KVM capa
    class CPU dato
    class KVM foco
```

```nodos
AN:
  titulo: Anfitrión
  texto: La máquina física con su propio Linux.
Q:
  concepto: qemu
VM:
  concepto: maquina-virtual
APP:
  titulo: Aplicación
  texto: Hace llamadas al sistema a su núcleo, el invitado, no al del anfitrión.
NI:
  titulo: Núcleo invitado
  texto: Un núcleo completo e independiente del anfitrión.
D:
  concepto: virtio
KVM:
  concepto: kvm
CPU:
  titulo: CPU con extensiones de virtualización
  texto: Ejecuta directamente el código del invitado y devuelve el control cuando hace falta.
```

## Emular, virtualizar y paravirtualizar

| Técnica | Qué hace | Cuándo usarla |
|---|---|---|
| **Emulación** (QEMU con TCG) | Traduce las instrucciones del invitado | Probar otra arquitectura (ARM en x86) o no hay `/dev/kvm` |
| **Virtualización asistida** (KVM) | Ejecuta las instrucciones en la CPU real | Misma arquitectura: es la opción normal |
| **Paravirtualización** (virtio) | El invitado **sabe** que es una VM y usa dispositivos pensados para ello, con memoria compartida | Disco y red con buen rendimiento |

Se combinan: lo habitual es KVM para la CPU y virtio para los dispositivos.

### Medido

El mismo núcleo (Debian 6.12) y el mismo disco mínimo en memoria, en QEMU 10.0 con 256 MiB, sobre un AMD Ryzen AI MAX+ 395. Es una prueba orientativa en un equipo, no una cifra general:

| | KVM | TCG (emulación) |
|---|---|---|
| Uptime del invitado al llegar a `init` | 0,35 s | 1,50 s |
| Tiempo total, hasta apagarse | 0,50 s | 2,11 s |
| Memoria máxima del proceso | 168 MB | 228 MB |
| CPU que ve el invitado | La real | «QEMU Virtual CPU» |

Por eso «una VM tarda minutos» es una simplificación: lo que tarda es arrancar un **sistema operativo completo** con sus servicios, no la virtualización.

## Cuándo usarla y cuándo no

| Situación | Opción |
|---|---|
| Otro sistema operativo u otra versión de núcleo | Máquina virtual |
| Aislar clientes que no confían entre sí | Máquina virtual o microVM |
| Muchas copias pequeñas y efímeras | MicroVM; una VM completa gasta de más |
| Empaquetar y desplegar una aplicación propia | Contenedor |

## Puntos clave

- Una VM tiene su propio núcleo; la separa el procesador, con el hipervisor y el VMM.
- KVM ejecuta la CPU virtual; QEMU monta la máquina y emula los dispositivos.
- Tipo 1 y tipo 2 orientan, pero KVM no encaja del todo en ninguno.
- Emular traduce; virtualizar ejecuta directamente; virtio hace rápidos los dispositivos.
- Lo lento de una VM suele ser el sistema operativo que arranca dentro.

## Referencias

- [API de KVM](https://docs.kernel.org/virt/kvm/api.html) y [virtio en Linux](https://docs.kernel.org/driver-api/virtio/virtio.html).
- [Introducción a QEMU](https://www.qemu.org/docs/master/system/introduction.html).
- [Arquitectura de Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/architecture).
- [Virtualización en Kata Containers](https://github.com/kata-containers/kata-containers/blob/main/docs/design/virtualization.md).

## Práctica: la misma VM con KVM y sin él

**Objetivo:** arrancar un Linux mínimo en QEMU dentro de un contenedor y comparar virtualización con emulación. Ejecutada el 2026-11-30.

Necesitas `/dev/kvm` en el anfitrión. El contenedor recibe solo ese dispositivo, sin `--privileged`.

### 1. La imagen

```dockerfile
FROM debian:13-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
      qemu-system-x86 linux-image-amd64 busybox-static cpio time
```

```bash
docker build -t lab-virt .
docker run --rm -it --device /dev/kvm lab-virt bash
```

### 2. Un disco mínimo en memoria

Dentro del contenedor:

```bash
cd /tmp && mkdir -p r/bin r/proc && cp /bin/busybox r/bin/ && ln -s busybox r/bin/sh
cat > r/init <<'I'
#!/bin/sh
/bin/busybox mount -t proc p /proc
echo "NUCLEO INVITADO: $(/bin/busybox uname -r)"
/bin/busybox grep -m1 'model name' /proc/cpuinfo
/bin/busybox cat /proc/uptime
/bin/busybox poweroff -f
I
chmod +x r/init && (cd r && find . | cpio -o -H newc | gzip > ../i.gz)
```

### 3. Arrancar

```bash
K=$(ls /boot/vmlinuz-*)
OPC="-M q35 -m 256 -smp 1 -nodefaults -no-reboot -display none -serial stdio"
/usr/bin/time -f "%e s" qemu-system-x86_64 -accel kvm -cpu host $OPC \
  -kernel $K -initrd i.gz -append "console=ttyS0 quiet panic=-1"
/usr/bin/time -f "%e s" qemu-system-x86_64 -accel tcg $OPC \
  -kernel $K -initrd i.gz -append "console=ttyS0 quiet panic=-1"
uname -r   # el del anfitrión: compáralo con el del invitado
```

### 4. Preguntas

- ¿Por qué cambia la CPU que ve el invitado?
- ¿Qué núcleo muestra el contenedor y cuál la VM?

**Solución orientativa:** con `-cpu host` y KVM el invitado ve la CPU real; con TCG ve una CPU inventada, porque sus instrucciones se traducen. El contenedor muestra el núcleo del anfitrión; la VM, el de Debian que le has dado.

### 5. Limpieza

```bash
docker image rm lab-virt
```
