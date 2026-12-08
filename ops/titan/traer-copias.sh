#!/usr/bin/env bash
# Trae a este equipo las copias del servidor que falten y las comprueba. Nunca borra copias locales: nada de lo que
# pase en el servidor puede eliminarlas.      ops/titan/traer-copias.sh [ANFITRION] [DIRECTORIO]
set -euo pipefail
umask 077
RAIZ=$(cd "$(dirname "$0")/../.." && pwd)
ANFITRION=${1:-atlas-deploy} DESTINO=${2:-$RAIZ/privado/copias/atlas}  # privado/ no se versiona
SSH=(-o BatchMode=yes -o ConnectTimeout=15)
mkdir -p "$DESTINO"
if ! lista=$(ssh -n "${SSH[@]}" "$ANFITRION" 'ls copias/curso'); then
  echo "El servidor no responde: lo intentaré más tarde."
  exit 0
fi
errores=0
for n in $lista; do
  [[ $n =~ ^consola-[0-9]{8}-[0-9]{6}\.db$ ]] || continue
  [ -e "$DESTINO/$n" ] && continue
  parcial="${DESTINO:?}/${n:?}.parcial"
  if scp -q "${SSH[@]}" "$ANFITRION:copias/curso/$n" "$parcial" && "$RAIZ/scripts/copia_consola.sh" comprobar "$parcial"; then
    mv "$parcial" "$DESTINO/$n"
    echo "Traída $n"
  else
    rm -f "$parcial"
    echo "No he podido traer $n" >&2
    errores=1
  fi
done
exit "$errores"
