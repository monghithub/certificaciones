# Tipos de núcleo

## Objetivos de aprendizaje

- **2.1** Explicar qué separa el modo usuario del modo núcleo y qué es una llamada al sistema.
- **2.2** Comparar núcleos monolíticos, microkernels, híbridos y unikernels.
- **2.3** Explicar qué gana y qué pierde un microkernel.
- **2.4** Reconocer que un núcleo modular sigue siendo monolítico.

> | Diseño | Problema que resuelve | Idea en una línea |
> |---|---|---|
> | [Monolítico](#monolítico) | Rendimiento y sencillez de comunicación interna | Todo el sistema operativo en modo núcleo |
> | [Microkernel](#microkernel) | Que un fallo de un controlador no hunda el sistema | Solo lo imprescindible en modo núcleo |
> | [Híbrido](#híbrido) | Un equilibrio práctico entre los dos | Estructura por servicios, pero casi todo en modo núcleo |
> | [Unikernel](#unikernel) | Una imagen mínima para una sola aplicación | Aplicación y sistema en un solo espacio de direcciones |

## Modo usuario y modo núcleo

El procesador distingue al menos dos modos. En **modo núcleo**, el código puede tocar todo: memoria, dispositivos, interrupciones. En **modo usuario**, cada proceso ve solo su memoria. Microsoft lo resume así para Windows: si falla una aplicación, falla solo ella; si falla un controlador en modo núcleo, cae el sistema entero, porque todo el código en ese modo comparte un mismo espacio de direcciones.

Para pedir algo al núcleo, el programa hace una **llamada al sistema** (*syscall*). Es la frontera que vigilan los contenedores, seccomp y gVisor, así que conviene verla. Un simple `echo hola` hace 36 (Debian 13, strace 6.13):

```text
$ strace -c echo hola
…
  0.00    0.000000           0         8           mmap
  0.00    0.000000           0         2           openat
  0.00    0.000000           0         1           write
------ ----------- ----------- --------- --------- ----------------
100.00    0.000000           0        36         1 total
```

## Monolítico

**Definición.** Todo el sistema operativo (planificador, memoria, sistemas de ficheros, red, controladores) se ejecuta en modo núcleo. **Ejemplo:** Linux.

**Por qué existe.** Dentro del núcleo, pedir algo a otra parte es una llamada a función: rápida y directa.

**El coste.** Todo ese código tiene todos los privilegios, incluido el último controlador instalado.

Linux carga **módulos** sin reiniciar (`lsmod` los lista), pero eso **no lo convierte en microkernel**: el módulo cargado se ejecuta en modo núcleo, con los mismos privilegios que el resto.

## Microkernel

**Definición.** Un núcleo con lo mínimo. El criterio clásico es el de Jochen Liedtke, que recoge la documentación de seL4: algo se admite dentro del microkernel solo si sacarlo impediría implementar la funcionalidad que el sistema necesita. Los controladores, el sistema de ficheros y la red son **procesos de usuario** que se comunican con mensajes.

**Por qué existe.** Para reducir el código en el que hay que confiar. Si se cae un controlador, es un proceso más.

| Ejemplo | Qué es |
|---|---|
| **seL4** | Microkernel de la familia L4 con verificación formal. La configuración verificada de x64 tiene unas 16 000 líneas de código, según su documentación (noviembre de 2026) |
| **QNX** | Sistema de tiempo real. Los ficheros y los dispositivos los atienden procesos y bibliotecas fuera del microkernel |
| **MINIX 3** | Un microkernel pequeño en modo núcleo y el resto del sistema como procesos aislados en modo usuario |

**Qué gana y qué pierde.** Gana aislamiento de fallos y poco código privilegiado. Pierde comodidad: los servicios se llaman por mensajes, y construir un sistema completo exige montar o escribir los controladores, los ficheros y la red. La documentación de seL4 lo advierte expresamente.

> **Verificado no significa invulnerable.** La prueba de seL4 tiene supuestos: por ejemplo, da por hecho que no hay acceso directo a memoria (DMA) sin controlar, y cubre configuraciones concretas.

## Híbrido

**Definición.** Término descriptivo, sin una definición formal, para núcleos organizados por servicios como un microkernel, pero que mantienen casi todo en modo núcleo por rendimiento. Suele aplicarse a Windows NT y a XNU, el núcleo de macOS.

Para decidir si algo **aísla**, la etiqueta no basta: mira qué se ejecuta en modo núcleo. En Windows, muchos controladores van en modo núcleo y algunos pueden ir en modo usuario.

## Unikernel

**Definición.** Una imagen que une **una aplicación** con solo las partes del sistema operativo que necesita. Es un único binario con un único espacio de direcciones: **no hay separación entre usuario y núcleo**. **Ejemplo:** Unikraft.

**Por qué existe.** Para ejecutar un solo servicio en una VM con una imagen muy pequeña y arranque rápido. El aislamiento no lo pone el unikernel, sino **el hipervisor** que lo ejecuta.

**El coste.** Hay que construir la aplicación para él, y no hay otros procesos, ni *shell*, ni las herramientas habituales.

```mermaid
flowchart LR
    subgraph MONO["<b>Monolítico</b>"]
        A1["<b>Aplicación</b><br/>modo usuario"] --> N1["<b>Núcleo completo</b><br/>ficheros, red, controladores"]
    end
    subgraph MICRO["<b>Microkernel</b>"]
        A2["<b>Aplicación</b><br/>modo usuario"] --> N2["<b>Microkernel</b><br/>mensajes, memoria, CPU"]
        S2["<b>Servidores</b><br/>modo usuario"] <--> N2
    end
    subgraph UNI["<b>Unikernel</b>"]
        U["<b>Aplicación y sistema</b><br/>un solo espacio"] --> H["<b>Hipervisor</b>"]
    end
    class A1,A2 actor
    class N1,N2 capa
    class S2 proceso
    class U componente
    class H servicio
    class N2 foco
```

```nodos
MONO:
  concepto: nucleo-monolitico
A1:
  titulo: Aplicación
  texto: Pide servicios al núcleo con llamadas al sistema.
N1:
  titulo: Núcleo completo
  texto: Todo el sistema operativo comparte privilegios y espacio de direcciones.
MICRO:
  concepto: microkernel
A2:
  titulo: Aplicación
  texto: Pide servicios enviando mensajes a los servidores a través del microkernel.
N2:
  titulo: Microkernel
  texto: Solo lo imprescindible en modo núcleo.
S2:
  titulo: Servidores
  texto: Controladores, ficheros y red como procesos de usuario aislados entre sí.
UNI:
  concepto: unikernel
U:
  titulo: Aplicación y sistema
  texto: Un único binario, sin frontera entre usuario y núcleo.
H:
  concepto: hipervisor
```

## Comparativa

| | Monolítico | Microkernel | Híbrido | Unikernel |
|---|---|---|---|---|
| En modo núcleo | Todo el sistema | Lo mínimo | Casi todo | Todo, aplicación incluida |
| Si falla un controlador | Puede caer todo | Cae un proceso | Depende de su modo | Cae esa instancia |
| Comunicación interna | Llamadas a función | Mensajes | Mezcla | Llamadas a función |
| Quién aísla a las aplicaciones | El núcleo | El microkernel | El núcleo | El hipervisor |
| Ejemplos | Linux | seL4, QNX, MINIX 3 | Windows NT, XNU | Unikraft |

| Situación | Opción |
|---|---|
| Servidor o portátil de uso general | Linux u otro sistema general; un microkernel obligaría a montar muchas piezas |
| Equipo crítico (aviónica, automoción) con requisitos de seguridad o tiempo real | Microkernel (QNX, seL4) |
| Un único servicio de red en una VM, con imagen mínima | Unikernel; si necesitas depurar con herramientas normales, una microVM con Linux |

## Puntos clave

- La llamada al sistema es la puerta entre el programa y el núcleo.
- Monolítico: todo en modo núcleo. Microkernel: lo mínimo. Unikernel: todo junto, incluida la aplicación.
- Los módulos de Linux no lo convierten en microkernel.
- «Híbrido» es una etiqueta descriptiva, no una garantía de aislamiento.
- Un unikernel depende del hipervisor para aislarse.

## Referencias

- [Preguntas frecuentes de seL4](https://sel4.systems/About/FAQ.html) y [verificación](https://sel4.systems/Verification/).
- [El microkernel de QNX](https://www.qnx.com/developers/docs/8.0/com.qnx.doc.neutrino.sys_arch/topic/kernel.html).
- [MINIX 3](https://www.minix3.org/).
- [Conceptos de Unikraft](https://unikraft.org/docs/concepts).
- [Modo usuario y modo núcleo en Windows](https://learn.microsoft.com/en-us/windows-hardware/drivers/gettingstarted/user-mode-and-kernel-mode).
- [syscalls(2)](https://man7.org/linux/man-pages/man2/syscalls.2.html) y [lsmod(8)](https://man7.org/linux/man-pages/man8/lsmod.8.html).

## Práctica: ver la frontera con strace

**Objetivo:** contar las llamadas al sistema de un programa y comprobar qué núcleo usa un contenedor. Ejecutada el 2026-11-30 con Docker 29.10.

```bash
docker run --rm -it --cap-add SYS_PTRACE debian:13-slim bash
apt-get update && apt-get install -y --no-install-recommends strace kmod
strace -c echo hola
strace -e trace=openat,write echo hola
uname -r
lsmod | head
```

### Qué observar

1. ¿Cuántas llamadas hace `echo hola`? ¿Cuál escribe el texto?
2. ¿Coincide `uname -r` con el del anfitrión?
3. ¿De quién son los módulos que lista `lsmod`?

**Solución orientativa:** en la prueba fueron 36 llamadas; el texto lo escribe `write(1, "hola\n", 5)`. El núcleo y los módulos son los del anfitrión: el contenedor no tiene núcleo propio.
