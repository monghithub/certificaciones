"""Dependencias de FastAPI: sesión de BD, usuario actual, roles y CSRF."""
import logging

from fastapi import Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from .content import Contenido
from .models import Matricula, Usuario, ahora
from .security import csrf_valido

log = logging.getLogger("app")


class CSRFInvalido(HTTPException):
    """El token del formulario no coincide con el de la sesión (formulario caducado, sesión expirada u otra pestaña)."""

    def __init__(self):
        super().__init__(403, "Token CSRF inválido")


class Redireccion(Exception):
    def __init__(self, url: str):
        self.url = url


def get_db(request: Request):
    with request.app.state.sesiones() as db:
        yield db


def usuario_acceso_libre(request: Request, db: Session) -> Usuario | None:
    """Usuario fijo del modo de acceso libre (ACCESO_LIBRE_USUARIO), si está configurado, existe y está activo."""
    nombre = request.app.state.settings.acceso_libre_usuario
    if not nombre:
        return None
    usuario = db.execute(select(Usuario).where(Usuario.username == nombre)).scalar_one_or_none()
    if not usuario or not usuario.activo:
        log.warning("ACCESO_LIBRE_USUARIO=%s no existe o está desactivado: se exige login", nombre)
        return None
    return usuario


def abrir_sesion(request: Request, usuario: Usuario, origen: str | None = None):
    """Sesión nueva para el usuario: conserva solo el token CSRF y guarda su versión de sesión y cómo entró."""
    csrf = request.session.get("csrf")
    request.session.clear()
    request.session["uid"] = usuario.id
    request.session["sv"] = usuario.sesion_version or 0
    if origen:
        request.session["origen"] = origen
    if csrf:
        request.session["csrf"] = csrf


def correo_cabecera(request: Request) -> str | None:
    """Correo que pone el proxy de autenticación, si ACCESO_CABECERA_EMAIL está configurada."""
    cabecera = request.app.state.settings.acceso_cabecera_email
    correo = (request.headers.get(cabecera) or "").strip().lower() if cabecera else ""
    return correo or None


def usuario_por_cabecera(request: Request, db: Session, respetar_pausa: bool = True) -> Usuario | None:
    """Usuario activo vinculado al correo del proxy. Tras «Salir» no se usa hasta que se pida (`sin_cabecera`)."""
    if respetar_pausa and request.session.get("sin_cabecera"):
        return None
    correo = correo_cabecera(request)
    if not correo:
        return None
    usuario = db.execute(select(Usuario).where(Usuario.email == correo)).scalar_one_or_none()
    return usuario if usuario and usuario.activo else None


def usuario_sin_forzar(request: Request, db: Session = Depends(get_db)) -> Usuario:
    uid = request.session.get("uid")
    usuario = db.get(Usuario, uid) if uid else None
    # Una cookie de antes del último cambio de contraseña ya no vale (aunque esté firmada y sin caducar).
    if usuario and request.session.get("sv") != (usuario.sesion_version or 0):
        usuario = None
    if (not usuario or not usuario.activo) and (por_correo := usuario_por_cabecera(request, db)):
        abrir_sesion(request, por_correo, origen="cabecera")
        por_correo.ultimo_acceso = ahora()
        db.commit()
        usuario = por_correo
    if not usuario or not usuario.activo:
        libre = usuario_acceso_libre(request, db)
        if not libre:
            request.session.clear()
            raise Redireccion("/login")
        # Acceso libre: se abre la sesión al vuelo (misma cookie firmada; el token CSRF se conserva).
        abrir_sesion(request, libre)
        libre.ultimo_acceso = ahora()
        db.commit()
        usuario = libre
    request.state.user = usuario
    return usuario


def requiere_usuario(request: Request, usuario: Usuario = Depends(usuario_sin_forzar)) -> Usuario:
    # Quien entra con el correo del proxy no usa la contraseña: no se le obliga a cambiarla.
    if usuario.debe_cambiar_password and request.session.get("origen") != "cabecera":
        raise Redireccion("/cuenta/password")
    return usuario


def requiere_admin(usuario: Usuario = Depends(requiere_usuario)) -> Usuario:
    if usuario.rol != "admin":
        raise HTTPException(403, "Acceso restringido a administradores")
    return usuario


async def verificar_csrf(request: Request):
    if request.method in ("GET", "HEAD", "OPTIONS"):
        return
    recibido = request.headers.get("x-csrf-token")
    if not recibido:
        recibido = (await request.form()).get("csrf")
    if not csrf_valido(request.session, recibido):
        raise CSRFInvalido()


def cursos_accesibles(request: Request, db: Session, usuario: Usuario) -> list[Contenido]:
    """Cursos del catálogo a los que el usuario tiene acceso: todos para el admin, los matriculados para el resto."""
    catalogo = request.app.state.catalogo
    if usuario.rol == "admin":
        return list(catalogo)
    slugs = set(db.execute(select(Matricula.curso).where(Matricula.usuario_id == usuario.id)).scalars())
    return [c for c in catalogo if c.manifiesto.slug in slugs]


def requiere_curso(curso: str, request: Request, usuario: Usuario = Depends(requiere_usuario),
                   db: Session = Depends(get_db)) -> Contenido:
    """Resuelve el curso de la URL. 404 si no existe o el usuario no tiene acceso (no se revela su existencia)."""
    contenido = request.app.state.catalogo.get(curso)
    if not contenido or contenido not in cursos_accesibles(request, db, usuario):
        raise HTTPException(404, "Curso no encontrado")
    request.state.curso = contenido
    return contenido
