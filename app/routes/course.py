import json

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import FileResponse, RedirectResponse
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from curso.autores import ruta_foto

from .. import stats
from ..content import Contenido
from ..deps import get_db, requiere_curso, requiere_usuario, verificar_csrf
from ..models import ProgresoLectura, Usuario, ahora
from ..web import render

router = APIRouter(prefix="/c/{curso}", dependencies=[Depends(verificar_csrf)])


@router.get("/")
def indice(request: Request, c: Contenido = Depends(requiere_curso), usuario: Usuario = Depends(requiere_usuario),
           db: Session = Depends(get_db)):
    return render(request, "indice.html", progreso=stats.progreso_modulos(db, usuario.id, c), hoy=stats.para_hoy(db, usuario.id, c)[0],
                  continuar=stats.ultima_posicion(db, usuario.id, request.app.state.catalogo, c.manifiesto.slug))


def _seccion(c: Contenido, modulo: str, seccion: str):
    r = c.seccion(modulo, seccion)
    if r is None:
        raise HTTPException(404, "Sección no encontrada")
    return c.modulos[modulo], next(s for s in c.modulos[modulo].secciones if s.id == seccion), r[0], r[1], r[2]


def datos_json(datos: dict) -> str:
    """JSON apto para incrustar en un <script type="application/json">: el < se escapa para no cerrar la etiqueta."""
    return json.dumps(datos, ensure_ascii=False).replace("<", "\\u003c").replace("&", "\\u0026")


def _fila(db: Session, uid: int, curso: str, modulo: str, seccion: str) -> ProgresoLectura:
    """Fila de progreso de la sección, creada si no existe. Si otra petición simultánea la crea antes, se usa esa."""
    def buscar():
        return db.execute(select(ProgresoLectura).where(
            ProgresoLectura.usuario_id == uid, ProgresoLectura.curso == curso, ProgresoLectura.modulo == modulo,
            ProgresoLectura.seccion == seccion)).scalar_one_or_none()

    fila = buscar()
    if not fila:
        try:
            with db.begin_nested():
                fila = ProgresoLectura(usuario_id=uid, curso=curso, modulo=modulo, seccion=seccion, completada=False)
                db.add(fila)
        except IntegrityError:
            fila = buscar()
    return fila


@router.get("/modulo/{modulo}/{seccion}")
def leer(modulo: str, seccion: str, request: Request, c: Contenido = Depends(requiere_curso),
         usuario: Usuario = Depends(requiere_usuario), db: Session = Depends(get_db)):
    mod, sec, html, ids, diagramas = _seccion(c, modulo, seccion)
    fila = _fila(db, usuario.id, c.manifiesto.slug, modulo, seccion)
    fila.actualizado = ahora()
    db.commit()
    datos = c.datos_pagina(ids, diagramas, modulo)
    if autores := c.autores_de(modulo, seccion):
        datos["autores"] = autores
    return render(request, "seccion.html", mod=mod, sec=sec, html=html, completada=fila.completada,
                  datos_conceptos=datos_json(datos))


@router.post("/modulo/{modulo}/{seccion}/completar")
def completar(modulo: str, seccion: str, c: Contenido = Depends(requiere_curso),
              usuario: Usuario = Depends(requiere_usuario), db: Session = Depends(get_db)):
    _seccion(c, modulo, seccion)
    fila = _fila(db, usuario.id, c.manifiesto.slug, modulo, seccion)
    fila.completada = not fila.completada
    fila.actualizado = ahora()
    db.commit()
    return RedirectResponse(f"/c/{c.manifiesto.slug}/modulo/{modulo}/{seccion}", 303)


@router.get("/autores/{fichero}")
def foto_autor(fichero: str, c: Contenido = Depends(requiere_curso)):
    """Foto de un autor. Solo nombres de fichero válidos y dentro de la carpeta autores/ del curso."""
    ruta = ruta_foto(c.raiz, fichero)
    if ruta is None:
        raise HTTPException(404, "Foto no encontrada")
    return FileResponse(ruta)


@router.get("/mapa")
def mapa(request: Request, c: Contenido = Depends(requiere_curso)):
    grupos = c.mapa_servicios()
    if not grupos:
        raise HTTPException(404, "Este curso no tiene mapa de servicios")
    pagina = c.pagina("mapa-servicios.md")
    html, ids, diagramas = pagina if pagina else ("", set(), {})
    ids = set(ids) | {s["entrada"].id for g in grupos for s in g["servicios"]}
    return render(request, "mapa.html", grupos=grupos, html=html, total=sum(len(g["servicios"]) for g in grupos),
                  iconos=any(s["entrada"].icono for g in grupos for s in g["servicios"]),
                  datos_conceptos=datos_json(c.datos_pagina(ids, diagramas)))


@router.get("/guia")
def guia(request: Request, c: Contenido = Depends(requiere_curso)):
    pagina = c.guia()
    if not pagina:
        raise HTTPException(404, "Este curso no tiene guía de estudio")
    html, ids, diagramas = pagina
    return render(request, "guia.html", html=html, datos_conceptos=datos_json(c.datos_pagina(ids, diagramas)))


@router.get("/buscar")
def buscar(request: Request, q: str = "", c: Contenido = Depends(requiere_curso), usuario: Usuario = Depends(requiere_usuario)):
    from ..busqueda import MAX_CONSULTA, buscar as buscar_en

    q = q.strip()[:MAX_CONSULTA]
    entradas, apartados = buscar_en(c, q)
    return render(request, "buscar.html", q=q, entradas=entradas, apartados=apartados,
                  datos_conceptos=datos_json(c.datos_pagina([e.id for e in entradas])))


@router.get("/glosario")
def glosario(request: Request, c: Contenido = Depends(requiere_curso)):
    entradas = list(c.glosario) if c.glosario else []
    return render(request, "glosario.html", entradas=entradas, hay_glosario=c.glosario is not None,
                  datos_conceptos=datos_json(c.datos_pagina([e.id for e in entradas])))
