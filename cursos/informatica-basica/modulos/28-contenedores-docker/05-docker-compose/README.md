# Docker Compose

## Objetivos de aprendizaje

- **5.1** Describir una aplicación de varios servicios en un fichero `compose.yaml`.
- **5.2** Usar la red y los volúmenes que crea Compose.
- **5.3** Ordenar el arranque con `depends_on` y comprobaciones de salud.
- **5.4** Manejar el ciclo de vida con los comandos de Compose.

## Un fichero en lugar de cinco comandos

Una aplicación real tiene varias piezas: la web, una caché, una base de datos. Con `docker run` habría que crear la red, el volumen y cada contenedor con sus opciones, en orden. **Docker Compose** lo describe todo en un fichero YAML y lo levanta con un solo comando:

```yaml
services:
  web:
    image: demo-hola:1
    ports:
      - "127.0.0.1:18082:8000"
    depends_on:
      cache:
        condition: service_healthy
  cache:
    image: redis:7-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 2s
      retries: 10
    volumes:
      - datos:/data

volumes:
  datos:
```

## Lo que Compose hace por ti

- **Una red por proyecto.** Todos los servicios se conectan a una red propia y se resuelven **por el nombre del servicio**. Desde `web`, el nombre `cache` resuelve a la IP del contenedor de Redis (comprobado al escribir esta lección).
- **Volúmenes con nombre.** `datos` se crea una vez y persiste entre `down` y `up`, salvo que se borre explícitamente.
- **Nombres predecibles.** Los recursos llevan el nombre del proyecto como prefijo (`democomp-web-1`, `democomp_default`), así que varios proyectos conviven sin chocar.

## Orden de arranque y salud

`depends_on` sin más solo garantiza que el contenedor de la dependencia **se ha creado y arrancado**, no que esté **listo** para recibir peticiones. Una base de datos puede tardar varios segundos en aceptar conexiones. Con `condition: service_healthy`, Compose espera a que la comprobación de salud (`healthcheck`) de la dependencia pase:

| `condition` | Espera a que la dependencia… |
|---|---|
| `service_started` (por defecto) | Haya arrancado |
| `service_healthy` | Pase su `healthcheck` |
| `service_completed_successfully` | Termine con éxito (útil para migraciones) |

Aun así, la aplicación debería **tolerar** que la dependencia no esté disponible un momento (reintentos), porque en producción puede caerse y volver en cualquier momento.

## Ciclo de vida

| Comando | Qué hace |
|---|---|
| `docker compose up -d` | Crea y arranca todo en segundo plano (`--wait` espera a que estén sanos) |
| `docker compose ps` | Estado de los servicios |
| `docker compose logs -f web` | Salida de un servicio |
| `docker compose exec web sh` | Shell en un servicio en marcha |
| `docker compose up -d --build` | Reconstruye las imágenes con `build:` y recrea lo que cambió |
| `docker compose down` | Para y elimina contenedores y red; **conserva los volúmenes** |
| `docker compose down -v` | Además, **borra los volúmenes** (¡y sus datos!) |

## Configuración y secretos

Compose lee automáticamente un fichero `.env` junto al `compose.yaml` para sustituir variables (`${PUERTO:-8000}`), y `env_file:` pasa variables a un servicio. Ese `.env` no se sube al repositorio; se acompaña de un `.env.example` sin valores reales.

## Puntos clave

- `compose.yaml` describe servicios, redes y volúmenes; `docker compose up` lo levanta todo.
- Compose crea una red por proyecto en la que los servicios se resuelven por su nombre.
- `depends_on` sin condición no espera a que la dependencia esté lista; usa `service_healthy` con un `healthcheck`.
- `down` conserva los volúmenes; `down -v` los borra.
- La configuración va en `.env` (fuera de Git) y `env_file`.

## Referencias

- Docker, [Docker Compose](https://docs.docker.com/compose/).
- Docker, [Compose file reference](https://docs.docker.com/reference/compose-file/) y [services](https://docs.docker.com/reference/compose-file/services/).
- Docker, [Control startup order](https://docs.docker.com/compose/how-tos/startup-order/).
