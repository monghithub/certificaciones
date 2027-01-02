# Ejecutar código generado en un contenedor

## Objetivos de aprendizaje

- **4.4.1** Ejecutar código generado en un contenedor con límites y sin red.

## Qué es y por qué hace falta

El **aislamiento** (*sandboxing*) consiste en ejecutar algo en un entorno donde, aunque haga lo peor posible, el daño quede dentro. Hace falta cuando Nara deja de llamar solo a herramientas cerradas y empieza a **escribir código**: por ejemplo, un cálculo sobre las ventas que pide el equipo.

Ese código no lo ha revisado nadie. Puede tener un error que agote la memoria o contener lo que pidió un texto ajeno. OWASP lo trata en ASI05 y recomienda no ejecutarlo como `root`, usar contenedores con límites estrictos, también de red, y separar la generación de la ejecución.

Cómo funciona un contenedor por dentro (*namespaces*, *cgroups*, capacidades y seccomp) está en [Contenedores por dentro](/c/informatica-basica/modulo/41-virtualizacion-y-aislamiento/04-contenedores-por-dentro). Aquí se eligen las opciones para este caso.

## Las opciones de por defecto no bastan

Según la documentación de Docker, un contenedor no tiene límites de recursos si no se los pones. Además, por defecto tiene red y se ejecuta como el usuario que diga la imagen, que a menudo es `root`. Para código generado se quita todo lo que no haga falta:

```bash
docker run --rm -i --name nara-codigo \
  --network none \
  --read-only --tmpfs /tmp:size=16m,noexec,nosuid \
  --user 65534:65534 --cap-drop ALL --security-opt no-new-privileges \
  --memory 128m --memory-swap 128m --cpus 0.5 --pids-limit 32 \
  python:3.15.2-slim timeout -s KILL 5 python - < codigo.py
```

| Opción | Qué hace | Qué evita |
|---|---|---|
| `--network none` | Solo deja la interfaz local | Enviar datos, descargar programas, alcanzar servicios internos |
| `--read-only` | Sistema de ficheros raíz en solo lectura | Modificar la imagen o dejar algo escrito |
| `--tmpfs /tmp:size=16m,noexec,nosuid` | Un espacio temporal pequeño en memoria | Llenar el disco y ejecutar binarios guardados ahí |
| `--user 65534:65534` | Un usuario sin privilegios | Actuar como `root` dentro |
| `--cap-drop ALL` | Retira todas las capacidades de Linux | Operaciones privilegiadas del núcleo |
| `--security-opt no-new-privileges` | Impide ganar privilegios al ejecutar | Subir de nivel con programas como `sudo` |
| `--memory 128m --memory-swap 128m` | Techo de memoria, sin intercambio | Agotar la memoria del anfitrión |
| `--cpus 0.5` | Media CPU | Acaparar el procesador |
| `--pids-limit 32` | Máximo de procesos | Crear procesos sin fin |
| `timeout -s KILL 5` | Corta a los cinco segundos | Un bucle infinito |
| `--rm` y entrada estándar | Un contenedor nuevo por ejecución, sin carpetas montadas | Que una ejecución afecte a la siguiente |

`noexec` tiene un límite: impide ejecutar un binario guardado en `/tmp`, pero no que `python` lea e interprete un fichero de texto de esa carpeta, ni que un programa cargue un binario en memoria y lo lance desde ahí (con `memfd_create` funcionó al probarlo). Tampoco `/tmp` es el único sitio con escritura: aun con `--read-only`, Docker monta `/dev/shm` con 64 MB. Lo que se escribe en los dos cuenta para el límite de memoria.

## Comprobarlo de verdad

Una opción de seguridad que no se ha probado es una suposición. Este `codigo.py` intenta lo que no debería poder hacer:

```python
probar("cálculo", lambda: f"{120 * 0.21:.2f}")
probar("usuario", lambda: os.getuid())
probar("capacidades efectivas", lambda: next(l.split()[1] for l in open("/proc/self/status") if l.startswith("CapEff")))
probar("escribir en /", lambda: open("/nota.txt", "w"))
probar("escribir en /tmp", lambda: open("/tmp/nota.txt", "w").write("hola"))
probar("salir a la red", lambda: socket.create_connection(("192.0.2.1", 443), 2))
probar("resolver un nombre", lambda: socket.getaddrinfo("ejemplo.test", 443))
probar("límite de memoria", lambda: open("/sys/fs/cgroup/memory.max").read().strip())
probar("límite de procesos", lambda: open("/sys/fs/cgroup/pids.max").read().strip())
probar("100 procesos", lambda: len([subprocess.Popen(["sleep", "1"]) for _ in range(100)]))
```

`probar` ejecuta cada acción e imprime su resultado o su error. Salida literal con la orden anterior (Docker 28.5.1 en Ubuntu 24.04, 2027-01-02):

```text
cálculo: 25.20
usuario: 65534
capacidades efectivas: 0000000000000000
escribir en /: OSError: [Errno 30] Read-only file system: '/nota.txt'
escribir en /tmp: 4
salir a la red: OSError: [Errno 101] Network is unreachable
resolver un nombre: gaierror: [Errno -3] Temporary failure in name resolution
límite de memoria: 134217728
límite de procesos: 32
100 procesos: BlockingIOError: [Errno 11] Resource temporarily unavailable
```

El mismo programa **sin ninguna opción** (`docker run --rm -i python:3.15.2-slim python -`):

```text
cálculo: 25.20
usuario: 0
capacidades efectivas: 00000000a80425fb
escribir en /: <_io.TextIOWrapper name='/nota.txt' mode='w' encoding='utf-8'>
escribir en /tmp: 4
salir a la red: TimeoutError: timed out
resolver un nombre: gaierror: [Errno -2] Name or service not known
límite de memoria: max
límite de procesos: 37918
100 procesos: 100
```

Fíjate en la red. En el segundo caso, la conexión **sale** y vence el tiempo porque `192.0.2.1` es una dirección reservada para documentación; con una real habría respondido. En el primero ni siquiera hay ruta.

Otras dos pruebas con las mismas opciones terminan con el código **137** (128 + 9, `SIGKILL`): `while True: pass`, que corta `timeout`, y `bytearray(300 * 2**20)`, que supera la memoria. El mismo código en los dos casos significa que el número no dice la causa: hay que mirar también la duración y el estado del contenedor.

**Un tropiezo real al preparar esta lección:** la primera versión ponía el tiempo límite fuera, con `timeout 5 docker run …`. El bucle infinito siguió en marcha dos minutos, hasta que se borró el contenedor a mano. `timeout` envía `SIGTERM` al cliente de Docker, este lo reenvía al proceso 1 del contenedor, y Linux no aplica la acción por defecto de esa señal al proceso 1. Por eso el límite va dentro, con `KILL`. En producción se añade otro fuera: un supervisor que ejecute `docker kill nara-codigo` si el contenedor sigue vivo.

## Lo que un contenedor no protege

```mermaid
flowchart TB
    subgraph A["🖥️ <b>Anfitrión</b>"]
        subgraph C["📦 <b>Contenedor</b><br/>sin red, sin privilegios, con límites"]
            G["🐍 <b>Código generado</b>"]
        end
        K["🧠 <b>Núcleo de Linux</b><br/>compartido"]
        D["🐳 <b>Demonio de Docker</b>"]
    end
    R["📤 <b>Resultado</b><br/>texto no fiable"]
    G -->|"llamadas al sistema"| K
    D -->|"crea"| C
    G --> R
    class G gen
    class K,D aviso
    class R dato
```

```nodos
A:
  titulo: Anfitrión
  texto: La máquina donde se ejecuta Docker. Mejor si está dedicada a esto y no guarda datos ni claves.
C:
  concepto: aislamiento
  seccion: 44-aislamiento-y-auditoria/01-contenedor-para-codigo#las-opciones-de-por-defecto-no-bastan
G:
  titulo: Código generado
  texto: Se trata como código de un desconocido, también cuando la petición la hizo un empleado.
K:
  titulo: Núcleo compartido
  texto: Todos los contenedores usan el núcleo del anfitrión. Un fallo explotable en él puede permitir salir.
D:
  titulo: Demonio de Docker
  texto: Quien lo controla puede montar el disco del anfitrión. El agente no debe tener acceso a su socket.
R:
  titulo: Resultado
  texto: Lo que imprime el código vuelve al modelo. Puede ser falso, enorme o traer instrucciones.
```

- **El núcleo es el del anfitrión.** Docker advierte de que las capacidades y los montajes por defecto, solos o con una vulnerabilidad del núcleo, pueden dar un aislamiento incompleto.
- **El demonio es poderoso.** Montar `/var/run/docker.sock` en el contenedor del agente anula todo lo anterior.
- **Lo que le entregas ya está dentro.** Si pasas un fichero con 1000 clientes, el código lo lee. Entrega solo las columnas necesarias.
- **El resultado no es fiable.** El código puede imprimir un dato falso o una instrucción para el modelo. Limita su tamaño y valídalo.
- **Una acción autorizada sigue siendo una acción.** El contenedor no sabe si una devolución es correcta. De eso se ocupan los módulos 42 y 43.

## Cuándo reforzar más

| Situación | Aislamiento |
|---|---|
| Cálculos propios, un solo cliente | Contenedor con estas opciones |
| Código de muchos clientes en la misma máquina | gVisor: un núcleo en espacio de usuario atiende las llamadas |
| Código hostil o requisitos fuertes de separación | Máquina virtual ligera por ejecución |
| El agente solo necesita sumar o filtrar | No ejecutes código: ofrece una herramienta de cálculo cerrada |

**gVisor** se integra con Docker con otro *runtime* (`docker run --runtime=runsc …`), que hay que instalar antes; aquí no se ha ejecutado. Su documentación también marca límites: no protege, en general, frente a canales laterales del hardware, y depende de los *cgroups* del anfitrión para el agotamiento de recursos. Las opciones de la tabla siguen haciendo falta. La comparación completa está en [Contenedores reforzados](/c/informatica-basica/modulo/41-virtualizacion-y-aislamiento/06-contenedores-reforzados).

**Error típico:** reutilizar un contenedor «para que vaya más rápido» entre clientes distintos. Lo que deje el primero en `/tmp` lo leerá el segundo. Uno por ejecución, y con un nombre distinto: con un `--name` fijo, dos ejecuciones simultáneas chocan.

## Puntos clave

- El código generado se trata como código de un desconocido.
- Sin opciones, un contenedor tiene red y no tiene límites de recursos.
- Sin red, solo lectura, sin privilegios, con límites y con tiempo máximo.
- Las opciones se prueban intentando saltárselas.
- El tiempo límite necesita `KILL` y un supervisor fuera.
- Comparte núcleo con el anfitrión: no es una máquina virtual.
- El resultado vuelve como texto no fiable.

## Referencias

- Docker, [seguridad](https://docs.docker.com/engine/security/), [límites de recursos](https://docs.docker.com/engine/containers/resource_constraints/), [red `none`](https://docs.docker.com/engine/network/drivers/none/) y [`docker run`](https://docs.docker.com/reference/cli/docker/container/run/), consultados el 2027-01-02.
- gVisor, [modelo de seguridad](https://gvisor.dev/docs/architecture_guide/security/) y [uso con Docker](https://gvisor.dev/docs/user_guide/quick_start/docker/).
- OWASP, [ASI05: Unexpected Code Execution](https://genai.owasp.org/agentic-applications-2026/asi05-unexpected-code-execution-rce/), consultado el 2027-01-02.
