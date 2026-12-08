"""Estilo editorial de los diagramas y comprobaciones de tema (Informática Básica, antes la biblioteca de conocimiento)."""
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from curso import diagramas_editorial  # noqa: E402
from curso.manifiesto import Manifiesto  # noqa: E402
from validar_preguntas import validar_temas  # noqa: E402

LECCION = "# Recursividad\n\n## Objetivos de aprendizaje\n\n- **1.1** Explicar el caso base.\n\n## Caso base\n"


@pytest.fixture
def curso(tmp_path):
    c = tmp_path / "demo"
    (c / "modulos" / "00-demo" / "01-recursividad").mkdir(parents=True)
    (c / "modulos" / "00-demo" / "01-recursividad" / "README.md").write_text(LECCION, encoding="utf8")
    (c / "modulos" / "00-demo" / "tema.yaml").write_text("titulo: Demo\nfuentes: [docs.python.org]\nrequisitos: []\n",
                                                         encoding="utf8")
    return c


def _diagrama(curso, codigo, nodos=None):
    f = curso / "modulos" / "00-demo" / "01-recursividad" / "README.md"
    extra = f"\n```mermaid\n{codigo}\n```\n" + (f"\n```nodos\n{nodos}\n```\n" if nodos else "")
    f.write_text(LECCION + extra, encoding="utf8")
    return diagramas_editorial.validar(curso, RAIZ / "schemas")


def _cajas(ids):
    return "\n".join(f"{i}: {{titulo: {i}, texto: elemento {i}}}" for i in ids)


def test_emoji_y_sin_clase(curso):
    e = _diagrama(curso, 'flowchart LR\n    A["Caso base"] --> B["🔁 <b>Llamada</b>"]\n    class B proceso')
    assert any("no debe empezar por un emoji" in x for x in e)
    assert any("no tiene clase semántica" in x for x in e)
    assert any("falta el bloque ```nodos" in x for x in e)


def test_foco_limitado(curso):
    codigo = 'flowchart LR\n    A["<b>A</b>"] --> B["<b>B</b>"] --> C["<b>C</b>"]\n    class A,B,C idea\n    class A,B,C foco'
    e = _diagrama(curso, codigo, _cajas("ABC"))
    assert len(e) == 1 and "como mucho 2" in e[0]
    assert _diagrama(curso, codigo.replace("class A,B,C foco", "class B foco"), _cajas("ABC")) == []


def test_tipo_no_admitido(curso):
    assert any("tipo de diagrama no admitido «pie»" in x for x in _diagrama(curso, 'pie title Reparto\n    "a" : 1'))


@pytest.mark.parametrize("codigo, ids", [
    ("sequenceDiagram\n    participant U as Usuario\n    participant S as Servidor\n    U->>S: pide\n    S-->>U: responde", "US"),
    ("stateDiagram-v2\n    [*] --> A\n    A --> B: evento\n    B --> [*]", "AB"),
    ("erDiagram\n    A ||--o{ B : tiene\n    A {\n        int id PK\n    }", "AB"),
    ("classDiagram\n    class A {\n        +metodo() void\n    }\n    A <|-- B", "AB"),
])
def test_otros_tipos_exigen_nodos(curso, codigo, ids):
    assert any("falta el bloque ```nodos" in x for x in _diagrama(curso, codigo))
    assert _diagrama(curso, codigo, _cajas(ids)) == []
    assert any(f"la caja «{ids[-1]}» no tiene información" in x for x in _diagrama(curso, codigo, _cajas(ids[:-1])))


def test_seccion_apunta_a_modulo_y_leccion(curso):
    codigo = 'flowchart LR\n    A["<b>A</b>"]\n    class A idea'
    assert _diagrama(curso, codigo, "A: {titulo: A, texto: a, seccion: 00-demo/01-recursividad#caso-base}") == []
    e = _diagrama(curso, codigo, "A: {titulo: A, texto: a, seccion: 00-demo/09-otra}")
    assert any("la sección «00-demo/09-otra» no existe" in x for x in e)
    e = _diagrama(curso, codigo, "A: {titulo: A, texto: a, seccion: 00-demo/01-recursividad#nada}")
    assert any("el ancla «#nada» no existe" in x for x in e)


def _temas(curso, repaso, requisitos="[]"):
    (curso / "modulos" / "00-demo" / "repaso.yaml").write_text(repaso, encoding="utf8")
    t = curso / "modulos" / "00-demo" / "tema.yaml"
    t.write_text(f"titulo: Demo\nfuentes: [docs.python.org]\nrequisitos: {requisitos}\n", encoding="utf8")
    return validar_temas(Manifiesto(slug="demo", titulo="Demo", idioma="es-ES", carpeta=curso))


def test_temas_correctos(curso):
    assert _temas(curso, "- {id: R00-001, tarea: '1.1', referencia: 'https://docs.python.org/3/'}\n") == []


def test_temas_referencia_objetivo_y_requisito(curso):
    e = _temas(curso, "- {id: R00-001, tarea: '1.9', referencia: 'https://ejemplo.com/x'}\n", "[99-nada]")
    assert any("no pertenece a las fuentes del tema" in x for x in e)
    assert any("el objetivo 1.9 no está en su lección" in x for x in e)
    assert any("el requisito «99-nada» no es un módulo del curso" in x for x in e)


def test_temas_requisitos_en_ciclo(curso):
    otro = curso / "modulos" / "01-otro"
    otro.mkdir()
    (otro / "tema.yaml").write_text("titulo: Otro\nrequisitos: [00-demo]\n", encoding="utf8")
    assert any("forman un ciclo" in x for x in _temas(curso, "[]\n", "[01-otro]"))


def test_planificados(curso):
    p = curso / "planificados.yaml"
    p.write_text("- {slug: nuevo, requisitos: [00-demo, otro]}\n- {slug: otro, requisitos: []}\n", encoding="utf8")
    assert _temas(curso, "[]\n") == []
    p.write_text("- {slug: demo, requisitos: [99-nada]}\n", encoding="utf8")
    e = _temas(curso, "[]\n")
    assert any("«demo» ya es un módulo" in x for x in e)
    assert any("el requisito «99-nada» de «demo» no existe" in x for x in e)
