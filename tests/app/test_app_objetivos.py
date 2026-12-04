"""Preparación por objetivo: estado de cada objetivo oficial, prioridades y modo «Practicar este objetivo»."""
import re

import pytest
import yaml
from conftest import FIX, con_repaso, crear_usuario, entrar, escribir, post, pregunta_repaso

from app.models import Intento, IntentoRespuesta, ahora

MAPA = ("# Modelos fundacionales\n\n## Mapa de cobertura\n\n| Objetivo | Descripción | Sección |\n|---|---|---|\n"
        "| 3.1.1 | Describir los criterios de **selección** | [Selección](#selección) |\n"
        "| 3.1.2 | Entender los parámetros de inferencia | [Inferencia](#inferencia) |\n"
        "| 3.1.3 | Definir RAG | [RAG](#rag) |\n\n## Selección\n\nTexto.\n\n## Inferencia\n\nTexto.\n\n## RAG\n\nTexto.\n")


@pytest.fixture
def app_obj(curso, tmp_path):
    from app.config import Settings
    from app.main import create_app

    con_repaso(curso)
    base = yaml.safe_load((FIX / "valido.yaml").read_text(encoding="utf8"))
    examen = []
    for k, obj in enumerate(["3.1.1", "3.1.1", "3.1.2", "3.1.3"]):
        p = dict(base[k])
        p["objetivo"] = obj
        examen.append(p)
    escribir(curso, examen)
    escribir(curso, [pregunta_repaso("R3-001", objetivo="3.1.1"), pregunta_repaso("R3-002", objetivo="3.1.1", enunciado="¿Qué es un FM?")],
             fichero="repaso.yaml")
    (curso / "cursos" / "aif-c01" / "modulos" / "03-modelos-fundacionales" / "README.md").write_text(MAPA, encoding="utf8")
    s = Settings(secret_key="k" * 40, database_url=f"sqlite:///{tmp_path}/obj.db", courses_dir=curso / "cursos",
                 schemas_dir=curso / "schemas", login_max_intentos=3)
    return create_app(s)


def _historial(app, filas, uid=1):
    with app.state.sesiones() as db:
        for k, (pid, ok) in enumerate(filas):
            i = Intento(usuario_id=uid, curso="aif-c01", modo="mixto", preguntas=[pid], inicio=ahora(), fin=ahora())
            db.add(i)
            db.flush()
            db.add(IntentoRespuesta(intento_id=i.id, pregunta_id=pid, dominio=3, tarea="3.1", tipo="multiple_choice",
                                    respuesta=["a"], correcta=ok))
        db.commit()


def _filas(app):
    from app import stats

    c = app.state.catalogo.get("aif-c01")
    with app.state.sesiones() as db:
        return {f["objetivo"]: f for f in stats.por_objetivo(db, 1, c)}


def test_objetivos_y_descripciones_del_mapa(app_obj):
    c = app_obj.state.catalogo.get("aif-c01")
    assert c.objetivos == {"3.1.1": "Describir los criterios de selección", "3.1.2": "Entender los parámetros de inferencia",
                           "3.1.3": "Definir RAG"}


def test_estados(app_obj):
    crear_usuario(app_obj)
    _historial(app_obj, [("D3-001", True)] * 4 + [("R3-001", False)] + [("D3-003", False), ("D3-003", True)])
    f = _filas(app_obj)
    assert (f["3.1.1"]["estado"], f["3.1.1"]["pct"], f["3.1.1"]["n"]) == ("dominado", 80, 5)
    assert f["3.1.2"]["estado"] == "flojo" and f["3.1.2"]["pct"] == 50
    assert f["3.1.3"]["estado"] == "sin practicar"


def test_en_progreso_con_pocas_respuestas(app_obj):
    crear_usuario(app_obj)
    _historial(app_obj, [("D3-001", True)] * 3)
    assert _filas(app_obj)["3.1.1"]["estado"] == "en progreso"


def test_ventana_de_las_ultimas_10(app_obj):
    crear_usuario(app_obj)
    _historial(app_obj, [("D3-001", False)] * 10 + [("D3-001", True)] * 10)
    f = _filas(app_obj)["3.1.1"]
    assert f["pct"] == 100 and f["n"] == 20 and f["estado"] == "dominado"


def test_retiradas_no_cuentan(app_obj):
    crear_usuario(app_obj)
    _historial(app_obj, [("D3-999", False)])
    assert all(f["n"] == 0 for f in _filas(app_obj).values())


def test_pagina_de_estadisticas(app_obj):
    crear_usuario(app_obj)
    _historial(app_obj, [("D3-003", False)])
    html = entrar(app_obj).get("/c/aif-c01/estadisticas").text
    assert "Qué estudiar ahora" in html and "Los más flojos" in html and "Entender los parámetros de inferencia" in html
    assert "Sin practicar todavía (2 de 3)" in html and "Practicar este objetivo" in html
    assert "/c/aif-c01/modulo/03-modelos-fundacionales/" in html and "orientativos" in html


def test_practicar_objetivo_empieza_por_repaso(app_obj):
    crear_usuario(app_obj)
    c = entrar(app_obj)
    r = post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="objetivo", filtro="3.1.1", n="10")
    iid = int(re.search(r"/tests/(\d+)", r.headers["location"]).group(1))
    with app_obj.state.sesiones() as db:
        ids = db.get(Intento, iid).preguntas
    assert sorted(ids[:2]) == ["R3-001", "R3-002"] and sorted(ids[2:]) == ["D3-001", "D3-002"]


def test_objetivo_no_valido(app_obj):
    crear_usuario(app_obj)
    c = entrar(app_obj)
    assert post(c, "/c/aif-c01/tests/iniciar", "/c/aif-c01/tests", modo="objetivo", filtro="9.9.9").status_code == 400


def test_curso_sin_mapa_no_muestra_la_seccion(app):
    crear_usuario(app)
    html = entrar(app).get("/c/aif-c01/estadisticas").text
    assert "Qué estudiar ahora" not in html and "Aciertos por dominio" in html
