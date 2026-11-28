# Ejecutar contenedores

## Objetivos de aprendizaje

- **4.1** Publicar puertos y entender a qué interfaces se exponen.
- **4.2** Persistir datos con volúmenes y montajes enlazados.
- **4.3** Conectar contenedores con redes propias y resolución por nombre.
- **4.4** Configurar con variables de entorno y limitar recursos.

## Puertos

El contenedor tiene su propia red. Para llegar a él desde el anfitrión, hay que **publicar** un puerto:

```bash
docker run -d -p 127.0.0.1:18080:8000 demo-hola:1
#              ^ IP del anfitrión  ^ puerto del anfitrión : puerto del contenedor
```

Si se omite la IP (`-p 18080:8000`), Docker publica en **todas las interfaces** (`0.0.0.0`), y el servicio queda accesible desde la red. Además, Docker gestiona sus propias reglas de cortafuegos, así que un puerto publicado así puede quedar expuesto **aunque** el cortafuegos del anfitrión (por ejemplo, ufw) no lo permita. Para servicios internos, publica en `127.0.0.1` y pon un proxy delante.

## Datos: la capa escribible es efímera

Lo que el contenedor escribe en su sistema de ficheros desaparece al eliminarlo. Para conservar datos:

| | Volumen | Montaje enlazado (*bind mount*) |
|---|---|---|
| Qué es | Almacenamiento gestionado por Docker | Una carpeta o fichero del anfitrión |
| Sintaxis | `-v datos:/var/lib/postgresql/data` | `-v ./config.yml:/app/config.yml:ro` |
| Uso típico | Bases de datos, ficheros subidos | Código en desarrollo, configuración |
| Depende de la estructura del anfitrión | No | Sí |

Comprobado: un contenedor escribe en un volumen y se elimina; otro contenedor nuevo monta el mismo volumen y lee el fichero. El volumen sobrevive a los contenedores hasta que se borra con `docker volume rm`.

## Redes y resolución por nombre

Dos contenedores que tienen que hablar entre sí (una aplicación y su base de datos) deben estar en la misma red. Hay una diferencia importante:

- En la red **bridge por defecto**, los contenedores **no** se encuentran por nombre.
- En una **red definida por el usuario**, Docker ofrece **DNS interno**: cada contenedor resuelve a los demás por su nombre.

```bash
docker network create mi-red
docker run -d --name bd --network mi-red postgres:16
docker run -d --name app --network mi-red -e DB_HOST=bd mi-app:1   # «bd» se resuelve
```

Por eso la aplicación se configura con el **nombre** del otro contenedor, nunca con su IP, que cambia en cada arranque.

## Configuración y recursos

- **Variables de entorno:** `-e DB_HOST=bd` o `--env-file .env`. Es la forma estándar de configurar un contenedor según el entorno (la misma imagen en pruebas y en producción). El fichero `.env` no se sube a Git.
- **Límites:** `--memory 512m` y `--cpus 1.5` usan cgroups. Sin límites, un contenedor puede agotar la memoria del anfitrión.
- **Reinicio:** `--restart unless-stopped` vuelve a arrancar el contenedor si se cae o si se reinicia el anfitrión.

## Comandos del día a día

| Comando | Para qué |
|---|---|
| `docker ps` / `docker ps -a` | Contenedores en marcha / todos |
| `docker logs -f nombre` | Ver la salida del contenedor |
| `docker exec -it nombre sh` | Abrir un shell dentro de un contenedor en marcha |
| `docker stop` / `docker rm` | Parar / eliminar |
| `docker run --rm …` | Eliminar el contenedor automáticamente al terminar |

## Puntos clave

- `-p IP:puerto_anfitrión:puerto_contenedor`; sin IP, se publica en todas las interfaces y puede saltarse el cortafuegos del anfitrión.
- La capa escribible es efímera: los datos persistentes van en volúmenes.
- Los volúmenes los gestiona Docker; los montajes enlazados dependen de las carpetas del anfitrión.
- En una red propia, los contenedores se resuelven por nombre; en la bridge por defecto, no.
- La configuración entra por variables de entorno y los recursos se limitan con `--memory` y `--cpus`.

## Referencias

- Docker, [Volumes](https://docs.docker.com/engine/storage/volumes/) y [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/).
- Docker, [Networking overview](https://docs.docker.com/engine/network/) y [Bridge network driver](https://docs.docker.com/engine/network/drivers/bridge/).
- Docker, [Running containers](https://docs.docker.com/engine/containers/run/).
- Docker, [Packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/) (Docker y ufw).
