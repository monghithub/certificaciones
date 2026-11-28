"""Guía de estudio: árbol de requisitos entre módulos (tema.yaml), con fichas pulsables y temas independientes."""
import json
import re

import yaml
from conftest import crear_usuario, entrar

from app.config import Settings
from app.main import create_app


def _modulo(curso, nombre, titulo, nivel, requisitos=()):
    d = curso / "cursos" / "aif-c01" / "modulos" / nombre
    d.mkdir(parents=True, exist_ok=True)
    (d / "README.md").write_text(f"# {titulo}\n\nTexto.\n", encoding="utf8")
    (d / "tema.yaml").write_text(yaml.safe_dump({"titulo": titulo, "area": "Datos", "nivel": nivel, "resumen": f"De {titulo}.",
                                                 "requisitos": list(requisitos)}, allow_unicode=True), encoding="utf8")


def _cliente(curso, tmp_path):
    app = create_app(Settings(secret_key="k" * 40, database_url=f"sqlite:///{tmp_path}/g.db", courses_dir=curso / "cursos",
                              schemas_dir=curso / "schemas"))
    crear_usuario(app)
    return entrar(app)


def test_guia_dibuja_ramas_con_requisitos_y_lista_los_independientes(curso, tmp_path):
    _modulo(curso, "10-sql", "SQL", "basico")
    _modulo(curso, "11-nosql", "NoSQL", "intermedio", ["10-sql"])
    _modulo(curso, "12-transacciones", "Transacciones", "avanzado", ["10-sql", "99-no-existe"])
    _modulo(curso, "13-git", "Git", "basico")
    c = _cliente(curso, tmp_path)
    assert 'href="/c/aif-c01/guia"' in c.get("/c/aif-c01/").text
    html = c.get("/c/aif-c01/guia").text
    diagramas = re.findall(r'<pre class="mermaid">(.*?)</pre>', html, re.S)
    assert len(diagramas) == 1  # una sola rama: SQL y lo que depende de él
    assert "m0 --&gt; m1" in diagramas[0] and "m0 --&gt; m2" in diagramas[0] and "99" not in diagramas[0]
    assert "class m0 accion" in diagramas[0] and "class m2 aviso" in diagramas[0]
    assert "Rama 1 (3 temas)" in html and "Temas independientes" in html
    assert 'href="/c/aif-c01/modulo/13-git/teoria"' in html and "nivel básico" in html
    datos = json.loads(re.search(r'id="datos-glosario">(.*?)</script>', html, re.S).group(1))
    cajas = datos["diagramas"]["0"]
    assert cajas["m1"]["titulo"] == "11 · NoSQL" and "Conviene estudiar antes: SQL." in cajas["m1"]["texto"]
    assert "se puede empezar por aquí" in cajas["m0"]["texto"]
    assert {"texto": "Ver en el curso", "url": "/c/aif-c01/modulo/11-nosql/teoria"} in cajas["m1"]["enlaces"]


def test_sin_requisitos_no_hay_guia(curso, tmp_path):
    c = _cliente(curso, tmp_path)
    assert c.get("/c/aif-c01/guia").status_code == 404
    assert 'href="/c/aif-c01/guia"' not in c.get("/c/aif-c01/").text
