"""Plantillas Jinja2 y utilidades de render."""
import hashlib
from pathlib import Path

from fastapi import Request
from fastapi.templating import Jinja2Templates

from curso.correccion import solucion

from .security import token_csrf
from .models import TIPOS_INCIDENCIA

plantillas = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))
ESTATICOS = Path(__file__).parent / "static"


def static(nombre: str) -> str:
    """URL de un fichero estático con su versión (fecha y tamaño): al cambiar el fichero cambia la URL y el navegador no usa copias viejas."""
    st = (ESTATICOS / nombre).stat()
    v = hashlib.md5(f"{st.st_mtime_ns}-{st.st_size}".encode()).hexdigest()[:10]
    return f"/static/{nombre}?v={v}"


def legible(p: dict, valor) -> list[str]:
    """Convierte una respuesta o una solución (ids) en líneas legibles con el texto de cada opción."""
    if not p or not valor:
        return []
    texto = {o["id"]: o["texto"] for o in p.get("opciones") or []}
    opcion = lambda i: f"{i}) {texto[i]}" if i in texto else str(i)  # noqa: E731
    if p.get("tipo") == "ordering":
        return [f"{k}.º {opcion(i)}" for k, i in enumerate(valor, 1)]
    if p.get("tipo") == "matching":
        izq = {x["id"]: x["texto"] for x in p.get("prompts") or []}
        return [f"{pid}. {izq.get(pid, '')} → {opcion(o)}" for pid, o in valor]
    if p.get("tipo") == "completar":
        return [f"Hueco {k}: {v}" for k, v in enumerate(valor, 1)]
    return [opcion(i) for i in valor]


plantillas.env.globals["static"] = static
plantillas.env.globals["legible"] = legible
plantillas.env.globals["solucion"] = solucion
plantillas.env.filters["fecha"] = lambda d: d.strftime("%d/%m/%Y %H:%M") if d else "—"


def flash(request: Request, mensaje: str, nivel: str = "info"):
    request.session.setdefault("flash", []).append([nivel, mensaje])


def consultas_activas(request: Request, usuario=None) -> bool:
    """«Preguntar a Claude»: solo con CONSULTAS_TOKEN configurado y para usuarios admin."""
    usuario = usuario if usuario is not None else getattr(request.state, "user", None)
    return bool(request.app.state.settings.consultas_token) and getattr(usuario, "rol", None) == "admin"


def render(request: Request, nombre: str, status: int = 200, **ctx):
    ctx.setdefault("user", getattr(request.state, "user", None))
    ctx.setdefault("consultas", consultas_activas(request, ctx["user"]))
    ctx["csrf"] = token_csrf(request.session)
    ctx["min_password"] = request.app.state.settings.password_min_length
    libre = request.app.state.settings.acceso_libre_usuario
    ctx["acceso_libre"] = bool(libre and ctx["user"] and ctx["user"].username == libre)
    ctx["via_cabecera"] = request.session.get("origen") == "cabecera"
    curso = getattr(request.state, "curso", None)
    ctx.setdefault("curso", curso)
    ctx.setdefault("base", f"/c/{curso.manifiesto.slug}" if curso else "")
    ctx["flash"] = request.session.pop("flash", [])
    ctx.setdefault("tipos_incidencia", TIPOS_INCIDENCIA)
    return plantillas.TemplateResponse(request, nombre, ctx, status_code=status)
