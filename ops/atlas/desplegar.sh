#!/usr/bin/env bash
# Despliega una imagen publicada por la CI (docs/despliegue.md). Es la única orden que admite la clave SSH de la CI:
# recibe un resumen sha256:… y rechaza todo lo demás. Se instala a mano en ~/bin, así que la CI no puede cambiarlo.
set -euo pipefail
umask 077
APP=${CURSO_APP:-$HOME/apps/curso} COPIAS=${CURSO_COPIAS:-$HOME/copias/curso}
BASE=${CURSO_IMAGEN:-ghcr.io/monghithub/certificaciones}
RESUMEN=${SSH_ORIGINAL_COMMAND:-${1:-}}

fallo() { echo "ERROR: $*" >&2; exit 1; }
[[ $RESUMEN =~ ^sha256:[0-9a-f]{64}$ ]] || fallo "se esperaba un resumen sha256"
cd "$APP"
libre=$(sed -n 's/^[[:space:]]*\(export[[:space:]]\+\)\?ACCESO_LIBRE_USUARIO=//p' .env | tr -d "\"' \t")
[ -z "$libre" ] || fallo "ACCESO_LIBRE_USUARIO está definido en .env"
ANTERIOR=$(sed -n 's/^IMAGEN=//p' .env)
[ -n "$ANTERIOR" ] || fallo "falta IMAGEN en .env"
NUEVA=$BASE@$RESUMEN

mkdir -p "$COPIAS/despliegues"
exec 9> "$COPIAS/.bloqueo"
flock -w 600 9 || fallo "hay otra copia o despliegue en marcha"

poner() { # cambia IMAGEN en .env de una vez
  sed "s|^IMAGEN=.*|IMAGEN=$1|" .env > .env.nuevo && mv .env.nuevo .env
}
version() { # versión del esquema de la base, con la imagen que indique .env
  docker compose run --rm -T --no-deps consola python -c \
    'import sqlite3; print(sqlite3.connect("/data/app.db").execute("select version_num from alembic_version").fetchone()[0])' </dev/null
}
arrancar() { docker compose up -d --no-build --wait --wait-timeout 120 </dev/null; }

copia=$(scripts/copia_consola.sh copiar "$COPIAS/despliegues" | tail -1) || fallo "sin copia previa válida no se despliega"
antes=$(version) || fallo "no se puede leer la versión del esquema"
docker pull -q "$NUEVA" >/dev/null || fallo "no se puede descargar $NUEVA"

poner "$NUEVA"
if arrancar; then
  echo "Desplegada $RESUMEN"
  # se conservan las 10 últimas copias previas y las 3 últimas imágenes (la que está en uso no se puede borrar)
  find "$COPIAS/despliegues" -name 'consola-*.db' | sort -r | tail -n +11 | xargs -r rm -f --
  docker image ls "$BASE" --format '{{.ID}}' | awk '!visto[$0]++' | tail -n +4 | xargs -r docker image rm >/dev/null 2>&1 || true
  exit 0
fi

echo "La versión nueva no está sana: vuelvo a la anterior" >&2
docker compose logs --tail 30 consola >&2 || true
docker compose stop consola >&2 || true
poner "$ANTERIOR"
if [ "$(version || true)" != "$antes" ]; then
  echo "La base cambió de versión: restauro la copia previa" >&2
  scripts/copia_consola.sh restaurar "$copia" >&2 || fallo "NO se ha podido restaurar $copia"
else
  arrancar >&2 || fallo "NO arranca tampoco la versión anterior"
fi
fallo "despliegue deshecho; sigue la versión anterior"
