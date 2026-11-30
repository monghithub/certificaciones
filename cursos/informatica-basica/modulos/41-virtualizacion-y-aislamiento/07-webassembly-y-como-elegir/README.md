# WebAssembly y cómo elegir

## Objetivos de aprendizaje

- **7.1** Explicar cómo aísla WebAssembly y qué añade WASI.
- **7.2** Comparar todas las tecnologías del tema.
- **7.3** Elegir una opción a partir de las restricciones de un caso.
- **7.4** Combinar capas sin confundir lo que aporta cada una.

## WebAssembly

**Definición.** WebAssembly (Wasm) es un formato de instrucciones para una **máquina virtual de proceso**: no simula un ordenador, sino que ejecuta un módulo dentro de un *runtime* como Wasmtime o un navegador. **No es una VM** en el sentido de la lección 3.

**Cómo aísla:**

- **Memoria lineal:** el módulo solo ve su bloque de memoria, y cada acceso se comprueba.
- **Control de flujo:** los saltos van a destinos conocidos y con el tipo comprobado.
- **Sin acceso ambiental:** no puede abrir un fichero ni la red si el anfitrión no le da la función.

Leer fuera de su memoria de 64 KiB detiene el módulo (Wasmtime 51):

```text
memory fault at wasm address 0x11170 in linear memory of size 0x10000
wasm trap: out of bounds memory access
```

**WASI** es la interfaz estándar con el sistema: ficheros, reloj, red… Se basa en **capacidades**: se empieza sin nada y el anfitrión concede recursos concretos. En la prueba, un módulo que abre `hostname` falla si no se concede ningún directorio y funciona con `wasmtime run --dir /etc`. Las versiones publicadas son 0.1, 0.2 y 0.3.

> Las «capacidades» de WASI y las de Linux se llaman igual, pero son cosas distintas. En Linux son trozos del poder de `root`; en WASI, permisos sobre un recurso concreto que alguien te entrega.

**El coste.** Hay que compilar el programa a Wasm: no ejecuta un binario de Linux ni una imagen cualquiera. El guardián es el *runtime*, así que un fallo en él es un fallo de la frontera.

## La gran comparativa

| | Proceso | Contenedor | gVisor | Kata | MicroVM | VM completa | Wasm |
|---|---|---|---|---|---|---|---|
| Núcleo | Compartido | Compartido | En espacio de usuario | Propio | Propio | Propio | Sin acceso directo |
| Guardián | Núcleo | Núcleo | Sentry y seccomp | KVM y VMM | KVM y VMM mínimo | Hipervisor y VMM | *Runtime* |
| Ejecuta | Binarios del sistema | Imágenes OCI | Imágenes OCI | Imágenes OCI | Núcleo y disco Linux | Casi cualquier sistema | Módulos Wasm |
| Otro sistema operativo | No | No | No | Solo Linux | Linux, sobre todo | Sí | No aplica |
| Necesita virtualización | No | No | No | Sí | Sí | Conviene | No |
| Punto fuerte | Sin coste | Empaquetar | Sin virtualización | Kubernetes | Densidad y clientes ajenos | Compatibilidad | Complementos |
| Punto débil | Poca separación | Núcleo común | Llamadas y huecos | Memoria por pod | Hay que integrarla | Pesada | Recompilar |

### Medido

Mediana de cinco ejecuciones de «arrancar y terminar» en un mismo equipo (AMD Ryzen AI MAX+ 395, Linux 7.0). **No es una prueba de rendimiento general**: no hacen lo mismo, y la última columna explica qué incluye cada una.

| Opción | Tiempo | Qué incluye |
|---|---|---|
| Proceso (`/bin/true`) | < 10 ms | Solo el proceso |
| Con *namespaces* (`unshare`) | < 10 ms | Solo las piezas de aislamiento |
| Wasm (Wasmtime 51) | < 10 ms | El *runtime* y un módulo mínimo |
| gVisor (`runsc do`) | 10-20 ms | El Sentry, sin red |
| `docker run busybox true` | 350 ms | Cliente, demonio, red, capas y runc |
| QEMU con KVM | 300 ms | Arrancar Linux y apagarse |
| Firecracker | 680 ms | Arrancar Linux (unos 130 ms) y reiniciarse para salir |
| QEMU sin KVM | 1230 ms | Lo mismo, emulado |

Tres lecciones de la tabla:

1. **El aislamiento del contenedor es casi gratis**; lo que tarda en `docker run` es todo lo demás.
2. **Que Firecracker salga más lento que QEMU aquí no contradice su diseño.** Se mide el total con su apagado, y el invitado llegó a `init` antes (0,13 s frente a 0,21 s). Además, su ventaja principal es la superficie reducida.
3. **Mide lo que te importa:** arranque, memoria por instancia o llamadas por segundo dan ganadores distintos.

## Cómo elegir

```mermaid
flowchart TB
    Q1{"<b>¿Confías en el código?</b>"}
    Q2{"<b>¿Otro sistema operativo?</b>"}
    Q3{"<b>¿Puedes compilarlo a Wasm?</b>"}
    Q4{"<b>¿Hay virtualización?</b>"}
    R["<b>Contenedor</b><br/>con runc"]
    V["<b>VM completa</b>"]
    W["<b>WebAssembly</b>"]
    G["<b>gVisor</b>"]
    M["<b>Kata o microVM</b>"]
    Q2 -->|"sí"| V
    Q2 -->|"no"| Q1
    Q1 -->|"sí"| R
    Q1 -->|"no"| Q3
    Q3 -->|"sí, es pequeño"| W
    Q3 -->|"no"| Q4
    Q4 -->|"no"| G
    Q4 -->|"sí"| M
    class Q1,Q2,Q3,Q4 decision
    class R,G,W,M,V componente
    class Q1 foco
```

```nodos
Q1:
  titulo: ¿Confías en el código?
  texto: Código propio y revisado, o de terceros, de clientes o generado por una IA.
Q2:
  titulo: ¿Otro sistema operativo?
  texto: Windows, BSD o una versión concreta del núcleo.
Q3:
  titulo: ¿Puedes compilarlo a Wasm?
  texto: Encaja para complementos y funciones pequeñas en un lenguaje con soporte.
Q4:
  titulo: ¿Hay virtualización?
  texto: Que exista /dev/kvm y puedas usarlo. En una VM de nube depende de la virtualización anidada.
R:
  concepto: contenedor
V:
  concepto: maquina-virtual
W:
  concepto: webassembly
G:
  concepto: gvisor
M:
  concepto: microvm
```

| Caso | Restricción que decide | Opción |
|---|---|---|
| API propia en Kubernetes | Código de confianza | Contenedor con runc |
| Servicio de integración continua para terceros | Código ajeno, herramientas de Linux completas | MicroVM |
| Agente de IA que ejecuta órdenes en un servidor **sin** `/dev/kvm` | Código no fiable, sin virtualización | gVisor, sin red y con límites |
| Agente de IA con `/dev/kvm` | Código no fiable | MicroVM nueva por tarea |
| Complementos de usuarios dentro de tu programa | Muchas llamadas breves, permisos finos | WebAssembly |
| Aplicación antigua para Windows | Otro sistema operativo | VM completa |
| Controlador de un equipo médico | Aislar fallos y tiempo real | Microkernel |

## Las capas se combinan

- Un clúster en la nube suele ser **contenedores dentro de VM**.
- Kata es **contenedores dentro de una VM por pod**.
- Firecracker con jailer es **una VM dentro de las piezas de un contenedor**.
- Wasm puede ejecutarse **dentro** de un contenedor.

Dos límites que ninguna tabla arregla. Aislar el cómputo **no aísla los permisos**: una microVM con una clave de administrador de la nube sigue siendo peligrosa. Y todas comparten **el procesador**: los ataques de canal lateral se mitigan con actualizaciones y configuración, o sin compartir máquina.

## Puntos clave

- Wasm aísla con memoria comprobada y sin acceso ambiental; WASI concede recursos concretos.
- Elige por la restricción: sistema operativo, confianza, virtualización disponible y compatibilidad.
- El aislamiento de un contenedor es barato; lo caro es lo que lo rodea.
- Mide tu carga: cada métrica da un ganador distinto.
- Aislar no sustituye a recortar red, credenciales y permisos.

## Referencias

- [Seguridad de WebAssembly](https://webassembly.org/docs/security/), [WASI](https://wasi.dev/) y [su seguridad](https://wasi.dev/security).
- [Seguridad de Wasmtime](https://docs.wasmtime.dev/security.html).
- [Guía de rendimiento de gVisor](https://gvisor.dev/docs/architecture_guide/performance/).
- [Especificación de Firecracker](https://github.com/firecracker-microvm/firecracker/blob/main/SPECIFICATION.md).

## Errores típicos

| Se dice | Lo correcto |
|---|---|
| «Un contenedor es una VM ligera» | Es un proceso aislado: no tiene núcleo propio |
| «Una microVM es un contenedor más seguro» | Es una máquina virtual recortada, con su núcleo |
| «Firecracker es un microkernel» | Es un VMM; su invitado suele ser Linux, que es monolítico |
| «Firecracker sustituye a KVM» | Normalmente se apoya en KVM; sustituye a QEMU |
| «gVisor con KVM es una VM» | Usa KVM para cambiar de contexto; no hay Linux invitado ni hardware virtual |
| «Kata es un hipervisor» | Es un *runtime* que usa QEMU, Cloud Hypervisor, Firecracker… |
| «Linux es híbrido porque carga módulos» | Es monolítico y modular: los módulos van en modo núcleo |
| «Docker en Mac o Windows no usa VM» | Los contenedores Linux se ejecutan en una VM Linux ligera (WSL 2 en Windows) |
| «Wasm ejecuta cualquier programa de Linux» | Ejecuta módulos compilados a Wasm |
| «Si está en una VM, da igual la red y las claves» | El aislamiento de cómputo no limita los permisos que le das |

## Práctica: permisos en WebAssembly

**Objetivo:** comprobar que un módulo no accede a nada que no se le conceda. Ejecutada el 2026-11-30 con Wasmtime 51.0.0.

```bash
docker run --rm -it debian:13-slim bash
apt-get update && apt-get install -y --no-install-recommends curl ca-certificates xz-utils
V=v51.0.0
curl -fsSL https://github.com/bytecodealliance/wasmtime/releases/download/$V/wasmtime-$V-x86_64-linux.tar.xz | tar -xJ
export PATH=$PATH:$PWD/wasmtime-$V-x86_64-linux
cat > lee.wat <<'W'
(module
  (import "wasi_snapshot_preview1" "path_open"
    (func $abrir (param i32 i32 i32 i32 i32 i64 i64 i32 i32) (result i32)))
  (import "wasi_snapshot_preview1" "proc_exit" (func $salir (param i32)))
  (memory (export "memory") 1)
  (data (i32.const 8) "hostname")
  (func (export "_start")
    (call $salir (call $abrir (i32.const 3) (i32.const 0) (i32.const 8) (i32.const 8)
      (i32.const 0) (i64.const 2) (i64.const 0) (i32.const 0) (i32.const 100)))))
W
wasmtime run lee.wat; echo "sin permisos: $?"
wasmtime run --dir /etc lee.wat; echo "con /etc: $?"
cat > fuera.wat <<'W'
(module (memory (export "memory") 1)
  (func (export "_start") (drop (i32.load (i32.const 70000)))))
W
wasmtime run fuera.wat
```

### Preguntas

- ¿Por qué falla la primera ejecución?
- ¿Por qué 70000 está fuera de la memoria?

**Solución orientativa:** el módulo usa el descriptor 3, que no existe hasta que se concede un directorio: devuelve 8 (`badf`) y, con `--dir /etc`, 0. La memoria tiene una página de 64 KiB (65 536 bytes), así que el acceso a 70000 se detiene.
