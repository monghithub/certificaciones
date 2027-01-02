#!/usr/bin/env bash
# Ejecuta real.py de una práctica con un modelo local. La primera vez descarga el modelo en un volumen de Docker.
#   cursos/agentes-en-produccion/practicas/con-ollama.sh <práctica>     MODELO=qwen3:1.7b por defecto
#   cursos/agentes-en-produccion/practicas/con-ollama.sh --limpiar      borra el contenedor, la red y el modelo
set -euo pipefail
PYTHON=python:3.15.2-slim
OLLAMA=ollama/ollama:0.40.26
MODELO=${MODELO:-qwen3:1.7b}
NOMBRE=agentes-lab-ollama
if [ "${1:-}" = "--limpiar" ]; then
  docker rm -f "$NOMBRE" 2>/dev/null || true
  docker network rm "$NOMBRE" 2>/dev/null || true
  docker volume rm "$NOMBRE" 2>/dev/null || true
  exit 0
fi
cd "$(dirname "$0")"
d=${1:?indica la práctica, por ejemplo 12-bucle-del-agente}; d=${d%/}
[ -f "$d/real.py" ] || { echo "$d no tiene variante con modelo real"; exit 1; }
docker network inspect "$NOMBRE" >/dev/null 2>&1 || docker network create "$NOMBRE" >/dev/null
docker container inspect "$NOMBRE" >/dev/null 2>&1 ||
  docker run -d --name "$NOMBRE" --network "$NOMBRE" --cpus 6 --memory 8g -v "$NOMBRE:/root/.ollama" "$OLLAMA" >/dev/null
docker start "$NOMBRE" >/dev/null
for _ in $(seq 30); do docker exec "$NOMBRE" ollama list >/dev/null 2>&1 && break; sleep 1; done
docker exec "$NOMBRE" ollama show "$MODELO" >/dev/null 2>&1 || docker exec "$NOMBRE" ollama pull "$MODELO"
docker run --rm --network "$NOMBRE" -v "$PWD/$d:/p:ro" -v "$PWD/comun:/comun:ro" -w /p -e PYTHONPATH=/comun \
  -e PYTHONDONTWRITEBYTECODE=1 -e OLLAMA_URL="http://$NOMBRE:11434" -e MODELO="$MODELO" "$PYTHON" python real.py
