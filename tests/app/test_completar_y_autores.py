"""Preguntas «completar» y autores citados, con el contenido real de Informática Básica."""
from pathlib import Path

import pytest
import yaml

from app.content import Contenido
from app.preguntas import leer_respuesta, vista_pregunta
from app.web import legible
from curso.correccion import corregir, solucion
from curso.manifiesto import descubrir

RAIZ = Path(__file__).resolve().parents[2]
P = {"id": "R01-001", "tipo": "completar", "huecos": [{"id": "1", "respuestas": ["set", "frozenset"]},
                                                     {"id": "2", "respuestas": ["IN"], "mayusculas": False}]}


@pytest.fixture(scope="module")
def basica():
    m = next(m for m in (lambda r: r.values() if isinstance(r, dict) else r)(_manifiestos()) if m.slug == "informatica-basica")
    return Contenido(m, RAIZ / "schemas")


def _manifiestos():
    r = descubrir(RAIZ / "cursos", RAIZ / "schemas")
    return r[0] if isinstance(r, tuple) else r


def test_corrige_cada_hueco():
    assert corregir(P, [" frozenset ", "in"]) and solucion(P) == ["set", "IN"]
    assert not corregir(P, ["Set", "in"]) and not corregir(P, ["set"])
    assert legible(P, ["set", "in"]) == ["Hueco 1: set", "Hueco 2: in"]


def test_lee_el_formulario():
    assert leer_respuesta(P, {"h_1": " set ", "h_2": "in"}) == ["set", "in"]
    for malo in ({"h_1": "set"}, {"h_1": "x" * 201, "h_2": "in"}):
        with pytest.raises(ValueError):
            leer_respuesta(P, malo)


def test_contenido_real_sin_revelar_la_solucion(basica):
    completar = [p for p in basica.preguntas.values() if p["tipo"] == "completar"]
    assert len(completar) >= 126
    for p in completar:
        assert corregir(p, solucion(p))
        assert vista_pregunta(basica, p["id"])["huecos"] == [h["id"] for h in p["huecos"]]


def test_autores_citados_y_fotos(basica):
    assert not basica.avisos
    html, _, _ = basica.seccion("01-principios-solid", "03-sustitucion-de-liskov") or next(
        basica.seccion(m.id, s.id) for m in basica.modulos.values() for s in m.secciones if "Liskov" in s.ruta.read_text(encoding="utf8"))
    assert 'data-autor="barbara-liskov"' in html
    licencias = {a["foto"]["licencia"] for a in yaml.safe_load((basica.raiz / "autores.yaml").read_text(encoding="utf8")) if a.get("foto")}
    assert not any("sin licencia" in x for x in licencias)
