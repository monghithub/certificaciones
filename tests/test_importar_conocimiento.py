"""Importación de la biblioteca de conocimiento como curso de la consola."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import importar_conocimiento as ic  # noqa: E402
from app.content import Contenido  # noqa: E402
from curso import diagramas, glosario  # noqa: E402
from curso.manifiesto import cargar_manifiesto  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent

LECCION = """# Qué es SOLID

## Objetivos de aprendizaje

- **1.1** Situar SOLID.

```mermaid
flowchart LR
    A["<b>Clase</b>"] --> B["<b>Detalle</b>"]
    class A proceso
    class B dato
```

```nodos
A:
  concepto: srp
B:
  titulo: Detalle
  texto: Algo concreto.
  seccion: 02-abierto-cerrado/teoria#el-principio
```
"""

EJERCICIOS = [
    {"id": "L01-001", "tipo": "multiple_choice", "dificultad": "baja", "objetivo": "1.1",
     "enunciado": "¿Quién acuñó el acrónimo SOLID?",
     "opciones": [{"id": "a", "texto": "Michael Feathers"}, {"id": "b", "texto": "Barbara Liskov"},
                  {"id": "c", "texto": "Bertrand Meyer"}, {"id": "d", "texto": "Alan Kay"}],
     "correctas": ["a"], "explicacion": "Feathers ordenó las iniciales hacia 2004.",
     "distractores": {"b": "Formuló la sustitución.", "c": "Formuló abierto/cerrado.", "d": "Acuñó la orientación a objetos."},
     "referencia": "https://en.wikipedia.org/wiki/SOLID",
     "codigo": {"lenguaje": "python", "fuente": "class A: ...\n"}},
    {"id": "L01-002", "tipo": "completar", "dificultad": "baja", "objetivo": "1.1", "enunciado": "Completa el código."},
]


def _tema(raiz: Path):
    t = raiz / "principios-solid"
    for lec in ("01-responsabilidad-unica", "02-abierto-cerrado"):
        (t / "lecciones" / lec).mkdir(parents=True)
        (t / "lecciones" / lec / "README.md").write_text(LECCION.replace("Qué es SOLID", lec), encoding="utf8")
    (t / "lecciones" / "01-responsabilidad-unica" / "ejercicios.yaml").write_text(
        yaml.safe_dump(EJERCICIOS, allow_unicode=True), encoding="utf8")
    (t / "tema.yaml").write_text("slug: principios-solid\ntitulo: Principios SOLID\narea: programacion\nnivel: basico\n"
                                 "requisitos: [tema-planificado]\n", encoding="utf8")
    p = raiz / "patrones-de-diseno"
    (p / "lecciones" / "01-que-son").mkdir(parents=True)
    (p / "lecciones" / "01-que-son" / "README.md").write_text("# Qué son\n", encoding="utf8")
    (p / "tema.yaml").write_text("slug: patrones-de-diseno\ntitulo: Patrones de diseño\narea: programacion\n"
                                 "nivel: intermedio\nrequisitos: [principios-solid]\n", encoding="utf8")
    (t / "glosario.yaml").write_text(
        "- {id: srp, termino: Principio de responsabilidad única, alias: [SRP], categoria: patron, definicion: Un módulo debe tener un único motivo para cambiar.}\n",
        encoding="utf8")


def test_importa_tema_como_modulo_con_lecciones_y_repaso(tmp_path, monkeypatch):
    _tema(tmp_path / "temas")
    destino = tmp_path / "cursos" / "informatica-basica"
    monkeypatch.setattr(sys, "argv", ["x", str(tmp_path / "temas"), "--destino", str(destino)])
    assert ic.main() == 0

    mod = destino / "modulos" / "00-principios-solid"
    assert sorted(p.name for p in mod.iterdir()) == [
        "01-responsabilidad-unica", "02-abierto-cerrado", "glosario.yaml", "repaso.yaml", "tema.yaml"]
    readme = (mod / "01-responsabilidad-unica" / "README.md").read_text(encoding="utf8")
    assert "seccion: 00-principios-solid/02-abierto-cerrado#el-principio" in readme
    repaso = yaml.safe_load((mod / "repaso.yaml").read_text(encoding="utf8"))
    assert [p["id"] for p in repaso] == ["R00-001"]  # el de completar se omite
    p = repaso[0]
    assert p["correctas"] == ["b"] and p["opciones"][1]["texto"] == "Michael Feathers"  # reubicada, con sus distractores
    assert p["distractores"]["a"] == "Formuló la sustitución." and "b" not in p["distractores"]
    assert p["codigo"]["lenguaje"] == "python" and p["dominio"] == 1 and p["tarea"] == "1.1"

    c = Contenido(cargar_manifiesto(destino, RAIZ / "schemas"), RAIZ / "schemas")
    assert not c.avisos
    m = c.modulos["00-principios-solid"]
    assert m.titulo == "Principios SOLID" and m.grupo == "Fundamentos de programación"
    assert [s.titulo for s in m.secciones] == ["01-responsabilidad-unica", "02-abierto-cerrado"]
    assert c.glosario.id_de("SRP") == "srp" and not c.tiene_mapa
    # los requisitos apuntan al módulo importado; los temas solo planificados se descartan
    assert m.requisitos == [] and c.modulos["01-patrones-de-diseno"].requisitos == ["00-principios-solid"]
    assert c.tiene_guia and "m0 --&gt; m1" in c.guia()[0]


def test_anexa_practica_y_conserva_la_numeracion(tmp_path, monkeypatch):
    temas = tmp_path / "temas"
    _tema(temas)
    lec = temas / "principios-solid" / "lecciones" / "01-responsabilidad-unica"
    (lec / "practica.md").write_text("# Práctica: en un contenedor\n\n```bash\n# no es un título\n```\n", encoding="utf8")
    destino = tmp_path / "cursos" / "informatica-basica"
    monkeypatch.setattr(sys, "argv", ["x", str(temas), "--destino", str(destino)])
    assert ic.main() == 0
    texto = (destino / "modulos" / "00-principios-solid" / "01-responsabilidad-unica" / "README.md").read_text(encoding="utf8")
    assert "\n## Práctica: en un contenedor\n" in texto and "\n# no es un título\n" in texto  # el código no se toca

    # un tema nuevo que se ordena antes no renumera los que ya había: toma el siguiente número libre
    nuevo = temas / "algoritmos"
    (nuevo / "lecciones" / "01-complejidad").mkdir(parents=True)
    (nuevo / "lecciones" / "01-complejidad" / "README.md").write_text("# Complejidad\n", encoding="utf8")
    (nuevo / "tema.yaml").write_text("slug: algoritmos\ntitulo: Algoritmos\narea: programacion\nnivel: basico\n", encoding="utf8")
    assert ic.main() == 0
    assert sorted(d.name for d in (destino / "modulos").iterdir()) == [
        "00-principios-solid", "01-patrones-de-diseno", "02-algoritmos"]
    c = Contenido(cargar_manifiesto(destino, RAIZ / "schemas"), RAIZ / "schemas")
    assert list(c.modulos) == ["00-principios-solid", "01-patrones-de-diseno", "02-algoritmos"]


def test_cada_tema_conserva_su_glosario(tmp_path, monkeypatch):
    """Dos temas con el mismo id o alias: cada lección abre la definición del suyo, y de los requisitos solo el término."""
    temas = tmp_path / "temas"
    datos = {
        "redes": ("basico", "", [
            {"id": "puerto", "termino": "Puerto", "categoria": "protocolo", "definicion": "Número que identifica un proceso en red."},
            {"id": "maquina", "termino": "Máquina física", "alias": ["anfitrión"], "categoria": "concepto",
             "definicion": "El ordenador real que ejecuta las demás."}], "El puerto del anfitrión."),
        "hexagonal": ("basico", "", [
            {"id": "puerto", "termino": "Puerto", "categoria": "patron", "definicion": "Interfaz de la aplicación con el exterior."},
            {"id": "mcp", "termino": "Anfitrión MCP", "alias": ["anfitrión"], "categoria": "concepto",
             "definicion": "Aplicación de IA que coordina clientes."}], "El puerto del anfitrión."),
        "vm": ("intermedio", "requisitos: [redes]\n", [
            {"id": "kvm", "termino": "KVM", "categoria": "herramienta", "definicion": "Virtualización dentro del núcleo Linux."}],
            "KVM usa un puerto en el anfitrión."),
    }
    for slug, (nivel, req, glos, texto) in datos.items():
        (temas / slug / "lecciones" / "01-uno").mkdir(parents=True)
        (temas / slug / "tema.yaml").write_text(f"slug: {slug}\ntitulo: {slug}\narea: programacion\nnivel: {nivel}\n{req}", encoding="utf8")
        (temas / slug / "glosario.yaml").write_text(yaml.safe_dump(glos, allow_unicode=True), encoding="utf8")
        diagrama = f"```mermaid\nflowchart LR\n    A[\"Caja\"]\n```\n\n```nodos\nA:\n  concepto: {glos[0]['id']}\n```\n"
        (temas / slug / "lecciones" / "01-uno" / "README.md").write_text(f"# Uno\n\n{texto}\n\n{diagrama}", encoding="utf8")
    destino = tmp_path / "cursos" / "informatica-basica"
    monkeypatch.setattr(sys, "argv", ["x", str(temas), "--destino", str(destino)])
    assert ic.main() == 0
    c = Contenido(cargar_manifiesto(destino, RAIZ / "schemas"), RAIZ / "schemas")
    assert not c.avisos and not glosario.validar(destino, RAIZ / "schemas")
    assert not diagramas.validar(destino, RAIZ / "schemas", estilo=False)

    def leccion(slug):
        modulo = next(m for m in c.modulos if m.endswith(f"-{slug}"))
        _, ids, cajas = c.seccion(modulo, "01-uno")
        return ids, c.datos_pagina(ids, cajas, modulo)

    ids, datos_redes = leccion("redes")
    assert ids == {"puerto", "maquina"}
    assert datos_redes["conceptos"]["puerto"]["texto"].startswith("Número")
    assert datos_redes["diagramas"]["0"]["A"]["texto"].startswith("Número")
    ids, datos_hex = leccion("hexagonal")
    assert ids == {"puerto", "mcp"} and datos_hex["conceptos"]["puerto"]["texto"].startswith("Interfaz")
    assert datos_hex["diagramas"]["0"]["A"]["texto"].startswith("Interfaz")
    ids, datos_vm = leccion("vm")  # del requisito (redes) hereda el término «Puerto», pero no el alias «anfitrión»
    assert ids == {"kvm", "puerto"} and datos_vm["conceptos"]["puerto"]["texto"].startswith("Número")


def _mc(enunciado: str, ident: str) -> dict:
    return {**EJERCICIOS[0], "id": ident, "enunciado": enunciado}


def test_conserva_los_ids_al_anadir_y_retirar_ejercicios(tmp_path, monkeypatch):
    """Los intentos guardan los ids: una lección nueva o un ejercicio retirado no deben mover los demás."""
    temas = tmp_path / "temas"
    _tema(temas)
    lecciones = temas / "principios-solid" / "lecciones"
    uno = lecciones / "01-responsabilidad-unica" / "ejercicios.yaml"
    uno.write_text(yaml.safe_dump([_mc("Pregunta A", "L01-001"), _mc("Pregunta B", "L01-002")], allow_unicode=True),
                   encoding="utf8")
    destino = tmp_path / "cursos" / "informatica-basica"
    monkeypatch.setattr(sys, "argv", ["x", str(temas), "--destino", str(destino)])

    def ids():
        modulo = next(d for d in (destino / "modulos").iterdir() if d.name.endswith("principios-solid"))
        return {p["enunciado"]: p["id"] for p in yaml.safe_load((modulo / "repaso.yaml").read_text(encoding="utf8"))}

    assert ic.main() == 0
    antes = ids()
    assert sorted(antes.values()) == [antes["Pregunta A"][:-3] + "001", antes["Pregunta A"][:-3] + "002"]
    # Se retira A y una lección anterior en el orden gana una pregunta nueva: B conserva su id y C toma el siguiente libre.
    uno.write_text(yaml.safe_dump([_mc("Pregunta B", "L01-001")], allow_unicode=True), encoding="utf8")
    (lecciones / "02-abierto-cerrado" / "ejercicios.yaml").write_text(
        yaml.safe_dump([_mc("Pregunta C", "L02-001")], allow_unicode=True), encoding="utf8")
    assert ic.main() == 0
    despues = ids()
    assert despues["Pregunta B"] == antes["Pregunta B"]
    assert despues["Pregunta C"].endswith("003") and "Pregunta A" not in despues


def test_enunciados_genericos_con_codigo_distinto_no_son_repetidos(tmp_path, monkeypatch):
    temas = tmp_path / "temas"
    _tema(temas)
    uno = temas / "principios-solid" / "lecciones" / "01-responsabilidad-unica" / "ejercicios.yaml"
    a = _mc("¿Qué imprime este código?", "L01-001")
    b = {**_mc("¿Qué imprime  este código?", "L01-002"), "codigo": {"lenguaje": "python", "fuente": "print(2)\n"}}
    uno.write_text(yaml.safe_dump([a, b, {**a, "id": "L01-003"}], allow_unicode=True), encoding="utf8")
    destino = tmp_path / "cursos" / "informatica-basica"
    monkeypatch.setattr(sys, "argv", ["x", str(temas), "--destino", str(destino)])
    assert ic.main() == 0
    modulo = next(d for d in (destino / "modulos").iterdir() if d.name.endswith("principios-solid"))
    repaso = yaml.safe_load((modulo / "repaso.yaml").read_text(encoding="utf8"))
    assert len(repaso) == 2  # el tercero sí repite enunciado y código
