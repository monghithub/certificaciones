"""Entrada con el correo que identifica el proxy de autenticación (ACCESO_CABECERA_EMAIL)."""
import pytest
from conftest import crear_usuario, entrar
from fastapi.testclient import TestClient

from app.models import Usuario

CAB = {"X-Auth-Request-Email": "Ana@Example.com"}


@pytest.fixture
def app_cab(curso, tmp_path):
    from app.config import Settings
    from app.main import create_app

    s = Settings(secret_key="k" * 40, database_url=f"sqlite:///{tmp_path}/c.db", courses_dir=curso / "cursos",
                 schemas_dir=curso / "schemas", acceso_cabecera_email="X-Auth-Request-Email")
    return create_app(s)


def _correo(app, username, correo, **cambios):
    with app.state.sesiones() as db:
        u = db.query(Usuario).filter_by(username=username).one()
        u.email = correo
        for k, v in cambios.items():
            setattr(u, k, v)
        db.commit()


def _csrf(html):
    return html.split('name="csrf" value="')[1].split('"')[0]


def test_entra_con_el_correo_del_proxy(app_cab):
    crear_usuario(app_cab, debe_cambiar=True)  # no se le obliga a cambiar una contraseña que no usa
    _correo(app_cab, "ana", "ana@example.com")
    c = TestClient(app_cab, headers=CAB)
    r = c.get("/", follow_redirects=False)
    assert r.status_code == 200 and "Identificado con tu correo" in r.text


def test_correo_desconocido_o_desactivado(app_cab):
    crear_usuario(app_cab)
    c = TestClient(app_cab, headers={"X-Auth-Request-Email": "otro@example.com"})
    assert c.get("/", follow_redirects=False).headers["location"] == "/login"
    _correo(app_cab, "ana", "ana@example.com", activo=False)
    c = TestClient(app_cab, headers=CAB)
    assert c.get("/", follow_redirects=False).headers["location"] == "/login"


def test_sin_variable_se_ignora_la_cabecera(app):
    crear_usuario(app)
    _correo(app, "ana", "ana@example.com")
    c = TestClient(app, headers=CAB)
    assert c.get("/", follow_redirects=False).headers["location"] == "/login"


def test_salir_suspende_y_se_puede_volver(app_cab):
    crear_usuario(app_cab)
    _correo(app_cab, "ana", "ana@example.com")
    c = TestClient(app_cab, headers=CAB)
    token = _csrf(c.get("/").text)
    c.post("/logout", data={"csrf": token})
    assert c.get("/", follow_redirects=False).headers["location"] == "/login"
    pagina = c.get("/login").text
    assert 'action="/login/cabecera"' in pagina
    r = c.post("/login/cabecera", data={"csrf": _csrf(pagina)}, follow_redirects=False)
    assert r.headers["location"] == "/" and c.get("/", follow_redirects=False).status_code == 200


def test_la_sesion_con_contrasena_tiene_prioridad(app_cab):
    crear_usuario(app_cab)
    crear_usuario(app_cab, "luis")
    _correo(app_cab, "luis", "ana@example.com")
    c = entrar(app_cab)  # ana, con contraseña
    c.headers.update(CAB)
    assert "Identificado con tu correo" not in c.get("/").text


def test_correo_en_la_administracion(app):
    crear_usuario(app, "jefa", rol="admin")
    crear_usuario(app)
    c = entrar(app, "jefa")
    with app.state.sesiones() as db:
        uid = db.query(Usuario).filter_by(username="ana").one().id
        jefa = db.query(Usuario).filter_by(username="jefa").one().id
    token = _csrf(c.get("/admin/usuarios").text)
    datos = {"csrf": token, "nombre": "Ana", "rol": "estudiante", "activo": "1"}
    c.post(f"/admin/usuarios/{uid}/editar", data={**datos, "email": " Ana@Example.com "})
    with app.state.sesiones() as db:
        assert db.get(Usuario, uid).email == "ana@example.com"
    r = c.post(f"/admin/usuarios/{jefa}/editar", data={**datos, "rol": "admin", "email": "ana@example.com"})
    assert "ya lo tiene otro usuario" in r.text
    assert "no es válido" in c.post(f"/admin/usuarios/{jefa}/editar", data={**datos, "rol": "admin", "email": "mal"}).text
    c.post(f"/admin/usuarios/{uid}/editar", data={**datos, "email": ""})
    with app.state.sesiones() as db:
        assert db.get(Usuario, uid).email is None
    r = c.post("/admin/usuarios/nuevo", data={"csrf": token, "username": "eva", "nombre": "Eva", "rol": "estudiante",
                                              "password": "una-clave-larga-1", "email": "eva@example.com"})
    with app.state.sesiones() as db:
        assert db.query(Usuario).filter_by(username="eva").one().email == "eva@example.com"


def test_configuracion_desde_el_entorno():
    from app.config import Settings

    s = Settings.desde_entorno({"SECRET_KEY": "k" * 40, "ACCESO_CABECERA_EMAIL": " X-Auth-Request-Email "})
    assert s.acceso_cabecera_email == "X-Auth-Request-Email"
    assert Settings.desde_entorno({"SECRET_KEY": "k" * 40}).acceso_cabecera_email is None
