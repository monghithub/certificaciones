#!/usr/bin/env bash
# Ejecuta cada práctica sin red, con la imagen fijada, y compara su salida con salida.txt.
#   cursos/agentes-en-produccion/practicas/ejecutar.sh [práctica…]
#   ACTUALIZAR=1 … escribe salida.txt en lugar de compararlo
set -euo pipefail
PYTHON=python:3.15.2-slim
cd "$(dirname "$0")"
fallos=0
for d in ${@:-[0-9]*/}; do
  d=${d%/}
  [ -f "$d/main.py" ] || continue
  if ! salida=$(docker run --rm --network none -v "$PWD/$d:/p:ro" -v "$PWD/comun:/comun:ro" -w /p \
      -e PYTHONPATH=/comun -e PYTHONDONTWRITEBYTECODE=1 "$PYTHON" python main.py 2>&1); then
    echo "FALLO $d (error al ejecutar)"; echo "$salida"; fallos=$((fallos + 1)); continue
  fi
  if [ -n "${ACTUALIZAR:-}" ]; then echo "$salida" > "$d/salida.txt"; echo "escrita $d"; continue; fi
  if [ -f "$d/salida.txt" ] && [ "$salida" = "$(cat "$d/salida.txt")" ]; then
    echo "ok    $d"
  else
    echo "FALLO $d"; diff <(echo "$salida") "$d/salida.txt" || true; fallos=$((fallos + 1))
  fi
done
exit $fallos
