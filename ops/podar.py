#!/usr/bin/env python3
"""Borra copias antiguas: conserva la última de cada uno de los 30 últimos días con copia y de los 12 últimos meses
con copia. Cuenta copias que existen, no tiempo: si dejan de hacerse, no se borra ninguna.

    ops/podar.py DIRECTORIO
"""
import re
import sys
from pathlib import Path

PATRON = re.compile(r"^consola-(\d{6})(\d{2})-\d{6}\.db$")


def sobrantes(nombres: list[str], dias: int = 30, meses: int = 12) -> list[str]:
    copias = sorted((n for n in nombres if PATRON.match(n)), reverse=True)  # la más reciente primero
    por_dia: dict[str, str] = {}
    por_mes: dict[str, str] = {}
    for n in copias:
        mes, dia = PATRON.match(n).groups()
        por_dia.setdefault(mes + dia, n)
        por_mes.setdefault(mes, n)
    quedan = set(list(por_dia.values())[:dias]) | set(list(por_mes.values())[:meses])
    return [n for n in copias if n not in quedan]


if __name__ == "__main__":
    d = Path(sys.argv[1])
    for n in sobrantes([f.name for f in d.iterdir()]):
        (d / n).unlink()
        print(f"Borrada {n}")
