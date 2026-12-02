#!/usr/bin/env bash
# Ejecuta cada práctica en Java y en Python con las imágenes fijadas y compara con salida.txt, o con
# salida-java.txt y salida-python.txt cuando la salida difiere entre lenguajes.
#   cursos/orientacion-a-objetos/practicas/ejecutar.sh [práctica…]
set -euo pipefail
JAVA=eclipse-temurin:25.0.5.1_2-jdk
PYTHON=python:3.15.2-slim
# JUnit para las prácticas de pruebas: se descarga una vez y se comprueba su suma publicada en Maven Central
JUNIT_VERSION=6.1.3
JUNIT_SHA256=e62b96ac475dbcde8599ea905d088f65d90778f86e259b856a49fa5c4ea256ec
cd "$(dirname "$0")"
JUNIT=$PWD/.cache/junit-platform-console-standalone-$JUNIT_VERSION.jar
if [ ! -f "$JUNIT" ]; then
  mkdir -p .cache
  curl -fsSL -o "$JUNIT.parcial" "https://repo1.maven.org/maven2/org/junit/platform/junit-platform-console-standalone/$JUNIT_VERSION/junit-platform-console-standalone-$JUNIT_VERSION.jar"
  echo "$JUNIT_SHA256  $JUNIT.parcial" | sha256sum -c --quiet && mv "$JUNIT.parcial" "$JUNIT"
fi
fallos=0
for d in ${@:-*/}; do
  d=${d%/}
  for lenguaje in java python; do
    esperada="$d/salida-$lenguaje.txt"
    [ -f "$esperada" ] || esperada="$d/salida.txt"
    [ -f "$esperada" ] || continue
    # Una práctica puede traer java.sh o python.sh con su propia orden (por ejemplo, compilar y lanzar las pruebas)
    if [ $lenguaje = java ]; then
      orden="java Main.java"; [ -f "$d/java.sh" ] && orden="sh java.sh"
      salida=$(docker run --rm --network none -v "$PWD/$d:/p:ro" -v "$JUNIT:/junit.jar:ro" -w /p "$JAVA" sh -c "$orden" 2>&1) || true
    else
      orden="python main.py"; [ -f "$d/python.sh" ] && orden="sh python.sh"
      salida=$(docker run --rm --network none -v "$PWD/$d:/p:ro" -w /p -e PYTHONDONTWRITEBYTECODE=1 "$PYTHON" sh -c "$orden" 2>&1) || true
    fi
    if [ "$salida" = "$(cat "$esperada")" ]; then
      echo "ok    $d ($lenguaje)"
    else
      echo "FALLO $d ($lenguaje)"; diff <(echo "$salida") "$esperada" || true; fallos=$((fallos + 1))
    fi
  done
done
exit $fallos
