"""Incidencias: el botón 🚩 de la cabecera, «Mis incidencias» y su revisión en la administración."""
from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from .. import incidencias as inc_mod
from ..deps import get_db, requiere_admin, requiere_usuario, verificar_csrf
from ..models import ESTADOS_INCIDENCIA, TIPOS_INCIDENCIA, Incidencia, Usuario
from ..web import flash, render

router = APIRouter(prefix="/incidencias", dependencies=[Depends(verificar_csrf)])
admin = APIRouter(prefix="/admin/incidencias", dependencies=[Depends(verificar_csrf), Depends(requiere_admin)])


@router.get("/nueva")
def nueva(request: Request, url: str = "/", pregunta: str = "", usuario: Usuario = Depends(requiere_usuario)):
    """Formulario a página completa (sin JavaScript; con él, el mismo formulario se abre en un modal)."""
    return render(request, "incidencia_nueva.html", url_origen=inc_mod.url_segura(url) or "/", pregunta=pregunta[:64],
                  tipos=TIPOS_INCIDENCIA)


@router.post("")
def crear(request: Request, url: str = Form("/"), titulo: str = Form(""), tipo: str = Form("otro"),
          descripcion: str = Form(""), cita: str = Form(""), pregunta: str = Form(""),
          usuario: Usuario = Depends(requiere_usuario), db: Session = Depends(get_db)):
    destino = inc_mod.url_segura(url) or "/"
    if not descripcion.strip():
        flash(request, "Cuenta qué está mal para poder corregirlo.", "mal")
        return RedirectResponse(destino, 303)
    if inc_mod.limite_superado(db, usuario):
        flash(request, f"Has comunicado {inc_mod.MAX_DIA} incidencias en las últimas 24 horas: prueba más tarde.", "aviso")
        return RedirectResponse(destino, 303)
    inc = inc_mod.crear(db, request.app.state.catalogo, usuario, destino, titulo, tipo, descripcion, cita, pregunta)
    flash(request, f"Gracias: incidencia #{inc.id} apuntada. Puedes seguirla en «Mis incidencias».", "ok")
    return RedirectResponse(destino, 303)


@router.get("")
def mias(request: Request, usuario: Usuario = Depends(requiere_usuario), db: Session = Depends(get_db)):
    filas = db.execute(select(Incidencia).where(Incidencia.usuario_id == usuario.id)
                       .order_by(Incidencia.creada.desc(), Incidencia.id.desc())).scalars().all()
    return render(request, "incidencias.html", filas=filas, tipos=TIPOS_INCIDENCIA, estados=ESTADOS_INCIDENCIA)


@admin.get("")
def revisar(request: Request, estado: str = "abierta", curso: str = "", db: Session = Depends(get_db)):
    q = select(Incidencia, Usuario.username).outerjoin(Usuario, Incidencia.usuario_id == Usuario.id)
    if estado in ESTADOS_INCIDENCIA:
        q = q.where(Incidencia.estado == estado)
    if curso:
        q = q.where(Incidencia.curso == curso)
    filas = db.execute(q.order_by(Incidencia.creada.desc(), Incidencia.id.desc())).all()
    cursos = sorted(c for c in db.execute(select(Incidencia.curso).distinct()).scalars() if c)
    return render(request, "admin_incidencias.html", filas=filas, cursos=cursos, tipos=TIPOS_INCIDENCIA,
                  estados=ESTADOS_INCIDENCIA, filtro={"estado": estado if estado in ESTADOS_INCIDENCIA else "", "curso": curso})


@admin.get("/{iid}")
def revisar_una(iid: int, request: Request, db: Session = Depends(get_db)):
    inc = db.get(Incidencia, iid)
    if not inc:
        raise HTTPException(404, "Incidencia no encontrada")
    autor = db.get(Usuario, inc.usuario_id) if inc.usuario_id else None
    catalogo = request.app.state.catalogo
    return render(request, "admin_incidencia.html", inc=inc, autor=autor, tipos=TIPOS_INCIDENCIA, estados=ESTADOS_INCIDENCIA,
                  ficheros=inc_mod.ficheros(catalogo, inc), biblioteca=inc_mod.biblioteca(catalogo, inc))


@admin.post("/{iid}")
def cambiar(iid: int, request: Request, estado: str = Form(...), nota: str = Form(""), db: Session = Depends(get_db)):
    inc = db.get(Incidencia, iid)
    if not inc:
        raise HTTPException(404, "Incidencia no encontrada")
    if estado not in ESTADOS_INCIDENCIA:
        raise HTTPException(400, "Estado no válido")
    inc_mod.cambiar_estado(db, inc, estado, nota)
    flash(request, f"Incidencia #{inc.id}: {ESTADOS_INCIDENCIA[estado].lower()}.", "ok")
    return RedirectResponse(f"/admin/incidencias/{inc.id}", 303)
