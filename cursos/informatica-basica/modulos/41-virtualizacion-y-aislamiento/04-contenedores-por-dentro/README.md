# Contenedores por dentro

## Objetivos de aprendizaje

- **4.1** Identificar las piezas de Linux que forman un contenedor.
- **4.2** Asociar cada pieza con lo que limita: lo que se ve, lo que se gasta y lo que se puede hacer.
- **4.3** Explicar qué papel tienen runc, containerd y Docker.
- **4.4** Reconocer qué configuraciones rompen el aislamiento.

> | Pieza | Pregunta que responde | Ejemplo |
> |---|---|---|
> | [Namespaces](#namespaces-qué-ve) | ¿Qué **ve** el proceso? | Solo sus procesos y su red |
> | [cgroups](#cgroups-cuánto-gasta) | ¿Cuánto **gasta**? | 64 MiB de memoria |
> | [Capacidades](#capacidades-qué-parte-de-root-tiene) | ¿Qué **parte de root** tiene? | Cambiar dueños, pero no la hora |
> | [seccomp](#seccomp-qué-puede-pedir) | ¿Qué **llamadas** puede hacer? | Denegar `unshare` |
> | [OverlayFS](#overlayfs-qué-ficheros-tiene) | ¿Qué **ficheros** tiene? | Capas de solo lectura más una escribible |

**No existe un objeto «contenedor» en el núcleo.** Es un proceso con estas piezas puestas a la vez.

## Namespaces: qué ve

**Definición.** Un *namespace* da al proceso su propia vista de un recurso global. Hay ocho tipos: *mount*, *PID*, *network*, *UTS* (nombre de máquina), *IPC*, *user*, *cgroup* y *time*.

**Ejemplo.** `unshare` los crea sin Docker:

```text
$ unshare --pid --fork --mount --uts --net --ipc --mount-proc bash
# hostname caja; ps ax
    PID TTY      STAT   TIME COMMAND
      1 ?        S      0:00 bash
      5 ?        R      0:00 ps ax
# ip -br link
lo               DOWN           00:00:00:00:00:00 <LOOPBACK>
# uname -r
7.0.0-44-generic
```

Es PID 1, tiene otro nombre y una red vacía. Pero `uname -r` es **el del anfitrión**: no hay *namespace* de núcleo.

El ***user namespace*** merece mención aparte: permite ser `root` dentro y un usuario sin privilegios fuera. Docker no lo activa por defecto; se configura con `userns-remap` o con el modo *rootless*.

## cgroups: cuánto gasta

**Definición.** Los grupos de control limitan y miden CPU, memoria, E/S y número de procesos. **Por qué existen:** los *namespaces* ocultan, pero no impiden que un proceso agote la máquina.

```text
$ docker run --rm --memory 64m debian:13-slim cat /sys/fs/cgroup/memory.max
67108864
```

Al pasarse del límite, si el núcleo no puede recuperar memoria, actúa el *OOM killer*: en la prueba, un programa que pedía 200 MiB terminó con el código **137** (128 + 9, señal `SIGKILL`).

## Capacidades: qué parte de root tiene

**Definición.** Linux divide el poder de `root` en **capacidades**. Docker deja por defecto 14, entre ellas `cap_chown`, `cap_net_bind_service` y `cap_setuid`, y quita el resto, como `cap_sys_admin` y `cap_sys_time`:

```text
$ date -s 2020-01-01
date: cannot set date: Operation not permitted
```

Con `--cap-drop ALL` no queda ninguna, y ni siquiera un `root` del contenedor puede cambiar el dueño de un fichero.

## seccomp: qué puede pedir

**Definición.** Un filtro de **llamadas al sistema**, con reglas sobre el número de llamada y sus argumentos. El perfil por defecto de Docker es una lista de permitidas que bloquea unas 44 de más de 300. En la prueba, `unshare` dentro de un contenedor normal falla con `Operation not permitted`: intervienen el filtro y la falta de capacidades.

seccomp **reduce** lo que se puede pedir al núcleo. Lo permitido lo sigue atendiendo **el mismo núcleo compartido**.

## OverlayFS: qué ficheros tiene

**Definición.** Un sistema de ficheros que **superpone** capas: una o varias inferiores, de solo lectura, y una superior escribible. Al modificar un fichero se **copia hacia arriba**; al borrarlo se crea una marca (*whiteout*) que lo oculta.

```text
baja: original   vista: cambiado       ← la capa inferior no cambia
c--------- 2 root root 0, 0  alta/g    ← marca de borrado
```

Así, cien contenedores de una misma imagen comparten sus capas.

## Quién monta todo esto

```mermaid
flowchart LR
    D["<b>Docker</b><br/>órdenes e imágenes"] --> CD["<b>containerd</b><br/>ciclo de vida"]
    K["<b>Kubernetes</b><br/>kubelet"] -->|"CRI"| CD
    CD -->|"OCI"| R["<b>runc</b><br/>crea el contenedor"]
    R --> P["<b>Proceso aislado</b>"]
    P -->|"llamadas al sistema"| N["<b>Núcleo compartido</b>"]
    class D,K actor
    class CD servicio
    class R componente
    class P proceso
    class N capa
    class R,N foco
```

```nodos
D:
  titulo: Docker
  texto: Construye imágenes, gestiona redes y volúmenes, y delega la ejecución.
K:
  titulo: Kubernetes
  texto: El kubelet pide contenedores por la interfaz CRI.
CD:
  concepto: containerd
R:
  concepto: runc
P:
  concepto: contenedor
N:
  titulo: Núcleo compartido
  texto: El mismo para todos los contenedores y el anfitrión. Es la frontera que refuerzan gVisor y Kata.
```

**runc** crea el proceso con sus piezas, según la especificación OCI, y se retira. Como la interfaz es estándar, se puede **cambiar runc por otro *runtime***: es lo que hacen gVisor y Kata (lección 6).

## Lo que rompe el aislamiento

| Configuración | Qué ocurre | Alternativa |
|---|---|---|
| `--privileged` | Da todas las capacidades, desactiva seccomp y AppArmor y abre los dispositivos | `--cap-add` con la capacidad concreta o `--device` con el dispositivo |
| Montar `/var/run/docker.sock` | Quien lo usa controla el demonio y puede montar el disco del anfitrión | Una API intermedia que limite las operaciones, o Docker *rootless* |
| `--pid=host`, `--network=host` | Quita ese *namespace* | Publicar puertos; depurar con una herramienta puntual |
| Ejecutar como `root` sin *user namespace* | Un escape sale con uid 0 | `USER` en la imagen, *rootless* o `userns-remap` |
| Sin límites de cgroups | Un contenedor agota la máquina | `--memory`, `--cpus` y `--pids-limit` |

## Puntos clave

- Un contenedor es un proceso con namespaces, cgroups, capacidades, seccomp y un sistema de ficheros en capas.
- Los namespaces ocultan; los cgroups limitan; las capacidades y seccomp recortan lo que se puede hacer.
- No hay namespace de núcleo: todos comparten el mismo.
- runc crea el contenedor y se puede sustituir por otro *runtime* OCI.
- `--privileged` y el *socket* de Docker anulan gran parte del aislamiento.

## Referencias

- [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html), [user_namespaces(7)](https://man7.org/linux/man-pages/man7/user_namespaces.7.html) y [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html).
- [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), [seccomp](https://docs.kernel.org/userspace-api/seccomp_filter.html) y [OverlayFS](https://docs.kernel.org/filesystems/overlayfs.html).
- Docker: [seguridad](https://docs.docker.com/engine/security/), [seccomp](https://docs.docker.com/engine/security/seccomp/) y [userns-remap](https://docs.docker.com/engine/security/userns-remap/).
- [runc](https://github.com/opencontainers/runc).

## Práctica: un contenedor a mano

**Objetivo:** montar las piezas de un contenedor por separado. Ejecutada el 2026-11-30 con Docker 29.10 sobre Ubuntu.

> El contenedor del laboratorio lleva `CAP_SYS_ADMIN` y va sin AppArmor, porque crea *namespaces* y montajes. Es aceptable aquí, con una imagen conocida, pero no en producción.

### 1. Namespaces

```bash
docker run --rm -it --cap-add SYS_ADMIN --security-opt apparmor=unconfined \
  --security-opt systempaths=unconfined debian:13-slim bash
apt-get update && apt-get install -y --no-install-recommends procps iproute2
unshare --pid --fork --mount --uts --net --ipc --mount-proc bash
hostname caja; hostname; ps ax; ip -br link; uname -r
exit
hostname   # no ha cambiado fuera
```

### 2. Límites

```bash
docker run --rm --memory 64m --pids-limit 20 debian:13-slim \
  sh -c 'cat /sys/fs/cgroup/memory.max /sys/fs/cgroup/pids.max'
docker run --rm --memory 64m python:3.13-slim python -c "bytearray(200*2**20)"; echo $?
```

### 3. Privilegios

```bash
docker run --rm debian:13-slim grep -E 'CapEff|Seccomp:' /proc/self/status
docker run --rm debian:13-slim unshare --mount true
docker run --rm --cap-drop ALL debian:13-slim chown 1000 /tmp
```

### 4. Capas

```bash
docker run --rm -it --cap-add SYS_ADMIN --security-opt apparmor=unconfined --tmpfs /o debian:13-slim bash
cd /o && mkdir baja alta trabajo vista && echo original > baja/f && echo x > baja/g
mount -t overlay overlay -o lowerdir=baja,upperdir=alta,workdir=trabajo vista
echo cambiado > vista/f && rm vista/g
cat baja/f; ls -la alta
```

### 5. Preguntas

- ¿Por qué el programa de 200 MiB termina con 137?
- ¿Qué es el fichero `g` de la capa `alta`?

**Solución orientativa:** 137 es 128 + 9: el núcleo lo mató con `SIGKILL` al superar el límite. `g` es una marca de borrado (dispositivo de caracteres 0, 0) que oculta el fichero de la capa inferior, que sigue existiendo.
