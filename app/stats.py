"""Consultas de progreso y estadísticas por usuario."""
import random
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from sqlalchemy import case, func, select
from sqlalchemy.orm import Session

from .catalogo import Catalogo
from .content import Contenido
from .models import Intento, IntentoRespuesta, Matricula, ProgresoLectura, Usuario

# func.sum sobre una columna Boolean devolvería un bool; se suma un entero explícito.
SUMA_ACIERTOS = func.sum(case((IntentoRespuesta.correcta.is_(True), 1), else_=0))
UMBRAL_DEBIL = 70
MIN_RESPUESTAS_DEBIL = 3


def progreso_modulos(db: Session, uid: int, contenido: Contenido) -> list[dict]:
    curso = contenido.manifiesto.slug
    filas = db.execute(select(ProgresoLectura).where(ProgresoLectura.usuario_id == uid, ProgresoLectura.curso == curso)).scalars().all()
    vistas = {(f.modulo, f.seccion): f for f in filas}
    resultado = []
    for mod in contenido.modulos.values():
        total = len(mod.secciones)
        hechas = sum(1 for s in mod.secciones if vistas.get((mod.id, s.id)) and vistas[(mod.id, s.id)].completada)
        abiertas = sum(1 for s in mod.secciones if (mod.id, s.id) in vistas)
        estado = "completado" if total and hechas == total else "en curso" if abiertas else "sin empezar"
        resultado.append({"modulo": mod, "total": total, "hechas": hechas, "estado": estado,
                          "completadas": {s.id for s in mod.secciones if vistas.get((mod.id, s.id)) and vistas[(mod.id, s.id)].completada}})
    return resultado


def ultima_posicion(db: Session, uid: int, catalogo: Catalogo, curso: str | None = None) -> dict | None:
    """Última sección abierta, en un curso concreto o (si curso es None) en cualquiera del catálogo."""
    q = select(ProgresoLectura).where(ProgresoLectura.usuario_id == uid).order_by(ProgresoLectura.actualizado.desc())
    if curso:
        q = q.where(ProgresoLectura.curso == curso)
    for f in db.execute(q).scalars():
        contenido = catalogo.get(f.curso)
        mod = contenido.modulos.get(f.modulo) if contenido else None
        sec = next((s for s in mod.secciones if s.id == f.seccion), None) if mod else None
        if sec:
            return {"curso": contenido, "modulo": mod, "seccion": sec, "fecha": f.actualizado}
    return None


def aciertos_por(db: Session, uid: int, curso: str) -> tuple[list[dict], list[dict]]:
    """Devuelve (por_dominio, por_tarea) con n, aciertos y porcentaje."""
    q = (select(IntentoRespuesta.dominio, IntentoRespuesta.tarea, func.count(), SUMA_ACIERTOS)
         .join(Intento).where(Intento.usuario_id == uid, Intento.curso == curso).group_by(IntentoRespuesta.dominio, IntentoRespuesta.tarea))
    tareas, dominios = [], {}
    for d, t, n, ok in db.execute(q):
        ok = int(ok or 0)
        tareas.append({"dominio": d, "tarea": t, "n": n, "ok": ok, "pct": round(100 * ok / n)})
        a = dominios.setdefault(d, {"dominio": d, "n": 0, "ok": 0})
        a["n"] += n
        a["ok"] += ok
    for a in dominios.values():
        a["pct"] = round(100 * a["ok"] / a["n"])
    return sorted(dominios.values(), key=lambda x: x["dominio"]), sorted(tareas, key=lambda x: x["tarea"])


def falladas(db: Session, uid: int, contenido: Contenido) -> list[str]:
    """Preguntas (de repaso y de examen, no del simulacro) cuya última respuesta del usuario fue incorrecta."""
    q = (select(IntentoRespuesta.pregunta_id, IntentoRespuesta.correcta).join(Intento)
         .where(Intento.usuario_id == uid, Intento.curso == contenido.manifiesto.slug).order_by(IntentoRespuesta.id))
    ultima = dict(db.execute(q).all())
    simulacro = contenido.manifiesto.simulacro
    return sorted(pid for pid, ok in ultima.items()
                  if not ok and pid in contenido.preguntas and contenido.preguntas[pid]["modulo"] != simulacro)


# Repaso espaciado (sistema de cajas de Leitner): días hasta el siguiente repaso según la caja.
INTERVALOS = {1: 1, 2: 3, 3: 7, 4: 15, 5: 30}
# Los días del repaso son los de España: las fechas se guardan en UTC y el día cambiaría a la 01:00 o las 02:00.
try:
    ZONA = ZoneInfo("Europe/Madrid")
except ZoneInfoNotFoundError:  # sin base de zonas horarias (la imagen instala tzdata): se queda en UTC
    ZONA = timezone.utc


def dia_local(ts) -> date:
    """Día en España de una fecha guardada en UTC sin zona (SQLite puede devolverla como texto)."""
    if not isinstance(ts, datetime):
        ts = datetime.fromisoformat(str(ts))
    return ts.replace(tzinfo=timezone.utc).astimezone(ZONA).date()


def hoy_local() -> date:
    return datetime.now(ZONA).date()


def calendario(db: Session, uid: int, contenido: Contenido) -> dict[str, tuple[int, date]]:
    """Caja y fecha del siguiente repaso de cada pregunta respondida (de repaso o de examen, no del simulacro).

    Un acierto sube una caja (hasta la 5) y un fallo devuelve a la 1. Solo cuenta la primera respuesta de cada pregunta y día.
    """
    cuando = func.coalesce(IntentoRespuesta.respondida, Intento.inicio)
    q = (select(IntentoRespuesta.pregunta_id, IntentoRespuesta.correcta, cuando).join(Intento)
         .where(Intento.usuario_id == uid, Intento.curso == contenido.manifiesto.slug).order_by(cuando, IntentoRespuesta.id))
    simulacro = contenido.manifiesto.simulacro
    cajas: dict[str, int] = {}
    dia: dict[str, date] = {}
    prox: dict[str, date] = {}
    for pid, ok, ts in db.execute(q).all():
        p = contenido.preguntas.get(pid)
        if not p or p["modulo"] == simulacro:
            continue
        d = dia_local(ts)
        if dia.get(pid) == d:
            continue
        dia[pid] = d
        cajas[pid] = min(cajas.get(pid, 0) + 1, 5) if ok else 1
        prox[pid] = d + timedelta(days=INTERVALOS[cajas[pid]])
    return {pid: (cajas[pid], prox[pid]) for pid in cajas}


def para_hoy(db: Session, uid: int, contenido: Contenido, hoy: date | None = None) -> tuple[list[str], date | None]:
    """Preguntas cuyo repaso toca hoy o antes (las más atrasadas primero) y, si no hay, la fecha del siguiente."""
    hoy = hoy or hoy_local()
    cal = calendario(db, uid, contenido)
    pendientes = sorted((f, pid) for pid, (_, f) in cal.items() if f <= hoy)
    siguiente = min((f for _, f in cal.values() if f > hoy), default=None)
    return [pid for _, pid in pendientes], siguiente


# Preparación por objetivo: ventana de las últimas respuestas y umbrales orientativos.
VENTANA_OBJETIVO = 10
UMBRAL_FLOJO = 70
UMBRAL_DOMINADO = 80
MIN_DOMINADO = 4


def _estado_objetivo(n: int, k: int, pct: int) -> str:
    if n == 0:
        return "sin practicar"
    if pct < UMBRAL_FLOJO:
        return "flojo"
    if pct >= UMBRAL_DOMINADO and k >= MIN_DOMINADO:
        return "dominado"
    return "en progreso"


def _practicables(contenido: Contenido) -> dict[str, list[str]]:
    """Objetivo -> preguntas de repaso y de examen (no del simulacro ni de los libros) con las que practicarlo."""
    salida: dict[str, list[str]] = {}
    for m in contenido.modulos.values():
        if m.es_simulacro:
            continue
        for pid in list(m.repaso) + list(m.preguntas):
            p = contenido.preguntas.get(pid)
            if p and p.get("objetivo"):
                salida.setdefault(p["objetivo"], []).append(pid)
    return salida


def por_objetivo(db: Session, uid: int, contenido: Contenido) -> list[dict]:
    """Estado de cada objetivo oficial del curso según las últimas respuestas del usuario (el simulacro también cuenta)."""
    if not contenido.objetivos:
        return []
    cuando = func.coalesce(IntentoRespuesta.respondida, Intento.inicio)
    q = (select(IntentoRespuesta.pregunta_id, IntentoRespuesta.correcta).join(Intento)
         .where(Intento.usuario_id == uid, Intento.curso == contenido.manifiesto.slug).order_by(cuando, IntentoRespuesta.id))
    historial: dict[str, list[bool]] = {}
    for pid, ok in db.execute(q).all():
        p = contenido.preguntas.get(pid)
        if p and p.get("objetivo") in contenido.objetivos:
            historial.setdefault(p["objetivo"], []).append(bool(ok))
    practicables = _practicables(contenido)
    filas = []
    for o, desc in contenido.objetivos.items():
        todas = historial.get(o, [])
        ultimas = todas[-VENTANA_OBJETIVO:]
        pct = _pct(sum(ultimas), len(ultimas))
        dominio = int(o.split(".")[0]) if o.split(".")[0].isdigit() else 0
        filas.append({"objetivo": o, "descripcion": desc, "dominio": dominio, "n": len(todas), "k": len(ultimas), "pct": pct,
                      "estado": _estado_objetivo(len(todas), len(ultimas), pct), "url": contenido.url_teoria(o),
                      "practicable": bool(practicables.get(o))})
    return filas


def prioridades(filas: list[dict], limite: int = 5) -> tuple[list[dict], list[dict]]:
    """Los objetivos más flojos (peor porcentaje primero) y los que no se han practicado nunca."""
    flojos = sorted((f for f in filas if f["estado"] == "flojo"), key=lambda f: (f["pct"], -f["n"]))[:limite]
    return flojos, [f for f in filas if f["estado"] == "sin practicar"]


def preguntas_objetivo(db: Session, uid: int, contenido: Contenido, objetivo: str) -> list[str] | None:
    """Preguntas para practicar un objetivo: primero las de repaso (barajadas) si está sin practicar o flojo; si no, todas
    barajadas. None si el objetivo no existe en el curso."""
    if objetivo not in contenido.objetivos:
        return None
    ids = _practicables(contenido).get(objetivo, [])
    fila = next((f for f in por_objetivo(db, uid, contenido) if f["objetivo"] == objetivo), None)
    repaso = [p for p in ids if contenido.preguntas[p]["banco"] == "repaso"]
    examen = [p for p in ids if contenido.preguntas[p]["banco"] != "repaso"]
    random.shuffle(repaso)
    random.shuffle(examen)
    if fila and fila["estado"] in ("sin practicar", "flojo"):
        return repaso + examen
    todas = repaso + examen
    random.shuffle(todas)
    return todas


def _orden_tarea(t: str) -> tuple:
    return tuple(int(x) if x.isdigit() else -1 for x in t.split("."))


def _dominio_oficial(p: dict, m) -> int | None:
    """Dominio oficial de una pregunta (del manifiesto, o 0 con tarea CP en cursos con conocimientos previos), o None.
    Robusto ante tipos inesperados: solo vale un entero (no un bool, ni una lista)."""
    d, t = p.get("dominio"), p.get("tarea")
    if type(d) is not int:
        return None
    if d in m.dominios:
        return d
    return 0 if d == 0 and t == "CP" and 0 in m.nombres_dominio else None


def _tarea_oficial(p: dict, m) -> str | None:
    """Tarea oficial de una pregunta: `N.M` de un dominio del manifiesto (aunque no sea el de la pregunta: la tarea
    pertenece a su propio dominio en las fuentes) o `CP`; None si no la tiene (p. ej., la tarea `libros`)."""
    t = p.get("tarea")
    if not isinstance(t, str):
        return None
    if t == "CP":
        return t if 0 in m.nombres_dominio else None
    prefijo, punto, resto = t.partition(".")
    return t if punto and prefijo.isdigit() and resto.isdigit() and int(prefijo) in m.dominios else None


def _pct(ok: int, n: int) -> int:
    return round(100 * ok / n) if n else 0


def desglose_intento(i: Intento, contenido: Contenido, marcar_debiles: bool = False) -> dict:
    """Aciertos de un intento por dominio y por tarea, calculados con `i.preguntas` (las sin responder cuentan como
    falladas), así que los dominios suman el total del intento, y las tareas también cuando se muestran (filas «Sin tarea
    oficial» y «Preguntas retiradas»). Grupos especiales de dominio: `otros` (sin dominio oficial, como algunas de los
    libros) y `retiradas` (ids que ya no existen en el contenido). Con `marcar_debiles`, se marcan los dominios oficiales
    cuyo porcentaje mostrado queda por debajo del global mostrado (criterio relativo: no hay cortes oficiales por dominio)."""
    m = contenido.manifiesto
    nombres = m.nombres_dominio
    acierto = {r.pregunta_id: r.correcta for r in i.respuestas}
    grupos: dict = {}
    tareas: dict = {}
    sin_responder = retiradas_sin_responder = 0
    for pid in i.preguntas:
        p = contenido.preguntas.get(pid)
        ok = int(bool(acierto.get(pid)))
        if pid not in acierto:
            if p is None:
                retiradas_sin_responder += 1
            else:
                sin_responder += 1
        if p is None:
            clave, tarea = "retiradas", "retiradas"
        else:
            d = _dominio_oficial(p, m)
            clave = "otros" if d is None else d
            tarea = _tarea_oficial(p, m) or "otras"
        for destino, k in ((grupos, clave), (tareas, tarea)):
            g = destino.setdefault(k, {"clave": k, "n": 0, "ok": 0})
            g["n"] += 1
            g["ok"] += ok
    total = len(i.preguntas)
    ok_total = sum(g["ok"] for g in grupos.values())
    pct_total = _pct(ok_total, total)
    filas = []
    for clave in sorted(k for k in grupos if isinstance(k, int)) + [k for k in ("otros", "retiradas") if k in grupos]:
        g = grupos[clave]
        if clave == 0:
            nombre = nombres[0]["nombre"]
        elif isinstance(clave, int):
            nombre = f"Dominio {clave} · {nombres[clave]['nombre']}"
        else:
            nombre = "Sin dominio oficial" if clave == "otros" else "Preguntas retiradas del contenido"
        g.update(nombre=nombre, pct=_pct(g["ok"], g["n"]), url=contenido.url_dominio(clave) if isinstance(clave, int) else None)
        g["debil"] = marcar_debiles and isinstance(clave, int) and g["pct"] < pct_total
        filas.append(g)
    oficiales = sorted((k for k in tareas if k not in ("otras", "retiradas")), key=_orden_tarea)
    filas_tarea = []
    for k in oficiales + [k for k in ("otras", "retiradas") if k in tareas] if oficiales else []:
        t = tareas[k]
        nombre = {"CP": "Conocimientos previos", "otras": "Sin tarea oficial", "retiradas": "Preguntas retiradas del contenido"}
        t.update(tarea=k, nombre=nombre.get(k, f"Tarea {k}"), pct=_pct(t["ok"], t["n"]),
                 url=contenido.url_tarea(k) if k in oficiales else None)
        filas_tarea.append(t)
    por_dominio = [g["n"] for g in filas if isinstance(g["clave"], int)]
    return {"dominios": filas, "tareas": filas_tarea, "total": total, "ok": ok_total, "pct": pct_total,
            "sin_responder": sin_responder, "retiradas": grupos.get("retiradas", {}).get("n", 0),
            "retiradas_sin_responder": retiradas_sin_responder,
            "min_por_dominio": min(por_dominio, default=0), "max_por_dominio": max(por_dominio, default=0),
            "debiles": [g for g in filas if g["debil"]]}


def puntos_debiles(tareas: list[dict]) -> list[dict]:
    debiles = [t for t in tareas if t["n"] >= MIN_RESPUESTAS_DEBIL and t["pct"] < UMBRAL_DEBIL]
    return sorted(debiles, key=lambda t: t["pct"])[:5]


def resumen_intento(i: Intento) -> dict:
    total = len(i.preguntas)
    ok = sum(1 for r in i.respuestas if r.correcta)
    return {"intento": i, "total": total, "ok": ok, "pct": round(100 * ok / total) if total else 0,
            "respondidas": len(i.respuestas), "cerrado": i.fin is not None}


def intentos(db: Session, uid: int, curso: str, limite: int = 50) -> list[dict]:
    filas = db.execute(select(Intento).where(Intento.usuario_id == uid, Intento.curso == curso).order_by(Intento.inicio.desc()).limit(limite)).scalars().all()
    return [resumen_intento(i) for i in filas]


def matriculas(db: Session, uid: int) -> list[str]:
    return list(db.execute(select(Matricula.curso).where(Matricula.usuario_id == uid).order_by(Matricula.curso)).scalars())


def resumen_usuarios(db: Session, catalogo: Catalogo) -> list[dict]:
    usuarios = db.execute(select(Usuario).order_by(Usuario.username)).scalars().all()
    n_intentos = dict(db.execute(select(Intento.usuario_id, func.count()).group_by(Intento.usuario_id)).all())
    aciertos = {u: (n, int(ok or 0)) for u, n, ok in db.execute(
        select(Intento.usuario_id, func.count(), SUMA_ACIERTOS).join(IntentoRespuesta).group_by(Intento.usuario_id))}
    cursos_de: dict[int, list[str]] = {}
    for uid, curso in db.execute(select(Matricula.usuario_id, Matricula.curso).order_by(Matricula.curso)):
        cursos_de.setdefault(uid, []).append(curso)
    resultado = []
    for u in usuarios:
        n, ok = aciertos.get(u.id, (0, 0))
        resultado.append({"usuario": u, "cursos": cursos_de.get(u.id, []), "posicion": ultima_posicion(db, u.id, catalogo),
                          "intentos": n_intentos.get(u.id, 0), "pct": round(100 * ok / n) if n else None})
    return resultado
