# Desplegar la consola en una máquina nueva

Con este repositorio y **una copia de la base de datos** se recupera la consola completa.

## Qué está en git y qué no

| Qué | Dónde está | Si se pierde |
|---|---|---|
| Código, cursos y documentación | Este repositorio | Se clona de nuevo |
| Fuente de «Informática Básica» | Repositorio privado `conocimiento` | El curso ya importado está aquí; solo hace falta para editarlo |
| **Usuarios y avance** | Volumen de Docker, `/data/app.db` | **Solo se recupera de una copia** |
| `.env` (claves y opciones) | Solo en la máquina | Se crea otro; las sesiones abiertas se cierran |
| `libros.yaml` (material de terceros) | Solo en la instalación local | Se copia a mano; no se publica |

Nunca se versionan el `.env` ni la base de datos: este repositorio es público.

## Requisitos

Linux con Docker Engine y Compose 2.24 o posterior, `git` y `python3`. Para importar o editar contenido, además, las dependencias de `requirements-app.txt`.

## Instalación local

```bash
git clone https://github.com/monghithub/certificaciones.git && cd certificaciones
cp .env.example .env && chmod 600 .env
python3 -c "import secrets; print(secrets.token_urlsafe(48))"   # cópialo en SECRET_KEY
docker compose up -d --build --wait
```

Si el contenido más reciente aún no está fusionado, cambia a su rama antes del último paso (`git switch <rama>`).

Después, **una** de las dos opciones:

- **Con copia:** `scripts/copia_consola.sh restaurar /ruta/copia.db`.
- **Desde cero:** crea el primer administrador.

  ```bash
  docker compose run --rm consola python -m app.crear_admin admin --nombre "Administrador"
  ```

La consola queda en <http://127.0.0.1:8000>. Las demás opciones están en [consola.md](consola.md#variables-de-entorno). Para entrar sin contraseña en una red de confianza, define `ACCESO_LIBRE_USUARIO`.

## Publicarla en un servidor con Traefik

`compose.traefik.yaml` la une a la red `proxy`, pide el certificado y no publica puertos. Necesita Traefik con un punto de entrada `websecure`, un resolutor de certificados y un *middleware* de autenticación.

1. Clona el repositorio en el servidor y crea `.env` como arriba.
2. Añade a `.env`:

   ```text
   COMPOSE_FILE=compose.yaml:compose.traefik.yaml
   DOMINIO=curso.example.com
   MIDDLEWARES=auth-admins@docker
   FORWARDED_ALLOW_IPS=<subred de la red proxy>
   PASSWORD_MIN_LENGTH=10
   ```

   La subred se consulta con `docker network inspect proxy --format '{{range .IPAM.Config}}{{.Subnet}}{{end}}'`.

   Si el *middleware* es oauth2-proxy y Traefik pasa el correo identificado (`authResponseHeaders=X-Auth-Request-Email`), añade `ACCESO_CABECERA_EMAIL=X-Auth-Request-Email` y asigna a cada usuario su correo en la administración: entrará sin contraseña ([consola.md](consola.md#entrar-con-el-correo-del-proxy)).
3. Comprueba y arranca:

   ```bash
   docker compose config --quiet && docker compose up -d --build --wait
   ```

4. Restaura una copia o crea el administrador.

> **Cuidado:** este modo desactiva siempre el acceso libre. Mantén `MIDDLEWARES` con una autenticación previa: si usas contraseñas cortas, es la única protección real frente a internet.

## Despliegue automático (atlas)

Con cada `push` a `main` y la CI en verde, la CI publica la imagen con los cursos dentro (`ghcr.io/monghithub/certificaciones`) y la despliega por SSH. Se activa con la variable del repositorio `DESPLIEGUE_ATLAS=true`; sin ella, la CI no publica ni despliega.

En el servidor, `ops/atlas/desplegar.sh`:

1. Solo acepta un resumen `sha256:…`: la clave de la CI no puede lanzar nada más.
2. Se niega si el `.env` define `ACCESO_LIBRE_USUARIO`.
3. Hace una copia previa en `~/copias/curso/despliegues`. Sin copia válida no despliega.
4. Arranca la versión nueva. Si no está sana en 120 s, vuelve a la anterior y, si la base cambió de versión, restaura la copia previa. El job falla.

### Instalarlo en un servidor nuevo

Como el usuario `deploy`, con la instalación de [Publicarla en un servidor con Traefik](#publicarla-en-un-servidor-con-traefik) en `~/apps/curso`:

1. En `.env`, añade `compose.imagen.yaml` al final de `COMPOSE_FILE` y la imagen publicada:

   ```text
   COMPOSE_FILE=compose.yaml:compose.traefik.yaml:compose.imagen.yaml
   IMAGEN=ghcr.io/monghithub/certificaciones@sha256:<resumen>
   ```

   El resumen de la última imagen sale con `docker buildx imagetools inspect ghcr.io/monghithub/certificaciones:main`. Después, `docker compose up -d --wait`.
2. Instala el script **copiándolo**; la CI no puede cambiar esta copia:

   ```bash
   install -m 755 ~/apps/curso/ops/atlas/desplegar.sh ~/bin/curso-desplegar
   ```

3. Crea una clave para la CI y autorízala solo para ese script, en `~/.ssh/authorized_keys`:

   ```text
   restrict,command="/home/deploy/bin/curso-desplegar" ssh-ed25519 AAAA… ci-curso
   ```

4. En GitHub, crea el entorno `atlas`, limitado a la rama `main`, con los secretos `ATLAS_SSH_KEY` (clave privada), `ATLAS_HOST` (dirección del servidor) y `ATLAS_KNOWN_HOSTS` (salida de `ssh-keyscan` **comprobada** con la huella del servidor). Después, define la variable `DESPLIEGUE_ATLAS=true`.

Si se cambia `desplegar.sh` en el repositorio, repite el paso 2 tras `git pull` en `~/apps/curso`. Para desplegar una versión anterior a mano: `~/bin/curso-desplegar sha256:<resumen>`.

## «Preguntar a Claude» en el servidor

El trabajador corre en un contenedor junto a la consola, con la misma imagen (que incluye Claude Code), así que se despliega y vuelve atrás con ella. No tiene puertos ni acceso a Docker; habla con la consola por una red interna, sin pasar por Traefik. Funcionamiento y límites: [consola.md](consola.md#preguntar-a-claude-en-los-tests).

1. En titan (o donde tengas sesión de Claude Code con tu cuenta), en tu terminal: `claude setup-token`. Inicia sesión en el navegador y copia el token.
2. Guárdalo en el `.env` del servidor sin que quede en el historial:

   ```bash
   ssh -t atlas-deploy 'read -rsp "Token: " T && echo && echo "CLAUDE_CODE_OAUTH_TOKEN=$T" >> ~/apps/curso/.env && echo guardado'
   ```

3. Añade al `.env`, si no están, el token de la API interna y la carpeta de libros (puede estar vacía):

   ```text
   CONSULTAS_TOKEN=<openssl rand -hex 32>
   LIBROS_DIR=/home/deploy/apps/curso-libros
   COMPOSE_FILE=compose.yaml:compose.traefik.yaml:compose.imagen.yaml:compose.consultas.yaml
   ```

4. Los libros (Markdown, material de terceros) se copian a mano y **nunca** van a git ni a la imagen, que son públicos. El contenedor lee con otro usuario, así que la carpeta debe ser legible por todos (`chmod -R a+rX`); queda protegida porque `~/apps` no lo es.
5. `docker compose up -d --wait` y, para ver lo que hace, `docker compose logs -f trabajador`.

El token caduca al año o cuando lo revoques en tu cuenta de Claude: cámbialo en `.env` y vuelve a arrancar. Para desactivar el trabajador, quita `compose.consultas.yaml` de `COMPOSE_FILE` y arranca de nuevo.

## Copias de seguridad

### Automáticas

| Dónde | Cuándo | Cuántas se conservan |
|---|---|---|
| Servidor, `~/copias/curso` | Una al día; cron lo intenta cada hora y no repite si ya hay copia de hoy | La última de los 30 últimos días con copia y de los 12 últimos meses |
| Servidor, `~/copias/curso/despliegues` | Antes de cada despliegue | Las 10 últimas |
| titan, `privado/copias/atlas` del clon de trabajo (no se versiona) | Cuando titan está encendido, cada hora trae las copias diarias que le falten y las comprueba | Todas: titan nunca borra |

Si el servidor está apagado, no hay copia ese día; si titan está apagado, trae las que falten al encenderse. Titan **tira** de las copias: desde el servidor no se pueden borrar las suyas.

En el servidor (`crontab -e`, como `deploy`):

```text
40 * * * * $HOME/apps/curso/ops/atlas/copia-diaria.sh >> $HOME/log/copia-curso.log 2>&1
```

En titan (necesita el alias `atlas-deploy` de `~/.ssh/config` y una clave sin frase o un agente):

```bash
cp ~/Sistema/aplicaciones/atlas/certificaciones/ops/titan/copias-curso.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now copias-curso.timer
journalctl --user -u copias-curso   # qué ha traído
```

### A mano

```bash
scripts/copia_consola.sh copiar ~/copias/consola       # con la consola en marcha
scripts/copia_consola.sh comprobar ~/copias/consola/consola-AAAAMMDD-HHMMSS.db
scripts/copia_consola.sh restaurar ~/copias/consola/consola-AAAAMMDD-HHMMSS.db
```

- Haz una **antes de actualizar** y antes de apagar o borrar una máquina.
- Guarda al menos una **en otro equipo**: en el mismo disco no protege de una avería.
- Contienen usuarios y *hashes* de contraseñas. Se crean con permisos solo para ti.
- Una copia dañada o vacía se rechaza. Al restaurar, los ficheros de la base actual se guardan antes en un `.tar`, junto a la copia.

## Mover la consola a otra máquina

1. En la máquina antigua: `copiar` y `docker compose stop`.
2. Lleva el fichero a la nueva, por ejemplo con `scp`.
3. En la nueva: instala y `restaurar`.
4. Comprueba los recuentos con `comprobar` y entra con tu usuario.

**No uses las dos a la vez:** las bases no se sincronizan.

## Pasar el avance a otro usuario

Se hace sobre una **copia**, que no se modifica; el resultado se restaura después:

```bash
python3 scripts/pasar_avance.py copia.db admin monghit resultado.db --admin   # --admin: el destino pasa a administrador
scripts/copia_consola.sh restaurar resultado.db
```

Pasa lecturas, intentos, matrículas y dudas, y muestra los recuentos. Si un registro está en los dos usuarios, se conserva el más antiguo.

## Actualizar

En atlas, con el despliegue automático, basta con fusionar en `main`. En otra máquina:

```bash
scripts/copia_consola.sh copiar ~/copias/consola
git pull --ff-only
docker compose up -d --build --wait
```

Si solo cambia el contenido de `cursos/`, basta con «Recargar contenido» en la web.

## Actualizar «Informática Básica»

El curso se genera desde el repositorio `conocimiento`. Se edita allí y se importa:

```bash
python scripts/importar_conocimiento.py /ruta/a/conocimiento/temas
python scripts/generar_glosario.py
```

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| No arranca | `docker compose logs consola`; suele faltar `SECRET_KEY` |
| `no such service` o `!reset` no reconocido | Versión de Compose anterior a la 2.24 |
| Certificado por defecto | El dominio no apunta al servidor, o Traefik no ve la red `proxy` |
| Entra en bucle al iniciar sesión | `COOKIE_SECURE=true` sin HTTPS |
| Los cursos no aparecen | `./cursos` no está junto a `compose.yaml` |
