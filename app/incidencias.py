"""Incidencias que comunican los usuarios: alta, consulta y cierre, y la orden para revisarlas desde un terminal.

    python -m app.incidencias listar [--estado abierta|en_curso|resuelta|descartada|todas] [--curso SLUG] [--json]
    python -m app.incidencias ver ID [--json]
    python -m app.incidencias tomar ID                 # pasa a «En revisión»
    python -m app.incidencias resolver ID --nota TEXTO # la nota la ve quien la comunicó
    python -m app.incidencias descartar ID --nota TEXTO
    python -m app.incidencias reabrir ID

Una sesión de Claude la usa en atlas (ver `.claude/skills/incidencias/SKILL.md`):
`ssh atlas-deploy 'cd ~/apps/curso && docker compose exec -T consola python -m app.incidencias listar --json'`.
"""
import argparse
import json
import re
import sys
from datetime import timedelta
from pathlib import Path

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from .models import ESTADOS_INCIDENCIA, TIPOS_INCIDENCIA, Incidencia, Usuario, ahora

MAX_TEXTO = 2000
MAX_CITA = 500
MAX_DIA = 20  # incidencias por usuario en las últimas 24 h
_RUTA_CURSO = re.compile(r"^/c/([a-z0-9-]+)(?:/|$)")
_RUTA_SECCION = re.compile(r"^/c/[a-z0-9-]+/modulo/([^/?#]+)/([^/?#]+)")


def url_segura(url: str) -> str | None:
    """Ruta interna de la consola (con su consulta y su ancla), o None si no lo es."""
    url = (url or "").strip()[:500]
    if not url.startswith("/") or url.startswith("//") or "\\" in url or any(ord(ch) < 32 for ch in url):
        return None
    return url


def limite_superado(db: Session, usuario: Usuario) -> bool:
    desde = ahora() - timedelta(days=1)
    n = db.scalar(select(func.count()).select_from(Incidencia)
                  .where(Incidencia.usuario_id == usuario.id, Incidencia.creada >= desde))
    return n >= MAX_DIA


def crear(db: Session, catalogo, usuario: Usuario, url: str, titulo: str, tipo: str, texto: str, cita: str = "",
          pregunta_id: str = "") -> Incidencia:
    """Guarda la incidencia. `url` ya validada; el curso se deduce de ella si existe en el catálogo."""
    m = _RUTA_CURSO.match(url)
    curso = m.group(1) if m and catalogo.get(m.group(1)) else None
    pid = (pregunta_id or "").strip()[:64] or None
    if pid and not (curso and pid in catalogo.get(curso).preguntas):
        pid = None
    inc = Incidencia(usuario_id=usuario.id, curso=curso, url=url, titulo=(titulo or "").strip()[:200],
                     pregunta_id=pid, tipo=tipo if tipo in TIPOS_INCIDENCIA else "otro", texto=texto.strip()[:MAX_TEXTO],
                     cita=(cita or "").strip()[:MAX_CITA] or None, estado="abierta")
    db.add(inc)
    db.commit()
    return inc


def cambiar_estado(db: Session, inc: Incidencia, estado: str, nota: str | None = None) -> None:
    if estado not in ESTADOS_INCIDENCIA:
        raise ValueError(f"Estado no válido: {estado}")
    inc.estado = estado
    if nota is not None:
        inc.nota = nota.strip()[:MAX_TEXTO] or None
    inc.actualizada = ahora()
    db.commit()


def ficheros(catalogo, inc: Incidencia) -> list[str]:
    """Ficheros del repositorio donde está, probablemente, lo que se comunica (rutas relativas a la raíz)."""
    c = catalogo.get(inc.curso) if inc.curso else None
    if not c:
        return []
    raiz_cursos = c.raiz.parent

    def rel(p: Path) -> str:
        try:
            return "cursos/" + p.relative_to(raiz_cursos).as_posix()
        except ValueError:
            return p.as_posix()

    salida = []
    m = _RUTA_SECCION.match(inc.url)
    if m and (mod := c.modulos.get(m.group(1))):
        sec = next((s for s in mod.secciones if s.id == m.group(2)), None)
        if sec:
            salida.append(rel(sec.ruta))
    p = c.preguntas.get(inc.pregunta_id) if inc.pregunta_id else None
    if p:
        nombre = {"repaso": "repaso.yaml", "libros": "libros.yaml"}.get(p.get("banco"), "preguntas.yaml")
        salida.append(rel(c.raiz / "modulos" / p["modulo"] / nombre))
    return salida


def biblioteca(catalogo, inc: Incidencia) -> str | None:
    """Si el módulo se importó de la biblioteca de conocimiento, el tema de origen (`temas/<slug>`): allí se corrige."""
    c = catalogo.get(inc.curso) if inc.curso else None
    if not c:
        return None
    m = _RUTA_SECCION.match(inc.url)
    if m:
        modulo = m.group(1)
    else:
        modulo = (c.preguntas.get(inc.pregunta_id) or {}).get("modulo") if inc.pregunta_id else None
    if modulo and (c.raiz / "modulos" / modulo / "tema.yaml").is_file():
        return "temas/" + modulo.split("-", 1)[1] + (f"/lecciones/{m.group(2)}" if m else "")
    return None


def como_dict(inc: Incidencia, autor: str | None, catalogo=None) -> dict:
    d = {"id": inc.id, "estado": inc.estado, "tipo": inc.tipo, "curso": inc.curso, "url": inc.url, "titulo": inc.titulo,
         "pregunta": inc.pregunta_id, "texto": inc.texto, "cita": inc.cita, "nota": inc.nota, "usuario": autor,
         "creada": inc.creada.isoformat(timespec="seconds"), "actualizada": inc.actualizada.isoformat(timespec="seconds")}
    if catalogo is not None:
        d["ficheros"] = ficheros(catalogo, inc)
        d["biblioteca"] = biblioteca(catalogo, inc)
    return d


# ---------------------------------------------------------------- orden de terminal

def _consultar(db: Session, estado: str, curso: str | None):
    q = select(Incidencia, Usuario.username).outerjoin(Usuario, Incidencia.usuario_id == Usuario.id)
    if estado != "todas":
        q = q.where(Incidencia.estado == estado)
    if curso:
        q = q.where(Incidencia.curso == curso)
    return db.execute(q.order_by(Incidencia.creada, Incidencia.id)).all()


def _texto(d: dict) -> str:
    lineas = [f"#{d['id']} [{ESTADOS_INCIDENCIA.get(d['estado'], d['estado'])}] {TIPOS_INCIDENCIA.get(d['tipo'], d['tipo'])}"
              f" · {d['usuario'] or '(usuario borrado)'} · {d['creada']} UTC",
              f"  Página: {d['titulo'] or '(sin título)'} — {d['url']}"]
    if d.get("pregunta"):
        lineas.append(f"  Pregunta: {d['pregunta']}")
    for f in d.get("ficheros") or []:
        lineas.append(f"  Fichero: {f}")
    if d.get("biblioteca"):
        lineas.append(f"  Origen en la biblioteca: {d['biblioteca']} (corregir allí y reimportar)")
    if d.get("cita"):
        lineas.append("  Cita: «" + d["cita"].replace("\n", " ") + "»")
    lineas.append("  Texto: " + d["texto"].replace("\n", "\n         "))
    if d.get("nota"):
        lineas.append("  Nota: " + d["nota"].replace("\n", "\n        "))
    return "\n".join(lineas)


def main(argv=None) -> int:
    from .catalogo import Catalogo
    from .config import Settings
    from .db import crear_motor, crear_sesionmaker
    from .migraciones import migrar

    ap = argparse.ArgumentParser(prog="python -m app.incidencias", description="Revisar las incidencias de los usuarios.")
    sub = ap.add_subparsers(dest="orden", required=True)
    ls = sub.add_parser("listar")
    ls.add_argument("--estado", default="abierta", choices=[*ESTADOS_INCIDENCIA, "todas"])
    ls.add_argument("--curso")
    ls.add_argument("--json", action="store_true")
    ver = sub.add_parser("ver")
    ver.add_argument("id", type=int)
    ver.add_argument("--json", action="store_true")
    for nombre in ("tomar", "reabrir"):
        sub.add_parser(nombre).add_argument("id", type=int)
    for nombre in ("resolver", "descartar"):
        p = sub.add_parser(nombre)
        p.add_argument("id", type=int)
        p.add_argument("--nota", required=True, help="Qué se ha hecho (o por qué no procede); la ve quien la comunicó")
    a = ap.parse_args(argv)

    s = Settings.desde_entorno()
    motor = crear_motor(s.database_url)
    migrar(motor)
    catalogo = Catalogo(s.courses_dir, s.schemas_dir)
    with crear_sesionmaker(motor)() as db:
        if a.orden == "listar":
            filas = [como_dict(i, u, catalogo) for i, u in _consultar(db, a.estado, a.curso)]
            if a.json:
                print(json.dumps(filas, ensure_ascii=False, indent=1))
            else:
                print("\n\n".join(_texto(d) for d in filas) if filas else "No hay incidencias.")
            return 0
        inc = db.get(Incidencia, a.id)
        if not inc:
            print(f"No existe la incidencia #{a.id}.", file=sys.stderr)
            return 1
        if a.orden != "ver":
            estado = {"tomar": "en_curso", "reabrir": "abierta", "resolver": "resuelta", "descartar": "descartada"}[a.orden]
            cambiar_estado(db, inc, estado, getattr(a, "nota", None))
        autor = db.get(Usuario, inc.usuario_id).username if inc.usuario_id else None
        d = como_dict(inc, autor, catalogo)
        print(json.dumps(d, ensure_ascii=False, indent=1) if getattr(a, "json", False) else _texto(d))
    return 0


if __name__ == "__main__":
    sys.exit(main())
