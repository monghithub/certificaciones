#!/usr/bin/env python3
"""Copia el código y la salida de cada práctica en su lección, entre las marcas `[//]: # (practica:NOMBRE)` y
`[//]: # (/practica)`, que no se ven ni en la consola ni en GitHub. Así la lección muestra siempre lo que ejecuta ejecutar.sh.

    cursos/orientacion-a-objetos/practicas/incrustar.py [--comprobar]
"""
import re
import sys
from pathlib import Path

PRACTICAS = Path(__file__).resolve().parent
CURSO = PRACTICAS.parent
MARCA = re.compile(r"(\[//\]: # \(practica:([\w-]+)\)\n)(.*?)(\[//\]: # \(/practica\))", re.S)


def _ficheros(d: Path, patron: str, comentario: str) -> str:
    """El código de la práctica; si hay varios ficheros, todos, cada uno precedido de su nombre."""
    ficheros = sorted(d.glob(patron))
    if len(ficheros) == 1:
        return ficheros[0].read_text(encoding="utf8").rstrip()
    return "\n\n".join(f"{comentario} ---- {f.name} ----\n" + f.read_text(encoding="utf8").rstrip() for f in ficheros)


def bloque(nombre: str) -> str:
    d = PRACTICAS / nombre
    java = _ficheros(d, "*.java", "//")
    python = _ficheros(d, "*.py", "#")
    codigo = f"\n```java pestaña\n{java}\n```\n\n```python pestaña\n{python}\n```\n\n"
    if (d / "salida.txt").exists():
        salida = (d / "salida.txt").read_text(encoding="utf8").rstrip()
        return codigo + f"Salida (la misma en los dos lenguajes):\n\n```text\n{salida}\n```\n\n"
    sj = (d / "salida-java.txt").read_text(encoding="utf8").rstrip()
    sp = (d / "salida-python.txt").read_text(encoding="utf8").rstrip()
    return codigo + f"Salida:\n\n```java pestaña\n{sj}\n```\n\n```python pestaña\n{sp}\n```\n\n"


def main(comprobar: bool) -> int:
    distintas = []
    for f in sorted(CURSO.glob("modulos/*/*/README.md")):
        texto = f.read_text(encoding="utf8")
        nuevo = MARCA.sub(lambda m: m.group(1) + bloque(m.group(2)) + m.group(4), texto)
        if nuevo != texto:
            distintas.append(f.relative_to(CURSO))
            if not comprobar:
                f.write_text(nuevo, encoding="utf8")
    for f in distintas:
        print(("desactualizada: " if comprobar else "actualizada: ") + str(f))
    return 1 if comprobar and distintas else 0


if __name__ == "__main__":
    sys.exit(main("--comprobar" in sys.argv))
