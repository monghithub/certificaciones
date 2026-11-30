# Contenedores reforzados: gVisor y Kata

## Objetivos de aprendizaje

- **6.1** Explicar cómo gVisor interpone un núcleo en espacio de usuario.
- **6.2** Explicar cómo Kata Containers mete un pod en una máquina virtual.
- **6.3** Comparar runc, gVisor, Kata y seccomp.
- **6.4** Elegir el *runtime* de un pod con `RuntimeClass`.

> | Opción | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [gVisor](#gvisor) | Reducir lo que el programa pide al núcleo del anfitrión | Un núcleo escrito en Go que atiende las llamadas |
> | [Kata Containers](#kata-containers) | Dar núcleo propio a cada pod sin cambiar de herramientas | Una VM ligera por pod |

Las dos se usan **como un contenedor**: la misma imagen OCI y la misma orden, pero con otro *runtime* en el lugar de runc.

## gVisor

**Definición.** Un **núcleo de aplicación**: implementa una interfaz como la de Linux, está escrito en Go y se ejecuta en espacio de usuario. Su *runtime* OCI se llama **runsc**.

**Cómo funciona.** El programa hace una llamada al sistema; gVisor la **intercepta** y la atiende su componente **Sentry**. Este, a su vez, hace al anfitrión un conjunto reducido de llamadas, limitado con seccomp.

**Ejemplo.** El mismo contenedor, con otro núcleo a la vista:

```text
$ uname -r                                # contenedor normal
7.0.0-44-generic
$ runsc --network=none do uname -r        # con gVisor
4.19.0-gvisor
```

Para interceptar usa una **plataforma**: **systrap** (la predeterminada desde mediados de 2023, basada en seccomp, no necesita virtualización) o **KVM** (mejor rendimiento en máquina física). Usar KVM no lo convierte en una VM: no hay hardware virtual ni Linux invitado. La plataforma *ptrace* ya no tiene soporte.

**El coste.** Menos compatibilidad y más trabajo por llamada. En la prueba, `os.stat` en Python pasó de unos 0,8 µs a unos 3,4 µs, mientras que un bucle de cálculo puro tardó lo mismo. Es decir, **penaliza lo que llama mucho al sistema, no lo que calcula**.

## Kata Containers

**Definición.** Un *runtime* compatible con OCI que crea **una VM ligera por pod** y ejecuta los contenedores dentro, con un núcleo Linux propio.

**Cómo funciona.** En Kubernetes, el kubelet habla con containerd o CRI-O, estos con el *runtime* de Kata, y este arranca la VM. Dentro, un pod de varios contenedores comparte la VM, y los contenedores se separan entre sí con *namespaces* y cgroups.

Kata **no es un hipervisor**: usa el que configures.

| VMM | Detalle, según la documentación de Kata |
|---|---|
| QEMU | El más completo: GPU y computación confidencial |
| Cloud Hypervisor | VMM moderno en Rust |
| Firecracker | El mínimo |
| Dragonball | Integrado en el proceso del *shim* de Rust |

**El coste.** Memoria y arranque de una VM por pod, y necesita virtualización en el nodo. Si el nodo ya es una VM en la nube, hace falta **virtualización anidada** o una instancia física.

```mermaid
flowchart TB
    subgraph A["<b>runc</b>"]
        A1["<b>Aplicación</b>"] --> A2["<b>Núcleo del anfitrión</b>"]
    end
    subgraph B["<b>gVisor</b>"]
        B1["<b>Aplicación</b>"] --> B2["<b>Sentry</b><br/>núcleo en Go"]
        B2 -->|"pocas llamadas"| B3["<b>Núcleo del anfitrión</b>"]
    end
    subgraph C["<b>Kata</b>"]
        C1["<b>Aplicación</b>"] --> C2["<b>Linux invitado</b>"]
        C2 -->|"virtio"| C3["<b>VMM y KVM</b>"]
    end
    class A1,B1,C1 actor
    class A2,B3 capa
    class B2 componente
    class C2 capa
    class C3 servicio
    class B2,C2 foco
```

```nodos
A:
  concepto: runc
A1:
  titulo: Aplicación
  texto: Llama directamente al núcleo del anfitrión, con los filtros de seccomp.
A2:
  titulo: Núcleo del anfitrión
  texto: Compartido con los demás contenedores.
B:
  concepto: gvisor
B1:
  titulo: Aplicación
  texto: Cree hablar con Linux, pero le responde gVisor.
B2:
  titulo: Sentry
  texto: Implementa la interfaz del sistema. Si tuviera un fallo, el atacante seguiría encerrado en un proceso con pocas llamadas permitidas.
B3:
  titulo: Núcleo del anfitrión
  texto: Solo recibe las llamadas del Sentry, no las de la aplicación.
C:
  concepto: kata-containers
C1:
  titulo: Aplicación
  texto: Llama a un Linux real, pero el de su VM.
C2:
  titulo: Linux invitado
  texto: Compartido solo por los contenedores del mismo pod.
C3:
  titulo: VMM y KVM
  texto: La frontera de hardware con el anfitrión.
```

## Comparativa

| | runc | runc con seccomp estricto | gVisor | Kata |
|---|---|---|---|---|
| Núcleo que atiende | El del anfitrión | El del anfitrión, con menos llamadas | El Sentry | Linux invitado |
| Frontera | Núcleo | Núcleo filtrado | Núcleo de usuario y seccomp | Hardware y VMM |
| Compatibilidad | Total | Según el filtro | Alta, con huecos | Muy alta: es Linux |
| Necesita virtualización | No | No | No (opcional) | Sí |
| Coste principal | Ninguno | Mantener el perfil | Llamadas al sistema | Memoria y arranque de la VM |
| Imágenes OCI | Sí | Sí | Sí | Sí |

## RuntimeClass en Kubernetes

Una vez instalado y configurado el *runtime* en los nodos, se declara con un `RuntimeClass` y el pod lo elige:

```yaml
apiVersion: node.k8s.io/v1
kind: RuntimeClass
metadata:
  name: gvisor
handler: runsc        # nombre configurado en containerd o CRI-O
---
apiVersion: v1
kind: Pod
metadata:
  name: no-fiable
spec:
  runtimeClassName: gvisor
  containers:
    - name: web
      image: nginx
```

- `handler` es el nombre de la **configuración en el nodo**; `runtimeClassName`, el del **objeto**.
- Si la clase no existe o el nodo no puede ejecutarla, el pod pasa a **Failed**: no se degrada a runc en silencio.
- Con `scheduling.nodeSelector` se dirige a los nodos que lo tienen instalado.

## Cuándo usar cada uno

| Situación | Opción |
|---|---|
| Código propio y de confianza | runc, bien configurado |
| Código de terceros sin virtualización disponible | gVisor |
| Código de terceros que usa mucho el sistema o funciones raras del núcleo | Kata |
| Cargas con GPU y núcleo propio | Kata con QEMU |
| Base de datos con mucha E/S | runc o Kata; mide antes de usar gVisor |

## Puntos clave

- gVisor atiende las llamadas con un núcleo en espacio de usuario; no es una VM ni un filtro.
- Kata pone una VM por pod y deja elegir el VMM.
- Ambos sustituyen a runc sin cambiar la imagen.
- gVisor penaliza las llamadas al sistema; Kata, la memoria y el arranque.
- `RuntimeClass` elige por pod; si falta, el pod falla.

## Referencias

- gVisor: [introducción](https://gvisor.dev/docs/), [seguridad](https://gvisor.dev/docs/architecture_guide/security/), [plataformas](https://gvisor.dev/docs/architecture_guide/platforms/) y [rendimiento](https://gvisor.dev/docs/architecture_guide/performance/).
- Kata: [arquitectura](https://github.com/kata-containers/kata-containers/blob/main/docs/design/architecture/README.md), [virtualización](https://github.com/kata-containers/kata-containers/blob/main/docs/design/virtualization.md) e [hipervisores](https://github.com/kata-containers/kata-containers/blob/main/docs/hypervisors.md).
- [RuntimeClass](https://kubernetes.io/docs/concepts/containers/runtime-class/).

## Práctica: el mismo programa con otro núcleo

**Objetivo:** ejecutar un programa con gVisor y medir su coste, sin instalarlo en el anfitrión. Ejecutada el 2026-11-30 con runsc `release-20261123.2`. La parte de Kubernetes y de Kata **no se ha ejecutado**.

> El contenedor del laboratorio usa `--privileged` porque runsc crea dentro sus propios *namespaces*. Es solo para probar: en un servidor se instala como *runtime* de Docker o de containerd.

```bash
mkdir lab-gvisor && cd lab-gvisor
U=https://storage.googleapis.com/gvisor/releases/release/latest/x86_64
curl -fsSLO $U/gvisor.tar.zstd && curl -fsSL $U/gvisor.tar.zstd.sha512 | sha512sum -c
mkdir gv && tar --zstd -xf gvisor.tar.zstd -C gv
cat > s.py <<'P'
import os, time
t = time.perf_counter()
for _ in range(20000): os.stat("/etc/hostname")
print(f"stat {(time.perf_counter() - t) * 1e6 / 20000:.2f} us")
t = time.perf_counter(); s = 0
for i in range(3_000_000): s += i
print(f"cálculo {time.perf_counter() - t:.3f} s")
P
docker run --rm -it --privileged -v "$PWD":/lab:ro python:3.13-slim bash
```

Dentro:

```bash
export PATH=$PATH:/lab/gv
cp /lab/s.py /tmp/
uname -r;  runsc --network=none --ignore-cgroups do uname -r
runsc --network=none --ignore-cgroups do dmesg | head
python /tmp/s.py
runsc --network=none --ignore-cgroups do python /tmp/s.py
```

### Preguntas

- ¿Qué núcleo ve el programa en cada caso?
- ¿Qué medida empeora y cuál no?

**Solución orientativa:** con gVisor ve `4.19.0-gvisor`, la versión que imita (los mensajes de `dmesg` son una broma de gVisor). Empeora `stat`, porque cada llamada pasa por el Sentry; el cálculo no, porque se ejecuta directamente en la CPU.
