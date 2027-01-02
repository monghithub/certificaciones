#!/usr/bin/env python3
"""Copia el código y la salida de cada práctica en su lección, entre las marcas `[//]: # (practica:NOMBRE)` y
`[//]: # (/practica)`, que no se ven ni en la consola ni en GitHub. Así la lección muestra lo que ejecuta ejecutar.sh.

    cursos/agentes-en-produccion/practicas/incrustar.py [--comprobar]
"""
import re
import sys
from pathlib import Path

PRACTICAS = Path(__file__).resolve().parent
CURSO = PRACTICAS.parent
MARCA = re.compile(r"(\[//\]: # \(practica:([\w-]+)\)\n)(.*?)(\[//\]: # \(/practica\))", re.S)


def bloque(nombre: str) -> str:
    d = PRACTICAS / nombre
    codigo = (d / "main.py").read_text(encoding="utf8").rstrip()
    salida = (d / "salida.txt").read_text(encoding="utf8").rstrip()
    return f"\n```python\n{codigo}\n```\n\nSalida:\n\n```text\n{salida}\n```\n\n"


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
