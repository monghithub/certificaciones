"""Repaso espaciado («Para hoy»): sistema de cajas sobre el historial de respuestas."""
import re
from datetime import datetime, timedelta

from conftest import crear_usuario, entrar, post

from app import stats
from app.models import Intento, IntentoRespuesta

DIA = datetime(2026, 12, 1, 10, 0)


def _historial(app, filas, curso="aif-c01", usuario=1):
    """filas: (pregunta, correcta, fecha). Cada fila va en su propio intento para no chocar con la restricción única."""
    with app.state.sesiones() as db:
        for pid, ok, cuando in filas:
            i = Intento(usuario_id=usuario, curso=curso, modo="mixto", preguntas=[pid], inicio=cuando, fin=cuando)
            db.add(i)
            db.flush()
            db.add(IntentoRespuesta(intento_id=i.id, pregunta_id=pid, dominio=3, tarea="3.1", tipo="multiple_choice",
                                    respuesta=["a"], correcta=ok, respondida=cuando))
        db.commit()


def _cal(app):
    c = app.state.catalogo.get("aif-c01")
    with app.state.sesiones() as db:
        return stats.calendario(db, 1, c), c


def test_aciertos_suben_de_caja_y_fallo_reinicia(app):
    crear_usuario(app)
    _historial(app, [("D3-001", True, DIA), ("D3-001", True, DIA + timedelta(days=1)), ("D3-002", True, DIA),
                     ("D3-002", False, DIA + timedelta(days=2))])
    cal, _ = _cal(app)
    assert cal["D3-001"] == (2, (DIA + timedelta(days=1 + 3)).date())
    assert cal["D3-002"] == (1, (DIA + timedelta(days=3)).date())


def test_solo_cuenta_la_primera_respuesta_del_dia(app):
    crear_usuario(app)
    _historial(app, [("D3-001", True, DIA), ("D3-001", True, DIA + timedelta(hours=1)), ("D3-001", False, DIA + timedelta(hours=2))])
    cal, _ = _cal(app)
    assert cal["D3-001"] == (1, (DIA + timedelta(days=1)).date())


def test_la_caja_no_pasa_de_5(app):
    crear_usuario(app)
    _historial(app, [("D3-001", True, DIA + timedelta(days=k)) for k in range(8)])
    cal, _ = _cal(app)
    assert cal["D3-001"][0] == 5


def test_simulacro_y_retiradas_no_entran(app):
    crear_usuario(app)
    _historial(app, [("S-001", False, DIA), ("D9-999", False, DIA), ("D3-001", False, DIA)])
    cal, _ = _cal(app)
    assert set(cal) == {"D3-001"}


def test_para_hoy_ordena_por_atraso(app):
    crear_usuario(app)
    _historial(app, [("D3-001", False, DIA), ("D3-002", False, DIA - timedelta(days=5)), ("D3-003", True, DIA)])
    cal, c = _cal(app)
    with app.state.sesiones() as db:
        pend, sig = stats.para_hoy(db, 1, c, hoy=(DIA + timedelta(days=1)).date())
        assert pend == ["D3-002", "D3-001", "D3-003"]
        assert sig is None
        pend, sig = stats.para_hoy(db, 1, c, hoy=DIA.date())
        assert pend == ["D3-002"] and sig == (DIA + timedelta(days=1)).date()


def test_filas_antiguas_usan_el_inicio_del_intento(app):
    crear_usuario(app)
    _historial(app, [("D3-001", True, DIA)])
    with app.state.sesiones() as db:
        db.query(IntentoRespuesta).update({IntentoRespuesta.respondida: None})
        db.commit()
    cal, _ = _cal(app)
    assert cal["D3-001"] == (1, (DIA + timedelta(days=1)).date())


def test_modo_para_hoy_en_la_consola(app):
    crear_usuario(app)
    c = entrar(app)
    assert "Para hoy (0)" in c.get("/c/aif-c01/tests").text
    _historial(app, [("D3-002", False, DIA - timedelta(days=3)), ("D3-001", False, DIA - timedelta(days=2))])
    html = c.get("/c/aif-c01/tests").text
    assert "Para hoy (2)" in html
    assert "Repaso de hoy" in c.get("/c/aif-c01/").text
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="espaciado", n="1")
    assert r.status_code == 303
    iid = int(re.search(r"/tests/(\d+)", r.headers["location"]).group(1))
    with app.state.sesiones() as db:
        assert db.get(Intento, iid).preguntas == ["D3-002"]


def test_responder_guarda_la_fecha(app):
    crear_usuario(app)
    c = entrar(app)
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="mixto", n="1")
    iid = int(re.search(r"/tests/(\d+)", r.headers["location"]).group(1))
    with app.state.sesiones() as db:
        pid = db.get(Intento, iid).preguntas[0]
    datos = {"D3-001": {"r": "b"}, "D3-002": {"r": ["b", "c"]}, "D3-003": {"o1": "a", "o2": "b", "o3": "c", "o4": "d"},
             "D3-004": {"m_1": "b", "m_2": "a", "m_3": "c"}}[pid]
    post(c, f"/c/aif-c01/tests/{iid}/responder", f"/c/aif-c01/tests/{iid}/p/1", n=1, **datos)
    with app.state.sesiones() as db:
        assert db.query(IntentoRespuesta).one().respondida is not None


def test_sin_nada_que_repasar(app):
    crear_usuario(app)
    c = entrar(app)
    assert "Aún no hay nada que repasar" in c.get("/c/aif-c01/tests").text
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="espaciado", n="5")
    assert r.status_code == 303 and r.headers["location"].endswith("/tests")
