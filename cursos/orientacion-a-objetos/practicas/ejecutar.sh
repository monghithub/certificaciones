#!/usr/bin/env bash
# Ejecuta cada práctica en Java y en Python con las imágenes fijadas y compara con salida.txt, o con
# salida-java.txt y salida-python.txt cuando la salida difiere entre lenguajes.
#   cursos/orientacion-a-objetos/practicas/ejecutar.sh [práctica…]
set -euo pipefail
JAVA=eclipse-temurin:25.0.5.1_2-jdk
PYTHON=python:3.15.2-slim
cd "$(dirname "$0")"
fallos=0
for d in ${@:-*/}; do
  d=${d%/}
  for lenguaje in java python; do
    esperada="$d/salida-$lenguaje.txt"
    [ -f "$esperada" ] || esperada="$d/salida.txt"
    [ -f "$esperada" ] || continue
    if [ $lenguaje = java ]; then
      salida=$(docker run --rm --network none -v "$PWD/$d:/p:ro" -w /p "$JAVA" java Main.java 2>&1) || true
    else
      salida=$(docker run --rm --network none -v "$PWD/$d:/p:ro" -w /p -e PYTHONDONTWRITEBYTECODE=1 "$PYTHON" python main.py 2>&1) || true
    fi
    if [ "$salida" = "$(cat "$esperada")" ]; then
      echo "ok    $d ($lenguaje)"
    else
      echo "FALLO $d ($lenguaje)"; diff <(echo "$salida") "$esperada" || true; fallos=$((fallos + 1))
    fi
  done
done
exit $fallos
