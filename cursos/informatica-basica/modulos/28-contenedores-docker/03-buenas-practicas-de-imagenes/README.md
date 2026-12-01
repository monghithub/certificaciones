# Buenas prácticas de imágenes

## Objetivos de aprendizaje

- **3.1** Reducir el tamaño de la imagen con construcciones multietapa e imágenes base ligeras.
- **3.2** Ejecutar como usuario sin privilegios y minimizar la superficie de ataque.
- **3.3** Fijar versiones de la imagen base y de las dependencias.
- **3.4** Manejar secretos de construcción sin dejarlos en la imagen.

## Construcción multietapa

Para compilar hacen falta herramientas (un JDK, un compilador de Go, `node_modules` de desarrollo) que **no** hacen falta para ejecutar. Una construcción **multietapa** usa una etapa para compilar y otra, más ligera, en la que solo se copia el resultado:

```dockerfile
# Etapa 1: compilar con el JDK completo
FROM eclipse-temurin:21-jdk AS construccion
WORKDIR /src
COPY Hola.java .
RUN javac Hola.java

# Etapa 2: ejecutar solo con el JRE
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=construccion /src/Hola.class .
USER 10001
CMD ["java", "Hola"]
```

Al construirlo en esta máquina, la imagen final ocupó **457 MB**, frente a los **729 MB** de la imagen del JDK que habría hecho falta sin etapas. Los tamaños exactos cambian con cada versión, pero la diferencia se mantiene: la imagen final **no lleva el compilador**, así que pesa menos, se descarga antes y ofrece menos herramientas a un atacante.

```mermaid
flowchart LR
    subgraph E1["<b>Etapa construccion</b><br/>eclipse-temurin:21-jdk, 729 MB"]
        SRC["<b>Hola.java</b>"] -->|"javac"| CLS["<b>Hola.class</b>"]
    end
    subgraph E2["<b>Imagen final</b><br/>eclipse-temurin:21-jre, 457 MB"]
        RUN["<b>Hola.class</b><br/>USER 10001"]
    end
    CLS -->|"COPY --from=construccion"| RUN
    class SRC,CLS dato
    class RUN componente
    class RUN foco
```

```nodos
E1:
  concepto: multietapa
SRC:
  titulo: Código fuente
  texto: Solo hace falta para compilar.
CLS:
  titulo: Resultado de compilar
  texto: Lo único que pasa a la imagen final.
E2:
  titulo: Imagen final
  texto: Solo el JRE y el resultado. No lleva el compilador, así que pesa menos, se descarga antes y ofrece menos herramientas a un atacante.
RUN:
  titulo: Lo que se ejecuta
  texto: Con un usuario sin privilegios.
  seccion: 28-contenedores-docker/03-buenas-practicas-de-imagenes#usuario-sin-privilegios
```

## Imágenes base

| Base | Tamaño orientativo | Cuándo |
|---|---|---|
| Completa (`python:3.12`, `eclipse-temurin:21-jdk`) | Cientos de MB | Etapas de construcción, depuración |
| *Slim* (`python:3.12-slim`) | Bastante menor | Opción por defecto para ejecutar |
| Alpine (`alpine:3.20`) | Unos pocos MB | Binarios estáticos; ojo, usa musl en lugar de glibc y algunas bibliotecas se comportan distinto |
| *Distroless* o `scratch` | Mínimo | Binarios autocontenidos; sin shell, más difíciles de depurar |

## Usuario sin privilegios

Por defecto, el proceso de un contenedor se ejecuta como **root** dentro de él. Si un atacante aprovecha una vulnerabilidad de la aplicación, tendrá root en el contenedor y estará más cerca de escapar al anfitrión. Crea un usuario y cámbiate a él:

```dockerfile
RUN useradd --system --uid 10001 app
USER app
```

Al ejecutar, refuerza el aislamiento con opciones de `docker run` (o sus equivalentes en Compose): `--read-only` (sistema de ficheros de solo lectura), `--cap-drop ALL` (sin capacidades del núcleo) y `--security-opt no-new-privileges`.

## Versiones fijas

| Práctica | Problema que evita |
|---|---|
| `FROM python:3.12-slim` en lugar de `python:latest` | Que una construcción futura use otra versión mayor y rompa la aplicación |
| Fijar por *digest* (`python:3.12-slim@sha256:…`) cuando importa la reproducibilidad exacta | Que la misma etiqueta apunte a otra imagen tras una actualización |
| Dependencias con versión (`requests==2.32.3`) | Que cada construcción instale versiones distintas |

Fijar no significa olvidarse: hay que **reconstruir periódicamente** para incorporar parches de seguridad de la imagen base.

## Secretos de construcción

Si la construcción necesita un secreto (un *token* para descargar dependencias privadas), **no** lo pases con `ARG` ni `ENV`: quedaría grabado en las capas o en el historial de la imagen (`docker history`). BuildKit permite montarlo solo durante el `RUN` que lo necesita:

```dockerfile
RUN --mount=type=secret,id=token \
    TOKEN=$(cat /run/secrets/token) pip install --index-url "https://$TOKEN@pypi.empresa.com/simple" paquete
```

```bash
docker build --secret id=token,src=./token.txt .
```

Los secretos **de ejecución** (contraseñas de base de datos) tampoco van en la imagen: se pasan al arrancar el contenedor con variables de entorno o con ficheros montados.

## Puntos clave

- Multietapa: se compila en una etapa y la imagen final solo lleva lo necesario para ejecutar.
- Las bases *slim* son un buen punto de partida; Alpine y *distroless* reducen más con sus pegas.
- No ejecutes como root: crea un usuario y usa `USER`; refuerza con solo lectura y sin capacidades.
- Fija la versión de la base y de las dependencias, y reconstruye para recibir parches.
- Los secretos nunca van en `ARG`, `ENV` ni en capas: usa `--mount=type=secret` al construir.

## Referencias

- Docker, [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/).
- Docker, [Building best practices](https://docs.docker.com/build/building/best-practices/).
- Docker, [Build secrets](https://docs.docker.com/build/building/secrets/).
