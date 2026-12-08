"""Incidencias: el botón 🚩, «Mis incidencias», la administración y la orden de terminal que usa Claude."""
import json

from conftest import crear_usuario, entrar, post
from fastapi.testclient import TestClient

from app import incidencias as inc_mod
from app.models import Incidencia, Usuario

TEORIA = "/c/aif-c01/modulo/03-modelos-fundacionales/teoria"


def _incidencias(app):
    with app.state.sesiones() as db:
        return db.query(Incidencia).order_by(Incidencia.id).all()


def test_boton_y_modal_en_cada_pagina(app):
    crear_usuario(app)
    html = entrar(app).get(TEORIA).text
    assert 'data-reportar' in html and 'id="modal-incidencia"' in html and 'action="/incidencias"' in html
    assert "/incidencias/nueva?url=/c/aif-c01/modulo/03-modelos-fundacionales/teoria" in html
    assert 'href="/incidencias"' in html  # «Mis incidencias» en el menú
    assert "data-reportar" not in TestClient(app).get("/login").text  # sin sesión no hay botón


def test_comunicar_desde_una_leccion(app):
    crear_usuario(app)
    c = entrar(app)
    r = post(c, "/incidencias", TEORIA, url=TEORIA + "#rag", titulo="Teoría", tipo="error", descripcion="La cuota está mal.",
             cita="  texto   seleccionado ", pregunta="")
    assert r.status_code == 303 and r.headers["location"] == TEORIA + "#rag"
    [i] = _incidencias(app)
    assert (i.curso, i.tipo, i.estado, i.cita, i.pregunta_id) == ("aif-c01", "error", "abierta", "texto   seleccionado", None)
    assert "incidencia #1 apuntada" in c.get(TEORIA).text
    mias = c.get("/incidencias").text
    assert "La cuota está mal." in mias and "Abierta" in mias


def test_pregunta_valida_y_urls_externas(app):
    crear_usuario(app)
    c = entrar(app)
    pid = next(iter(app.state.catalogo.get("aif-c01").preguntas))
    post(c, "/incidencias", url="/c/aif-c01/tests", tipo="pregunta", descripcion="Dos correctas", pregunta=pid)
    post(c, "/incidencias", url="/c/aif-c01/tests", tipo="raro", descripcion="x", pregunta="NO-EXISTE")
    r = post(c, "/incidencias", url="https://malo.example/", descripcion="y")
    assert r.headers["location"] == "/"
    a, b, d = _incidencias(app)
    assert a.pregunta_id == pid and b.pregunta_id is None and b.tipo == "otro" and d.url == "/" and d.curso is None


def test_texto_obligatorio_y_limite_diario(app, monkeypatch):
    crear_usuario(app)
    c = entrar(app)
    post(c, "/incidencias", url=TEORIA, descripcion="   ")
    assert _incidencias(app) == []
    monkeypatch.setattr(inc_mod, "MAX_DIA", 2)
    for _ in range(3):
        post(c, "/incidencias", url=TEORIA, descripcion="algo")
    assert len(_incidencias(app)) == 2


def test_cada_usuario_ve_solo_las_suyas_y_csrf(app):
    crear_usuario(app)
    crear_usuario(app, "luis")
    post(entrar(app), "/incidencias", url=TEORIA, descripcion="De Ana")
    assert "De Ana" not in entrar(app, "luis").get("/incidencias").text
    sin_token = entrar(app, "luis").post("/incidencias", data={"url": TEORIA, "descripcion": "x"}, follow_redirects=False)
    assert sin_token.status_code != 200 and len(_incidencias(app)) == 1  # sin token CSRF no se guarda


def test_administracion(app):
    crear_usuario(app)
    post(entrar(app), "/incidencias", url=TEORIA, descripcion="Falta un dato")
    assert entrar(app).get("/admin/incidencias").status_code == 403
    crear_usuario(app, "root", "admin")
    adm = entrar(app, "root")
    lista = adm.get("/admin/incidencias").text
    assert "Falta un dato" in lista
    ficha = adm.get("/admin/incidencias/1").text
    assert "cursos/aif-c01/modulos/03-modelos-fundacionales/README.md" in ficha
    r = post(adm, "/admin/incidencias/1", "/admin/incidencias/1", estado="resuelta", nota="Corregido en la PR #99.")
    assert r.status_code == 303
    assert "Corregido en la PR #99." in entrar(app).get("/incidencias").text
    assert "Falta un dato" not in adm.get("/admin/incidencias").text  # por defecto, solo las abiertas
    assert "Falta un dato" in adm.get("/admin/incidencias?estado=todas").text


def test_orden_de_terminal(app, monkeypatch, capsys):
    crear_usuario(app)
    post(entrar(app), "/incidencias", url=TEORIA, descripcion="Enlace roto", tipo="enlace")
    s = app.state.settings
    monkeypatch.setenv("SECRET_KEY", "k" * 40)
    monkeypatch.setenv("DATABASE_URL", s.database_url)
    monkeypatch.setenv("COURSES_DIR", str(s.courses_dir))
    monkeypatch.setenv("SCHEMAS_DIR", str(s.schemas_dir))
    assert inc_mod.main(["listar", "--json"]) == 0
    [d] = json.loads(capsys.readouterr().out)
    assert d["texto"] == "Enlace roto" and d["usuario"] == "ana"
    assert d["ficheros"] == ["cursos/aif-c01/modulos/03-modelos-fundacionales/README.md"]
    assert "biblioteca" not in d
    assert inc_mod.main(["tomar", "1"]) == 0 and "[En revisión]" in capsys.readouterr().out
    assert inc_mod.main(["resolver", "1", "--nota", "Arreglado"]) == 0
    assert inc_mod.main(["listar"]) == 0 and "No hay incidencias." in capsys.readouterr().out.splitlines()[-1]
    assert inc_mod.main(["ver", "9"]) == 1
    [i] = _incidencias(app)
    assert (i.estado, i.nota) == ("resuelta", "Arreglado")


def test_usuario_borrado_conserva_la_incidencia(app):
    uid = crear_usuario(app)
    post(entrar(app), "/incidencias", url=TEORIA, descripcion="Se queda")
    with app.state.sesiones() as db:
        db.delete(db.get(Usuario, uid))
        db.commit()
    [i] = _incidencias(app)
    assert i.usuario_id is None and i.texto == "Se queda"


def test_en_una_pregunta_de_test_se_adjunta_su_id(app):
    import re

    crear_usuario(app)
    c = entrar(app)
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="dominio", filtro="3", n="2")
    iid = re.search(r"/tests/(\d+)", r.headers["location"]).group(1)
    html = c.get(f"/c/aif-c01/tests/{iid}/p/1").text
    pid = re.search(r'name="pregunta" value="([^"]+)" data-inc-pregunta', html).group(1)
    assert pid in app.state.catalogo.get("aif-c01").preguntas and f"&amp;pregunta={pid}" in html
