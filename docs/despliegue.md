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
3. Comprueba y arranca:

   ```bash
   docker compose config --quiet && docker compose up -d --build --wait
   ```

4. Restaura una copia o crea el administrador.

> **Cuidado:** este modo desactiva siempre el acceso libre. Mantén `MIDDLEWARES` con una autenticación previa: si usas contraseñas cortas, es la única protección real frente a internet.

## Copias de seguridad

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

## Actualizar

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
