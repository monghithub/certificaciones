"""Simulacro: marcar para revisar, cambiar la respuesta antes de entregar y pantalla de revisión."""
import re
from datetime import timedelta

from conftest import crear_usuario, entrar, post

from app.models import Intento, IntentoRespuesta, ahora


def iniciar(c, **datos):
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", **datos)
    assert r.status_code == 303
    return int(re.search(r"/c/aif-c01/tests/(\d+)", r.headers["location"]).group(1))


def responder(c, iid, n, **datos):
    return post(c, f"/c/aif-c01/tests/{iid}/responder", f"/c/aif-c01/tests/{iid}/p/{n}", n=n, **datos)


def marcar(c, iid, n, **extra):
    return post(c, f"/c/aif-c01/tests/{iid}/marcar", f"/c/aif-c01/tests/{iid}/p/{n}", n=n, **extra)


def respuestas(app, iid):
    with app.state.sesiones() as db:
        return {r.pregunta_id: (r.respuesta, r.correcta) for r in db.query(IntentoRespuesta).filter_by(intento_id=iid)}


def marcadas(app, iid):
    with app.state.sesiones() as db:
        return db.get(Intento, iid).marcadas or []


def test_marcar_y_desmarcar_sobrevive_a_recargar(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    assert "Marcar para revisar" in c.get(f"/c/aif-c01/tests/{iid}/p/2").text
    r = marcar(c, iid, 2)
    assert r.status_code == 303 and r.headers["location"].endswith(f"/tests/{iid}/p/2")
    assert marcadas(app, iid) == ["S-002"]
    assert "Marcada para revisar" in c.get(f"/c/aif-c01/tests/{iid}/p/2").text
    marcar(c, iid, 2)
    assert marcadas(app, iid) == []


def test_cambiar_respuesta_en_el_simulacro(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    responder(c, iid, 1, r="a")
    assert respuestas(app, iid)["S-001"] == (["a"], False)
    html = c.get(f"/c/aif-c01/tests/{iid}/p/1").text
    assert "Cambiar respuesta" in html and 'value="a" required checked' in html
    responder(c, iid, 1, r="b")
    assert respuestas(app, iid)["S-001"] == (["b"], True)
    post(c, f"/c/aif-c01/tests/{iid}/finalizar")
    assert "1/3" in c.get(f"/c/aif-c01/tests/{iid}/resultado").text


def test_en_modos_con_correccion_la_respuesta_es_definitiva(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="dominio", filtro="3", n="4")
    with app.state.sesiones() as db:
        pids = db.get(Intento, iid).preguntas
    n = pids.index("D3-001") + 1
    responder(c, iid, n, r="a")
    responder(c, iid, n, r="b")
    assert respuestas(app, iid)["D3-001"] == (["a"], False)
    estudio = iniciar(c, modo="simulacro", estudio="1")
    responder(c, estudio, 1, r="a")
    responder(c, estudio, 1, r="b")
    assert respuestas(app, estudio)["S-001"] == (["a"], False)


def test_marcar_solo_en_el_simulacro(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="mixto", n="2")
    assert marcar(c, iid, 1).status_code == 400
    assert c.get(f"/c/aif-c01/tests/{iid}/revision").status_code == 404


def test_pantalla_de_revision_y_filtros(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    r = responder(c, iid, 1, r="b")
    assert r.headers["location"].endswith(f"/tests/{iid}/p/2")
    marcar(c, iid, 3)
    html = c.get(f"/c/aif-c01/tests/{iid}/revision").text
    assert "1 de 3 respondidas" in html and "2 sin responder" in html and "1 marcadas" in html
    assert "Entregar de todos modos" in html
    assert c.get(f"/c/aif-c01/tests/{iid}/revision?ver=marcadas").text.count('class="sin-responder marcada"') == 1
    sin = c.get(f"/c/aif-c01/tests/{iid}/revision?ver=sin").text
    assert f"/tests/{iid}/p/2" in sin and f"/tests/{iid}/p/1\"" not in sin
    assert "Revisar y entregar" in c.get(f"/c/aif-c01/tests/{iid}/p/1").text


def test_tras_la_ultima_respuesta_va_a_la_revision(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    responder(c, iid, 2, r=["b", "c"])
    responder(c, iid, 3, o1="a", o2="b", o3="c", o4="d")
    r = responder(c, iid, 1, r="b")
    assert r.headers["location"].endswith(f"/tests/{iid}/revision")
    html = c.get(f"/c/aif-c01/tests/{iid}/revision").text
    assert "Entregar simulacro" in html


def test_fuera_de_plazo_no_se_marca_ni_se_cambia(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    responder(c, iid, 1, r="a")
    with app.state.sesiones() as db:
        i = db.get(Intento, iid)
        i.inicio = ahora() - timedelta(seconds=i.limite_segundos + 5)
        db.commit()
    assert marcar(c, iid, 1).headers["location"].endswith("/resultado")
    responder(c, iid, 1, r="b")
    assert respuestas(app, iid)["S-001"] == (["a"], False) and marcadas(app, iid) == []


def test_resultado_indica_las_marcadas(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    marcar(c, iid, 1)
    post(c, f"/c/aif-c01/tests/{iid}/finalizar")
    assert "marcada para revisar" in c.get(f"/c/aif-c01/tests/{iid}/resultado").text


def test_marcar_exige_csrf(app):
    crear_usuario(app)
    c = entrar(app)
    iid = iniciar(c, modo="simulacro")
    r = c.post(f"/c/aif-c01/tests/{iid}/marcar", data={"n": 1}, follow_redirects=False)
    assert r.status_code == 303  # la consola explica que el formulario caducó y no ejecuta la acción
    assert marcadas(app, iid) == []
