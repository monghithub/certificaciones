#!/usr/bin/env bash
# Una copia al día de la base de la consola. Cron lo lanza cada hora: si ya hay una copia válida de hoy no hace nada,
# y así la copia se hace también los días en que el servidor estuvo apagado a la hora habitual.
set -euo pipefail
umask 077
APP=${CURSO_APP:-$HOME/apps/curso} COPIAS=${CURSO_COPIAS:-$HOME/copias/curso}
mkdir -p "$COPIAS"
exec 9> "$COPIAS/.bloqueo"
flock -w 900 9   # el despliegue usa el mismo bloqueo
for f in "$COPIAS"/consola-"$(date +%Y%m%d)"-*.db; do
  [ -e "$f" ] && "$APP/scripts/copia_consola.sh" comprobar "$f" >/dev/null && exit 0
done
echo "$(date -Is) copia diaria"
"$APP/scripts/copia_consola.sh" copiar "$COPIAS"
python3 "$APP/ops/podar.py" "$COPIAS"
