"""Pestañas de código: bloques consecutivos con «pestaña» en la cabecera."""
from app.content import _md

DOS = "```java pestaña\nclass A {}\n```\n\n```python pestaña\nclass A: pass\n```\n"


def test_bloques_consecutivos_en_pestanas():
    html = _md().render(DOS, {})
    assert html.count('class="pestanas-codigo"') == 1 and html.count('class="pestana"') == 2
    assert '<label for="pc0-0">Java</label>' in html and '<label for="pc0-1">Python</label>' in html
    assert html.count(" checked") == 1 and 'class="language-python"' in html


def test_grupos_separados_por_texto_y_bloques_normales():
    texto = DOS + "\nTexto entre medias.\n\n" + DOS + "\n```java\nnormal\n```\n"
    html = _md().render(texto, {})
    assert html.count('class="pestanas-codigo"') == 2 and 'name="pc1"' in html
    assert html.count('class="pestana"') == 4  # el bloque sin «pestaña» queda fuera
    assert html.rstrip().endswith("<pre><code class=\"language-java\">normal\n</code></pre>")


def test_codigo_escapado():
    html = _md().render("```java pestaña\nif (a < b && c > d) {}\n```\n", {})
    assert "a &lt; b &amp;&amp; c &gt; d" in html


def test_el_validador_de_diagramas_reconoce_los_bloques_con_pestana():
    from curso.diagramas import extraer
    texto = DOS + '\n```mermaid\nflowchart LR\n    A["📦 <b>A</b>"]\n    class A dato\n```\n\n```nodos\nA:\n  titulo: A\n  texto: Caja\n```\n'
    d = extraer(texto)
    assert len(d) == 1 and d[0].info_texto and "A" in d[0].nodos
