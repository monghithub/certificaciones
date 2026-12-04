"""Correcciones de la revisión del código de la consola (2026-12-04)."""
from datetime import date, datetime, timedelta

from conftest import crear_usuario, entrar
from fastapi.testclient import TestClient

from app.models import Intento, ProgresoLectura, Usuario, ahora
from app.security import LimitadorLogin, hashear
from app.stats import dia_local


def _csrf(c, url="/c/aif-c01/tests"):
    return c.get(url).text.split('name="csrf" value="')[1].split('"')[0]


def test_restablecer_contrasena_invalida_las_sesiones(app):
    crear_usuario(app)
    c = entrar(app)
    robada = c.cookies.get("sesion")
    with app.state.sesiones() as db:
        u = db.query(Usuario).first()
        u.password_hash, u.sesion_version = hashear("otra-clave-larga-123"), u.sesion_version + 1
        db.commit()
    otro = TestClient(app)
    otro.cookies.set("sesion", robada)
    r = otro.get("/", follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/login"


def test_cambiar_contrasena_mantiene_esta_sesion_y_cierra_las_demas(app):
    crear_usuario(app)
    a, b = entrar(app), entrar(app)
    token = a.get("/cuenta/password").text.split('name="csrf" value="')[1].split('"')[0]
    r = a.post("/cuenta/password", data={"csrf": token, "actual": "contraseña-de-prueba-1", "nueva": "nueva-clave-segura-1",
                                         "repetir": "nueva-clave-segura-1"}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"] == "/"
    assert a.get("/", follow_redirects=False).status_code == 200
    assert b.get("/", follow_redirects=False).headers.get("location") == "/login"


def test_restablecer_desde_admin_sube_la_version(app):
    crear_usuario(app, "jefa", rol="admin")
    crear_usuario(app)
    c = entrar(app, "jefa")
    with app.state.sesiones() as db:
        uid = db.query(Usuario).filter_by(username="ana").one().id
    c.post(f"/admin/usuarios/{uid}/password", data={"csrf": _csrf(c, "/admin/usuarios"), "password": "restablecida-12345"})
    with app.state.sesiones() as db:
        assert db.get(Usuario, uid).sesion_version == 1


def test_csrf_caducado_no_redirige_a_otro_dominio(app):
    crear_usuario(app)
    c = entrar(app)
    for ruta in ("//evil.example/x", "/\\evil.example/x"):
        r = c.post("/logout", data={"csrf": "malo"}, headers={"referer": f"http://testserver{ruta}"}, follow_redirects=False)
        assert r.status_code == 303 and r.headers["location"] == "/"
    r = c.post("/logout", data={"csrf": "malo"}, headers={"referer": "http://testserver/c/aif-c01/tests?x=1"},
               follow_redirects=False)
    assert r.headers["location"] == "/c/aif-c01/tests?x=1"


def test_formulario_no_valido_muestra_la_pagina_de_error(app):
    crear_usuario(app)
    c = entrar(app)
    r = c.post("/c/aif-c01/tests/iniciar", data={"csrf": _csrf(c), "modo": "mixto", "n": "abc"})
    assert r.status_code == 400 and "text/html" in r.headers["content-type"] and "Solicitud no válida" in r.text


def test_entregar_tarde_cierra_al_agotarse_el_tiempo(app):
    crear_usuario(app)
    c = entrar(app)
    token = _csrf(c)
    r = c.post("/c/aif-c01/tests/iniciar", data={"csrf": token, "modo": "simulacro"}, follow_redirects=False)
    iid = int(r.headers["location"].rsplit("/", 1)[1])
    with app.state.sesiones() as db:
        i = db.get(Intento, iid)
        i.inicio = ahora() - timedelta(seconds=i.limite_segundos + 3600)
        db.commit()
    c.post(f"/c/aif-c01/tests/{iid}/finalizar", data={"csrf": token})
    with app.state.sesiones() as db:
        i = db.get(Intento, iid)
        assert (i.fin - i.inicio).total_seconds() == i.limite_segundos


def test_fila_de_progreso_ya_creada_por_otra_peticion(app):
    from app.routes.course import _fila

    crear_usuario(app)
    with app.state.sesiones() as db:
        uid = db.query(Usuario).first().id
        db.add(ProgresoLectura(usuario_id=uid, curso="aif-c01", modulo="m", seccion="s", completada=True))
        db.commit()
    with app.state.sesiones() as db:
        # Simula la carrera: la búsqueda inicial no la ve, el INSERT choca con la restricción y se usa la existente.
        original = db.execute
        llamadas = {"n": 0}

        def execute(*a, **k):
            llamadas["n"] += 1
            r = original(*a, **k)
            if llamadas["n"] == 1:
                class Vacio:
                    def scalar_one_or_none(self):
                        return None
                return Vacio()
            return r

        db.execute = execute
        fila = _fila(db, uid, "aif-c01", "m", "s")
        assert fila.completada is True


def test_limitador_no_guarda_claves_sin_fallos():
    t = [0.0]
    lim = LimitadorLogin(2, 10, reloj=lambda: t[0])
    for k in range(100):
        assert not lim.bloqueado(f"u:{k}")
    assert lim._fallos == {}
    lim.fallo("u:x", "ip:1")
    lim.fallo("u:x", "ip:1")
    assert lim.bloqueado("u:x")
    t[0] = 11
    assert not lim.bloqueado("u:x", "ip:1") and lim._fallos == {}


def test_dia_de_repaso_en_hora_de_espana():
    assert dia_local(datetime(2026, 12, 4, 23, 30)) == date(2026, 12, 5)  # 00:30 en Madrid
    assert dia_local("2026-07-04 21:59:00.000000") == date(2026, 7, 4)  # 23:59 en verano
