# Qué es un contenedor

## Objetivos de aprendizaje

- **1.1** Explicar qué es un contenedor y qué problema resuelve.
- **1.2** Comparar contenedores y máquinas virtuales.
- **1.3** Identificar las funciones del núcleo Linux en las que se basan (namespaces y cgroups).
- **1.4** Distinguir imagen, contenedor y registro, y situar el estándar OCI.

## El problema: «en mi máquina funciona»

Una aplicación necesita algo más que su código: una versión concreta del lenguaje, bibliotecas del sistema, variables de configuración. Cuando el entorno de producción no coincide con el de desarrollo, aparecen errores que nadie reproduce. Un **contenedor** empaqueta la aplicación **con todo lo que necesita** para ejecutarse, de modo que se comporta igual en el portátil, en la integración continua y en producción.

## Contenedor frente a máquina virtual

| | Máquina virtual | Contenedor |
|---|---|---|
| Qué virtualiza | Un ordenador completo, con su propio núcleo | Solo el espacio de usuario; **comparte el núcleo** del anfitrión |
| Arranque | Minutos (arranca un sistema operativo) | Segundos o menos (arranca un proceso) |
| Tamaño | Gigabytes | De megabytes a cientos de megabytes |
| Aislamiento | Fuerte: un hipervisor separa los núcleos | Menor: un fallo del núcleo afecta a todos los contenedores |
| Sistema operativo | Cualquiera sobre el hipervisor | Contenedores Linux sobre núcleo Linux (en Windows y macOS, Docker usa una VM Linux ligera) |

No son excluyentes: en la nube, lo habitual es ejecutar contenedores **dentro** de máquinas virtuales.

> Los minutos de arranque de la tabla corresponden a un sistema operativo completo: una VM mínima arranca en menos de un segundo. El tema **Virtualización y aislamiento** explica las opciones intermedias (microVM, gVisor, Kata, WebAssembly) y las compara.

## Cómo aísla Linux un proceso

Un contenedor no es un objeto mágico del núcleo: es un **proceso normal** al que se le aplican dos funciones de Linux:

- **Namespaces** (espacios de nombres): dan al proceso su propia vista de un recurso global. Con el *namespace* de procesos ve su propio árbol, donde él es el **PID 1**; con el de red, sus propias interfaces e IP; con el de montaje, su propio sistema de ficheros; también hay *namespaces* de usuarios, de nombre de máquina y de comunicación entre procesos.
- **cgroups** (grupos de control): limitan y miden los recursos que puede usar (CPU, memoria, E/S). `docker run --memory 512m` crea un límite con cgroups.

Puedes comprobarlo: dentro de un contenedor, `ps` muestra solo sus procesos, y el primero tiene el PID 1.

## Imagen, contenedor y registro

```mermaid
flowchart LR
    DF["<b>Dockerfile</b><br/>instrucciones"] -->|"docker build"| IMG["<b>Imagen</b><br/>plantilla de solo lectura"]
    IMG -->|"docker push"| REG["<b>Registro</b><br/>Docker Hub, privado"]
    REG -->|"docker pull"| IMG2["<b>Imagen</b><br/>en otra máquina"]
    IMG2 -->|"docker run"| C1["<b>Contenedor</b><br/>instancia en ejecución"]
    IMG2 -->|"docker run"| C2["<b>Contenedor</b><br/>otra instancia"]
    class DF dato
    class IMG,IMG2 componente
    class REG servicio
    class C1,C2 proceso
    class IMG foco
```

```nodos
DF:
  concepto: dockerfile
IMG:
  concepto: imagen
REG:
  concepto: registro
IMG2:
  titulo: La misma imagen en otra máquina
  texto: Al descargarla se obtiene exactamente el mismo contenido, identificado por su digest.
C1:
  concepto: contenedor
C2:
  titulo: Varias instancias
  texto: De una imagen se crean tantos contenedores como se quiera; cada uno tiene su propia capa escribible.
```

- La **imagen** es una plantilla de **solo lectura**, formada por capas.
- El **contenedor** es una instancia en ejecución de una imagen, con una **capa escribible** propia encima. Lo que escribe se pierde al eliminarlo, salvo que use volúmenes.
- El **registro** almacena y distribuye imágenes (Docker Hub o uno privado).

Una analogía útil: la imagen es la clase y el contenedor, el objeto.

## Un estándar abierto: OCI

La **Open Container Initiative** (OCI) define los estándares del formato de imagen, de la ejecución y de la distribución. Gracias a ella, una imagen construida con Docker se puede ejecutar con Podman, containerd o Kubernetes. «Docker» es una herramienta; los contenedores no dependen de ella.

## Puntos clave

- Un contenedor empaqueta la aplicación con sus dependencias para que se ejecute igual en cualquier sitio.
- Comparte el núcleo del anfitrión: es más ligero que una máquina virtual, pero aísla menos.
- Se basa en dos funciones de Linux: los namespaces (aislamiento) y los cgroups (límites de recursos).
- La imagen es una plantilla de solo lectura; el contenedor, una instancia con una capa escribible; el registro, el almacén de imágenes.
- La OCI estandariza imágenes y ejecución, así que no dependen de una sola herramienta.

## Referencias

- Docker, [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/).
- Linux, [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) y [cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html).
- [Open Container Initiative](https://opencontainers.org/).
