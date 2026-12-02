#!/usr/bin/env python3
"""Pasa el avance de un usuario a otro sobre una COPIA de la base de la consola.

    scripts/pasar_avance.py COPIA.db ORIGEN DESTINO SALIDA.db [--admin]

No modifica COPIA.db: escribe SALIDA.db. Si un registro existe en los dos, se conserva el más antiguo; una lectura
queda completada si lo estaba en cualquiera de los dos. Con --admin, DESTINO pasa a administrador.
"""
import argparse
import os
import sqlite3
import sys


def pasar(copia: str, origen: str, destino: str, salida: str, admin: bool = False) -> dict:
    if os.path.exists(salida):
        raise ValueError(f"Ya existe {salida}.")
    if origen == destino:
        raise ValueError("El origen y el destino son el mismo usuario.")
    e = sqlite3.connect(f"file:{copia}?mode=ro", uri=True)
    os.close(os.open(salida, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    c = sqlite3.connect(salida)
    try:
        e.backup(c)
        c.execute("pragma journal_mode=delete")
        with c:
            recuentos = _pasar(c, origen, destino, admin)
        if c.execute("pragma integrity_check").fetchone()[0] != "ok" or c.execute("pragma foreign_key_check").fetchall():
            raise ValueError("El resultado no supera la comprobación.")
    except BaseException:
        c.close()
        os.unlink(salida)
        raise
    finally:
        e.close()
    c.close()
    return recuentos


def _pasar(c: sqlite3.Connection, origen: str, destino: str, admin: bool) -> dict:
    ids = dict(c.execute("select username, id from usuario where username in (?, ?)", (origen, destino)))
    for u in (origen, destino):
        if u not in ids:
            raise ValueError(f"No existe el usuario {u}.")
    o, d = ids[origen], ids[destino]

    def total(tabla, usuario):
        return c.execute(f"select count(*) from {tabla} where usuario_id = ?", (usuario,)).fetchone()[0]

    # tabla → (columnas que la hacen única por usuario, fecha para decidir cuál se conserva)
    unicas = {"matricula": (("curso",), "creado"), "progreso_lectura": (("curso", "modulo", "seccion"), "actualizado"),
              "consulta": (("curso", "pregunta_id"), "creada")}
    resultado = {}
    for tabla, (clave, fecha) in unicas.items():
        antes = total(tabla, o) + total(tabla, d)
        iguales = " and ".join(f"a.{k} = b.{k}" for k in clave)
        repetidos = c.execute(
            f"select a.id, b.id, a.{fecha} <= b.{fecha} from {tabla} a join {tabla} b on {iguales} "
            "where a.usuario_id = ? and b.usuario_id = ?", (o, d)).fetchall()
        for a, b, gana_a in repetidos:
            queda, sobra = (a, b) if gana_a else (b, a)
            if tabla == "progreso_lectura":
                c.execute("update progreso_lectura set completada = max(completada, "
                          "(select completada from progreso_lectura where id = ?)) where id = ?", (sobra, queda))
            if tabla == "consulta":  # los mensajes se conservan en la conversación que queda
                c.execute("update consulta_mensaje set consulta_id = ? where consulta_id = ?", (queda, sobra))
            c.execute(f"delete from {tabla} where id = ?", (sobra,))
        c.execute(f"update {tabla} set usuario_id = ? where usuario_id = ?", (d, o))
        resultado[tabla] = (antes, total(tabla, d), len(repetidos))
        if total(tabla, o) or total(tabla, d) != antes - len(repetidos):
            raise ValueError(f"Los recuentos de {tabla} no cuadran.")
    antes = total("intento", o) + total("intento", d)
    c.execute("update intento set usuario_id = ? where usuario_id = ?", (d, o))
    resultado["intento"] = (antes, total("intento", d), 0)
    if admin:
        c.execute("update usuario set rol = 'admin' where id = ?", (d,))
    return resultado


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for a in ("copia", "origen", "destino", "salida"):
        p.add_argument(a)
    p.add_argument("--admin", action="store_true")
    a = p.parse_args()
    try:
        for tabla, (antes, despues, repetidos) in pasar(a.copia, a.origen, a.destino, a.salida, a.admin).items():
            print(f"{tabla}: {antes} antes, {despues} en {a.destino} ({repetidos} repetidos)")
    except (ValueError, sqlite3.Error) as e:
        sys.exit(str(e))
