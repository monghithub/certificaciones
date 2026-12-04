"""Búsqueda en el curso: teoría, servicios, trampas y glosario, sin tildes ni mayúsculas y sin las preguntas."""
import pytest
from conftest import crear_usuario, entrar

from app.busqueda import MAX_CONSULTA, buscar, normalizar

TEORIA = ("# Modelos fundacionales\n\nIntroducción.\n\n## Facturación consolidada\n\nUna sola factura para varias cuentas.\n\n"
          "### Descuentos\n\nLos descuentos por volumen se comparten. Programa de socios.\n\n"
          "## Otra cosa\n\nAquí se menciona la facturación de pasada y la <b>consolidada</b> también.\n\n"
          "```mermaid\nflowchart LR\n  A[\"🧩 secreto del diagrama\"]\n```\n")
GLOSARIO = """- id: rag
  termino: RAG
  alias: [generación aumentada por recuperación]
  categoria: tecnica
  definicion: Técnica que recupera datos propios antes de generar.
  referencia: https://docs.aws.amazon.com/bedrock/
"""


@pytest.fixture
def app_b(curso, tmp_path):
    from app.config import Settings
    from app.main import create_app

    base = curso / "cursos" / "aif-c01"
    (base / "modulos" / "03-modelos-fundacionales" / "README.md").write_text(TEORIA, encoding="utf8")
    (base / "modulos" / "03-modelos-fundacionales" / "trampas.md").write_text(
        "# Trampas\n\n## Generación aumentada por recuperación\n\nConfundirla con el ajuste fino.\n", encoding="utf8")
    (base / "glosario.yaml").write_text(GLOSARIO, encoding="utf8")
    s = Settings(secret_key="k" * 40, database_url=f"sqlite:///{tmp_path}/b.db", courses_dir=curso / "cursos",
                 schemas_dir=curso / "schemas", login_max_intentos=3)
    return create_app(s)


def _c(app):
    return app.state.catalogo.get("aif-c01")


def test_normalizar_conserva_longitud():
    assert normalizar("Facturación ÑANDÚ") == "facturacion nandu"
    assert len(normalizar("áéíóúü")) == 6


def test_sin_tildes_y_por_encabezado(app_b):
    _, res = buscar(_c(app_b), "facturacion consolidada")
    assert res[0]["url"] == "/c/aif-c01/modulo/03-modelos-fundacionales/teoria#facturación-consolidada"
    assert res[0]["ruta"] == ["Modelos fundacionales", "Facturación consolidada"]
    otra = next(r for r in res if r["url"].endswith("#otra-cosa"))  # también en el texto, después de los de encabezado
    assert "<mark>facturación</mark>" in otra["fragmento"] and res.index(otra) > 0


def test_todas_las_palabras(app_b):
    _, res = buscar(_c(app_b), "descuentos socios")
    assert [r["ruta"][-1] for r in res] == ["Descuentos"]
    assert buscar(_c(app_b), "descuentos inexistente")[1] == []


def test_principio_de_palabra(app_b):
    assert buscar(_c(app_b), "grama")[1] == []  # no encuentra «Programa»
    assert buscar(_c(app_b), "descuento")[1]  # sí, «descuentos»


def test_alias_del_glosario_y_entradas(app_b):
    entradas, res = buscar(_c(app_b), "RAG")
    assert [e.id for e in entradas] == ["rag"]
    assert any(r["url"].endswith("trampas#generación-aumentada-por-recuperación") for r in res)


def test_no_busca_en_diagramas_ni_preguntas(app_b):
    assert buscar(_c(app_b), "secreto del diagrama")[1] == []
    assert buscar(_c(app_b), "Pre-entrenamiento continuado")[1] == []  # opción de una pregunta del banco


def test_escapa_y_limita(app_b):
    _, res = buscar(_c(app_b), "consolidada")
    assert all("<b>" not in r["fragmento"] for r in res)
    assert buscar(_c(app_b), "")[1] == [] and len(("x" * 500)[:MAX_CONSULTA]) == 100
    assert buscar(_c(app_b), "(.*")[1] == []  # nunca se interpreta como expresión regular


def test_pagina_de_busqueda(app_b):
    crear_usuario(app_b)
    c = entrar(app_b)
    assert 'action="/c/aif-c01/buscar"' in c.get("/c/aif-c01/").text
    html = c.get("/c/aif-c01/buscar", params={"q": "facturación"}).text
    assert "En la teoría" in html and "#facturación-consolidada" in html and "<mark>" in html
    vacio = c.get("/c/aif-c01/buscar", params={"q": "zzzz"}).text
    assert "No hay apartados" in vacio and "glosario" in vacio
    html = c.get("/c/aif-c01/buscar", params={"q": "<script>alert(1)</script>"}).text
    assert "<script>alert(1)</script>" not in html


def test_exige_sesion(app_b):
    from fastapi.testclient import TestClient

    r = TestClient(app_b).get("/c/aif-c01/buscar?q=rag", follow_redirects=False)
    assert r.status_code in (302, 303, 401)
