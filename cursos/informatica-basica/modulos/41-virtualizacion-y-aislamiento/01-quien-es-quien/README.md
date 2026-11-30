# Quién es quién

## Objetivos de aprendizaje

- **1.1** Identificar la frontera de aislamiento de cada tecnología.
- **1.2** Distinguir núcleo, hipervisor, monitor de máquina virtual (VMM) y *runtime* de contenedores.
- **1.3** Evitar las confusiones de nombre más frecuentes.
- **1.4** Situar cada tecnología según el núcleo que usa el programa.

> **La pregunta que ordena el tema: ¿qué núcleo atiende a mi programa y quién lo vigila?**
>
> | Tecnología | Qué núcleo usa el programa | Qué lo separa de los demás | Lección |
> |---|---|---|---|
> | Proceso | El del anfitrión | Memoria virtual y permisos | 2 |
> | Contenedor | El del anfitrión, **compartido** | Namespaces, cgroups, capacidades y seccomp | 4 |
> | gVisor | Uno propio **en espacio de usuario**, escrito en Go | Intercepta las llamadas al sistema | 6 |
> | Kata Containers | Un Linux propio dentro de una VM | Hardware, más los namespaces dentro | 6 |
> | MicroVM (Firecracker) | Un Linux propio | Hardware y un VMM mínimo | 5 |
> | Máquina virtual | El sistema operativo invitado que elijas | Hardware y un hipervisor | 3 |
> | Unikernel | Uno fundido con la aplicación | El hipervisor que lo ejecuta | 2 |
> | WebAssembly | Ninguno directamente | El *runtime* que ejecuta el módulo | 7 |

## La frontera de aislamiento

**Definición.** Aislar es poner una **frontera** entre un programa y el resto, de modo que un fallo o un ataque dentro no salga. **Por qué existe:** en una misma máquina conviven programas de equipos, clientes o autores distintos.

Toda frontera tiene un **guardián**, y la seguridad depende de lo que el programa puede pedirle (su **superficie de ataque**):

- En un contenedor, el guardián es el **núcleo Linux**, y el programa le pide cosas con llamadas al sistema.
- En una máquina virtual, el guardián es la **virtualización del procesador** junto con el hipervisor y el VMM. El programa habla con su propio núcleo, y este, con hardware virtual.
- En WebAssembly, el guardián es el ***runtime***, y el módulo solo puede llamar a las funciones que le han dado.

## Del menos al más separado

```mermaid
flowchart LR
    subgraph S1["<b>Comparten el núcleo del anfitrión</b>"]
        P["<b>Proceso</b>"]
        C["<b>Contenedor</b>"]
    end
    subgraph S2["<b>Núcleo intermedio</b>"]
        G["<b>gVisor</b><br/>en espacio de usuario"]
    end
    subgraph S3["<b>Núcleo propio sobre hardware virtual</b>"]
        M["<b>MicroVM</b><br/>Firecracker"]
        K["<b>Kata</b><br/>contenedor en VM"]
        V["<b>Máquina virtual</b><br/>completa"]
    end
    S1 -->|"menos superficie"| S2
    S2 -->|"frontera de hardware"| S3
    class P,C proceso
    class G componente
    class M,K,V servicio
    class C,M foco
```

```nodos
S1:
  titulo: Comparten el núcleo
  texto: Un fallo del núcleo del anfitrión afecta a todos. A cambio, arrancan y se ejecutan casi sin coste añadido.
P:
  titulo: Proceso
  texto: Tiene su memoria virtual y los permisos de su usuario, pero ve el mismo sistema que los demás.
C:
  concepto: contenedor
S2:
  titulo: Núcleo intermedio
  texto: El programa no llama directamente al núcleo del anfitrión, sino a otro que implementa su interfaz.
G:
  concepto: gvisor
S3:
  titulo: Núcleo propio
  texto: Cada carga arranca su propio núcleo; el procesador separa al invitado del anfitrión.
M:
  concepto: microvm
K:
  concepto: kata-containers
V:
  concepto: maquina-virtual
```

El dibujo **no es una clasificación de calidad**. Más separación suele traer más coste o menos compatibilidad, y una VM mal configurada puede ser peor que un contenedor bien configurado.

## Las cuatro piezas que se confunden

| Pieza | Qué es | Ejemplos |
|---|---|---|
| **Núcleo** | El programa con todos los privilegios que reparte CPU, memoria y dispositivos | Linux, seL4, Windows NT |
| **Hipervisor** | La capa que reparte el hardware entre varios sistemas operativos | Xen, Hyper-V, KVM dentro de Linux |
| **VMM** | El programa que monta una máquina concreta: memoria, dispositivos virtuales, arranque | QEMU, Firecracker, Cloud Hypervisor |
| ***Runtime* de contenedores** | El programa que crea el entorno de un contenedor según OCI | runc, runsc (gVisor), el *runtime* de Kata |

**KVM y QEMU no compiten: se complementan.** KVM es la parte del núcleo que usa las extensiones del procesador; QEMU es el proceso normal que monta la máquina y pide a KVM que ejecute sus CPU. Firecracker ocupa el sitio de QEMU, no el de KVM.

En el uso corriente, «hipervisor» nombra a menudo el conjunto. La documentación de Kata, por ejemplo, llama hipervisores a QEMU y a Firecracker.

## Nombres que engañan

| Se confunde | Con | La diferencia |
|---|---|---|
| **Microkernel** | **MicroVM** | El primero es una forma de **diseñar un núcleo**; la segunda, una **máquina virtual** con pocos dispositivos. Una microVM suele arrancar Linux, que es monolítico |
| **Microkernel** | **Unikernel** | El microkernel deja **casi todo fuera** del modo núcleo; el unikernel mete la aplicación y el sistema **en el mismo espacio de direcciones** |
| **MicroVM** | **Contenedor** | La microVM tiene su propio núcleo; el contenedor, no |
| **Firecracker** | **Docker** | Firecracker arranca máquinas a partir de un núcleo y un disco. No construye ni entiende imágenes OCI |
| **gVisor** | **seccomp** | seccomp **filtra** llamadas; gVisor las **atiende él** |
| **gVisor** | **Máquina virtual** | gVisor no emula hardware ni arranca un Linux invitado |
| **Kata Containers** | **Firecracker** | Kata es el *runtime* que integra VM con Kubernetes; Firecracker es uno de los VMM que puede usar |
| **Emulación** | **Virtualización** | Emular es **traducir** instrucciones (QEMU con TCG); virtualizar es **ejecutarlas** en la CPU real (QEMU con KVM) |
| **WSL 2** | **Un contenedor** | Es un Linux dentro de una VM ligera gestionada por Windows; las distribuciones son contenedores dentro de ella |

## Puntos clave

- Pregunta siempre qué núcleo atiende al programa: compartido, intermedio o propio.
- El hipervisor reparte el hardware; el VMM monta una máquina concreta; el *runtime* crea contenedores.
- KVM y QEMU se complementan; Firecracker sustituye a QEMU.
- Microkernel, microVM y unikernel son tres ideas distintas.
- Más separación no es gratis: se paga en recursos, rendimiento o compatibilidad.

## Referencias

- [Qué es gVisor y en qué se diferencia](https://gvisor.dev/docs/).
- [Diseño de Firecracker](https://github.com/firecracker-microvm/firecracker/blob/main/docs/design.md).
- [Virtualización en Kata Containers](https://github.com/kata-containers/kata-containers/blob/main/docs/design/virtualization.md).
- [Introducción a QEMU](https://www.qemu.org/docs/master/system/introduction.html).
- [Comparar WSL 1 y WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions).
