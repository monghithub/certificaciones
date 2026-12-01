# Imágenes y Dockerfile

## Objetivos de aprendizaje

- **2.1** Escribir un Dockerfile con las instrucciones básicas.
- **2.2** Explicar las capas y ordenar las instrucciones para aprovechar la caché.
- **2.3** Distinguir CMD y ENTRYPOINT, y la forma exec de la forma shell.
- **2.4** Controlar el contexto de construcción con .dockerignore.

## Un Dockerfile completo

Este Dockerfile empaqueta un pequeño servidor HTTP en Python:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN useradd --system --uid 10001 app
USER app
EXPOSE 8000
CMD ["python", "app.py"]
```

| Instrucción | Qué hace |
|---|---|
| `FROM` | Imagen base de la que se parte |
| `WORKDIR` | Directorio de trabajo para las instrucciones siguientes y para el contenedor |
| `COPY` | Copia ficheros del contexto de construcción a la imagen |
| `RUN` | Ejecuta un comando **al construir** y guarda el resultado como una capa |
| `USER` | Usuario con el que se ejecutan las instrucciones siguientes y el contenedor |
| `EXPOSE` | **Documenta** el puerto en el que escucha la aplicación; no lo publica |
| `ENV` / `ARG` | Variables de entorno de la imagen (también en ejecución) / variables solo de construcción |
| `CMD` | Comando por defecto **al ejecutar** el contenedor |

Se construye y se ejecuta con:

```bash
docker build -t demo-hola:1 .
docker run --rm -p 127.0.0.1:18080:8000 demo-hola:1
curl http://127.0.0.1:18080/     # hola
```

## Capas y caché

Cada `RUN`, `COPY` o `ADD` crea una **capa**. Al reconstruir, Docker reutiliza la capa de la caché si la instrucción y sus entradas no han cambiado; **en cuanto una capa cambia, todas las siguientes se reconstruyen**.

Por eso el orden importa. En el ejemplo, `requirements.txt` se copia y se instala **antes** de copiar el resto del código. Al cambiar solo `app.py`, la reconstrucción reutiliza la capa de `pip install` (aparece como `CACHED`) y solo repite el `COPY . .`. Si se copiara todo primero, cada cambio de código reinstalaría las dependencias.

```mermaid
flowchart TB
    B["<b>FROM python:3.12-slim</b><br/>imagen base"]
    R["<b>COPY requirements.txt</b>"]
    P["<b>RUN pip install</b><br/>CACHED"]
    C["<b>COPY . .</b><br/>cambió app.py: se repite"]
    U["<b>RUN useradd</b><br/>se repite"]
    B --> R --> P --> C --> U
    class B,R capa
    class P dato
    class C,U aviso
    class C foco
```

```nodos
B:
  titulo: Imagen base
  texto: Lo que menos cambia, abajo del todo.
R:
  titulo: Solo el fichero de dependencias
  texto: Se copia antes que el código para que su capa no dependa de app.py.
P:
  concepto: capa
C:
  titulo: La capa que cambió
  texto: En cuanto una capa cambia, todas las siguientes se reconstruyen. Por eso el código va después de instalar las dependencias.
U:
  titulo: Capas siguientes
  texto: Se repiten porque están encima de una capa que cambió, aunque su instrucción sea la misma.
```

Regla práctica: **de lo que menos cambia a lo que más cambia**.

## CMD y ENTRYPOINT

- `CMD` es el comando **por defecto**: los argumentos de `docker run imagen …` lo **sustituyen** por completo.
- `ENTRYPOINT` es el ejecutable fijo; los argumentos de `docker run` se **añaden** a él, y `CMD` aporta los argumentos por defecto.

```dockerfile
ENTRYPOINT ["echo", "hola"]
CMD ["mundo"]
```

`docker run demo-ep` imprime `hola mundo`; `docker run demo-ep a todos` imprime `hola a todos`.

## Forma exec y forma shell

| Forma | Ejemplo | Qué ejecuta |
|---|---|---|
| **Exec** (recomendada) | `CMD ["python", "app.py"]` | El programa directamente |
| **Shell** | `CMD python app.py` | `/bin/sh -c "python app.py"` |

Con la forma shell, el proceso principal (PID 1) puede ser el propio `sh`, que **no reenvía las señales** al programa. Al hacer `docker stop`, Docker envía SIGTERM, espera 10 segundos por defecto y, si el contenedor sigue vivo, lo mata con SIGKILL: la aplicación no tiene ocasión de terminar ordenadamente.

Hay un segundo detalle: en Linux, el **PID 1 no recibe la acción por defecto de SIGTERM** si no instala un manejador. Un programa que no maneja la señal tarda también esos 10 segundos aunque use la forma exec. Las soluciones son manejar SIGTERM en la aplicación (los frameworks web suelen hacerlo) o arrancar el contenedor con `docker run --init`, que pone un proceso *init* mínimo como PID 1 que sí reenvía las señales.

## El contexto y .dockerignore

`docker build .` envía al constructor **todo el directorio** (el contexto). Un `.dockerignore` excluye lo que no debe ir: `.git`, entornos virtuales, bases de datos locales y, sobre todo, **ficheros con secretos** como `.env`, que de otro modo podrían acabar dentro de la imagen con un `COPY . .`.

```text
.git
.venv
__pycache__
*.db
.env
```

## Puntos clave

- Un Dockerfile describe la imagen: `FROM`, `WORKDIR`, `COPY`, `RUN`, `USER`, `EXPOSE`, `CMD`.
- `RUN` actúa al construir; `CMD`, al ejecutar. `EXPOSE` documenta, no publica.
- Cada capa que cambia invalida las siguientes: ordena de lo que menos cambia a lo que más.
- `CMD` se sustituye con los argumentos de `docker run`; a `ENTRYPOINT` se le añaden.
- Usa la forma exec, y maneja SIGTERM o usa `--init` para que el contenedor pare a tiempo.
- `.dockerignore` reduce el contexto y evita meter secretos en la imagen.

## Referencias

- Docker, [Dockerfile reference](https://docs.docker.com/reference/dockerfile/).
- Docker, [Docker build cache](https://docs.docker.com/build/cache/).
- Docker, [Build context](https://docs.docker.com/build/concepts/context/).
- Docker, [docker container run](https://docs.docker.com/reference/cli/docker/container/run/) (opción `--init`).
