"""Gráficas de crecimiento: ![texto](curva:<id>) en las lecciones importadas de la biblioteca."""
from app.content import _md
from curso import curvas


def test_curva_se_dibuja_como_svg():
    html = _md().render("| Clase | Gráfica |\n|---|---|\n| O(n²) | ![O(n²), cuadrática](curva:n2) |\n", {})
    assert '<svg class="curva"' in html and 'aria-label="O(n²), cuadrática"' in html
    assert "<img" not in html


def test_curva_desconocida_deja_el_texto():
    html = _md().render("![Factorial <n!>](curva:fact)", {})
    assert "<svg" not in html and "<img" not in html and "Factorial &lt;n!&gt;" in html


def test_imagen_normal_sin_cambios():
    assert '<img src="foto.png" alt="Foto"' in _md().render("![Foto](foto.png)", {})


def test_todas_las_curvas_y_la_constante_a_media_altura():
    for id_ in curvas.CURVAS:
        assert curvas.svg(id_, id_).startswith('<svg class="curva"')
    assert curvas.svg("nada", "x") is None


def test_validar_curvas(tmp_path):
    curso = tmp_path / "mi-curso"
    (curso / "modulos" / "01-a").mkdir(parents=True)
    (curso / "modulos" / "01-a" / "README.md").write_text("![ok](curva:log) ![mal](curva:n4)\n", encoding="utf8")
    errores = curvas.validar(curso)
    assert len(errores) == 1 and "curva:n4" in errores[0] and errores[0].startswith("mi-curso/modulos/01-a/README.md")
