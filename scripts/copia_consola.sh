#!/usr/bin/env bash
# Copia, comprueba y restaura la base de datos de la consola (Docker Compose).
#
#   scripts/copia_consola.sh copiar DIRECTORIO     copia en línea, con la consola en marcha
#   scripts/copia_consola.sh comprobar FICHERO     integridad y recuento, sin tocar nada
#   scripts/copia_consola.sh restaurar FICHERO     para la consola, guarda la base actual y restaura
#
# Usa el compose del directorio del repositorio (respeta COMPOSE_FILE y COMPOSE_PROJECT_NAME).
set -euo pipefail
umask 077

ORDEN=${1:-} ARG=${2:-}
[ -n "$ORDEN" ] && [ -n "$ARG" ] || { sed -n '2,8s/^# \{0,1\}//p' "$0"; exit 1; }
RAIZ=$(cd "$(dirname "$0")/.." && pwd)
case "$ARG" in /*) ;; *) ARG=$PWD/$ARG ;; esac
cd "$RAIZ"

comprobar() {
  python3 - "$1" <<'PY'
import sqlite3, sys
try:
    c = sqlite3.connect(f"file:{sys.argv[1]}?mode=ro&immutable=1", uri=True)
    if c.execute("pragma integrity_check").fetchone()[0] != "ok":
        sys.exit("La base está dañada.")
    version = c.execute("select version_num from alembic_version").fetchone()
    n = {t: c.execute(f"select count(*) from {t}").fetchone()[0] for t in ("usuario", "progreso_lectura", "intento")}
except sqlite3.Error as e:
    sys.exit(f"No es una base de la consola: {e}")
if not version or not n["usuario"]:
    sys.exit("La copia está vacía: no tiene versión del esquema o usuarios.")
print(f"Correcta. Esquema {version[0]}; {n['usuario']} usuarios, {n['progreso_lectura']} lecturas y {n['intento']} intentos.")
PY
}

extraer() { # extraer ORDEN_DE_COMPOSE...: vuelca una copia coherente por la salida estándar
  docker compose "$@" consola python -c '
import os, sqlite3, sys
o = sqlite3.connect("file:/data/app.db?mode=ro", uri=True)
d = sqlite3.connect("/tmp/copia.db")
o.backup(d)
d.execute("pragma journal_mode=delete")
d.close()
sys.stdout.buffer.write(open("/tmp/copia.db", "rb").read())
os.unlink("/tmp/copia.db")'
}

copiar() { # copiar DIRECTORIO PREFIJO ORDEN...
  local dir=$1 prefijo=$2 destino
  shift 2
  mkdir -p "$dir"
  destino=$dir/$prefijo-$(date +%Y%m%d-%H%M%S).db
  # nombre temporal: una copia fallida nunca sustituye a una buena
  if extraer "$@" > "$destino.parcial" && comprobar "$destino.parcial"; then
    mv "$destino.parcial" "$destino"
    echo "$destino"
  else
    rm -f "$destino.parcial"
    return 1
  fi
}

case "$ORDEN" in
  comprobar) comprobar "$ARG" ;;
  copiar) copiar "$ARG" consola exec -T ;;
  restaurar)
    comprobar "$ARG"
    docker compose stop consola
    if docker compose run --rm -T --no-deps consola test -s /data/app.db </dev/null; then
      echo "Guardo antes la base actual:"
      copiar "$(dirname "$ARG")" antes-de-restaurar run --rm -T --no-deps ||
        { echo "No he podido guardar la base actual: no restauro." >&2; docker compose up -d consola; exit 1; }
    fi
    docker compose run --rm -T --no-deps consola python -c '
import os, sqlite3, sys
open("/tmp/restaurar.db", "wb").write(sys.stdin.buffer.read())
s = sqlite3.connect("/tmp/restaurar.db")
d = sqlite3.connect("/data/app.db")
s.backup(d)
assert d.execute("pragma integrity_check").fetchone()[0] == "ok"
d.close()' < "$ARG"
    docker compose up -d --wait consola
    echo "Restaurada."
    ;;
  *) echo "Orden desconocida: $ORDEN" >&2; exit 1 ;;
esac
