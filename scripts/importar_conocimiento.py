"""Importa la biblioteca de conocimiento (temas/<slug>/lecciones/...) como el curso cursos/informatica-basica.

Cada área de la biblioteca es un dominio; cada tema, un módulo; cada lección, una sección del módulo. Los ejercicios
pasan al banco de repaso del módulo y los glosarios de los temas se unen en el glosario del curso. Los de tipo
«completar» se numeran al final de cada módulo, para no cambiar el id de los demás (los intentos los guardan). Los autores
citados se copian con sus fotos solo si tienen licencia libre, porque este repositorio es público.

Uso: python scripts/importar_conocimiento.py RUTA/A/conocimiento/src/temas [--destino cursos/informatica-basica]
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

RAIZ = Path(__file__).resolve().parent.parent

AREAS = (  # orden de presentación y nombre visible de cada área de la biblioteca
    ("programacion", "Fundamentos de programación"),
    ("lenguajes", "Lenguajes de programación"),
    ("arquitectura", "Arquitectura de software"),
    ("datos", "Datos"),
    ("redes", "Redes y protocolos"),
    ("seguridad", "Seguridad"),
    ("plataformas", "Plataformas y DevOps"),
    ("practicas", "Prácticas de desarrollo"),
    ("ia", "Inteligencia artificial"),
)
NIVELES = {"basico": 0, "intermedio": 1, "avanzado": 2}
CATEGORIAS = {"herramienta": "tecnica", "lenguaje": "concepto", "patron": "tecnica", "protocolo": "concepto"}
CAMPOS_PREGUNTA = ("tipo", "dificultad", "enunciado", "codigo", "huecos", "prompts", "opciones", "correctas", "explicacion",
                   "distractores", "referencia")


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))


def volcar(ruta: Path, datos) -> None:
    ruta.write_text(yaml.dump(datos, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=120), encoding="utf8")


def pesos(cuentas: list[int]) -> list[int]:
    """Pesos enteros proporcionales al número de temas que suman exactamente 100."""
    total = sum(cuentas)
    p = [max(1, round(100 * n / total)) for n in cuentas]
    p[p.index(max(p))] += 100 - sum(p)
    return p


def reubicar(p: dict, destino: int) -> None:
    """Pone la respuesta correcta de una pregunta de opción única en la posición `destino` (intercambio de textos)."""
    ops = p["opciones"]
    i = next(k for k, o in enumerate(ops) if o["id"] == p["correctas"][0])
    j = destino % len(ops)
    if i == j:
        return
    a, b = ops[i]["id"], ops[j]["id"]
    ops[i]["texto"], ops[j]["texto"] = ops[j]["texto"], ops[i]["texto"]
    p["correctas"] = [b]
    d = p.get("distractores")
    if d:
        da, db = d.pop(a, None), d.pop(b, None)
        if db is not None:
            d[a] = db
        if da is not None:
            d[b] = da
        p["distractores"] = dict(sorted(d.items()))


EXTRAS = ("ejemplos.md", "errores.md", "practica.md")


def bajar_encabezados(texto: str) -> str:
    """Baja un nivel los encabezados (# -> ##) fuera de los bloques de código, para anexar un fichero a la lección."""
    salida, en_bloque = [], False
    for linea in texto.splitlines():
        if linea.lstrip().startswith("```"):
            en_bloque = not en_bloque
        elif not en_bloque and re.match(r"#{1,5} ", linea):
            linea = "#" + linea
        salida.append(linea)
    return "\n".join(salida) + "\n"


LICENCIA_LIBRE = re.compile(r"^(CC BY(-SA)? \d|CC0|Licencia de Tcl/Tk|Copyrighted free use)")


def importar_autores(origen: Path, destino: Path) -> int:
    """Copia autores.yaml y las fotos con licencia libre; el resto de autores se muestra con sus iniciales."""
    f = origen / "autores.yaml"
    if not f.is_file():
        return 0
    autores = yaml.safe_load(f.read_text(encoding="utf8")) or []
    carpeta = destino / "autores"
    if carpeta.exists():
        shutil.rmtree(carpeta)
    for a in autores:
        foto = a.get("foto")
        if foto and LICENCIA_LIBRE.match(foto["licencia"]):
            carpeta.mkdir(exist_ok=True)
            shutil.copyfile(origen / "autores" / foto["fichero"], carpeta / foto["fichero"])
        else:
            a.pop("foto", None)
    volcar(destino / "autores.yaml", autores)
    return len(autores)


def clave_pregunta(p: dict) -> str:
    """Identidad de una pregunta: su enunciado y su código, normalizados. Solo el enunciado no basta: hay enunciados
    genéricos («¿Qué imprime este código?») con códigos distintos."""
    fuente = (p.get("codigo") or {}).get("fuente") or ""
    return " ".join(p["enunciado"].lower().split()) + "\n" + " ".join(fuente.split())


def ids_de_repaso(fichero: Path) -> dict[str, str]:
    """Clave (enunciado y código) -> id de cada pregunta de un banco de repaso ya importado (vacío si no existe)."""
    if not fichero.is_file():
        return {}
    return {clave_pregunta(p): p["id"] for p in yaml.safe_load(fichero.read_text(encoding="utf8")) or []
            if p.get("enunciado") and p.get("id")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("origen", type=Path)
    ap.add_argument("--destino", type=Path, default=RAIZ / "cursos" / "informatica-basica")
    args = ap.parse_args()

    temas = []
    for f in sorted(args.origen.glob("*/tema.yaml")):
        t = yaml.safe_load(f.read_text(encoding="utf8"))
        t["_dir"] = f.parent
        temas.append(t)
    orden_area = {a: i for i, (a, _) in enumerate(AREAS)}
    desconocidas = {t["area"] for t in temas} - set(orden_area)
    if desconocidas:
        print(f"Áreas sin nombre en AREAS: {sorted(desconocidas)}", file=sys.stderr)
        return 1
    temas.sort(key=lambda t: (orden_area[t["area"]], NIVELES.get(t.get("nivel"), 9), t["titulo"]))
    areas = [(a, n) for a, n in AREAS if any(t["area"] == a for t in temas)]
    dominio_de = {a: i + 1 for i, (a, _) in enumerate(areas)}

    validador = Draft202012Validator(json.loads((RAIZ / "schemas" / "pregunta.schema.json").read_text(encoding="utf8")))
    destino: Path = args.destino
    previos = [d for d in (destino / "modulos").iterdir() if re.match(r"\d\d-", d.name)] if (destino / "modulos").is_dir() else []
    ids_previos = {d.name.split("-", 1)[1]: ids_de_repaso(d / "repaso.yaml") for d in previos}
    if (destino / "modulos").exists():
        shutil.rmtree(destino / "modulos")
    (destino / "modulos").mkdir(parents=True)

    glosario: dict[str, dict] = {}
    nombres: dict[str, str] = {}  # término o alias en minúsculas -> id de la entrada
    repetidas, invalidas, total = 0, [], 0
    enunciados: set[str] = set()
    # Cada tema conserva el número que ya tenía (el progreso de lectura se guarda por módulo) y los nuevos toman los
    # siguientes libres; la consola los ordena por área para el índice.
    numero = {d.name.split("-", 1)[1]: int(d.name[:2]) for d in previos}
    for t in temas:
        if t["slug"] not in numero:
            numero[t["slug"]] = max(numero.values(), default=-1) + 1
    modulo_de = {t["slug"]: f"{numero[t['slug']]:02d}-{t['slug']}" for t in temas}
    for t in temas:
        n = numero[t["slug"]]
        mod = destino / "modulos" / modulo_de[t["slug"]]
        mod.mkdir()
        requisitos = [modulo_de[r] for r in t.get("requisitos") or () if r in modulo_de]  # los planificados no existen aún
        datos = {"titulo": t["titulo"], "area": dict(areas)[t["area"]], "nivel": t.get("nivel"),
                 "resumen": t.get("resumen"), "requisitos": requisitos}
        datos |= {k: t[k] for k in ("estado", "etiquetas", "fuentes") if t.get(k)}
        volcar(mod / "tema.yaml", datos)
        # Cada pregunta conserva el id que ya tenía (por su enunciado y su código): los intentos lo guardan. Las nuevas toman los
        # números siguientes al mayor usado, y los de preguntas retiradas no se reutilizan.
        previos_tema = ids_previos.get(t["slug"], {})
        seq = max((int(i[-3:]) for i in previos_tema.values()), default=0)
        repaso, completar = [], []

        def numero_de(e) -> int:
            nonlocal seq
            anterior = previos_tema.get(clave_pregunta(e))
            if anterior:
                return int(anterior[-3:])
            seq += 1
            return seq

        for lec in sorted(p for p in (t["_dir"] / "lecciones").iterdir() if p.is_dir()):
            (mod / lec.name).mkdir()
            texto = (lec / "README.md").read_text(encoding="utf8")
            for extra in EXTRAS:  # ejemplos, errores y práctica van detrás de la teoría, en la misma sección
                if (lec / extra).is_file():
                    texto = texto.rstrip("\n") + "\n\n" + bajar_encabezados((lec / extra).read_text(encoding="utf8"))
            # enlaces de cajas: «lección/teoria» (o ejemplos, errores, practica) -> «módulo/lección»
            texto = re.sub(r"^(\s*seccion:\s*)([a-z0-9-]+)/(?:teoria|ejemplos|errores|practica)\b",
                           lambda m: f"{m.group(1)}{mod.name}/{m.group(2)}", texto, flags=re.M)
            (mod / lec.name / "README.md").write_text(texto, encoding="utf8")
            ej = lec / "ejercicios.yaml"
            for e in (yaml.safe_load(ej.read_text(encoding="utf8")) or []) if ej.is_file() else []:
                clave = clave_pregunta(e)
                if clave in enunciados:  # la misma pregunta en otro tema
                    repetidas += 1
                    continue
                enunciados.add(clave)
                if e.get("tipo") == "completar":
                    completar.append((lec.name, e))
                    continue
                num = numero_de(e)
                p = {"id": f"R{n:02d}-{num:03d}", "dominio": dominio_de[t["area"]], "tarea": str(e["objetivo"])}
                p |= {k: e[k] for k in CAMPOS_PREGUNTA if k in e}
                if p["tipo"] == "multiple_choice":
                    reubicar(p, num)
                errs = list(validador.iter_errors(p))
                if errs:
                    invalidas.append(f"{t['slug']}/{lec.name}/{e.get('id')}: {errs[0].message}")
                    continue
                repaso.append(p)
        for leccion, e in completar:
            num = numero_de(e)
            p = {"id": f"R{n:02d}-{num:03d}", "dominio": dominio_de[t["area"]], "tarea": str(e["objetivo"])}
            p |= {k: e[k] for k in CAMPOS_PREGUNTA if k in e}
            errs = list(validador.iter_errors(p))
            if errs:
                invalidas.append(f"{t['slug']}/{leccion}/{e.get('id')}: {errs[0].message}")
                continue
            repaso.append(p)
        if repaso:
            volcar(mod / "repaso.yaml", repaso)
        total += len(repaso)
        g = t["_dir"] / "glosario.yaml"
        propio = (yaml.safe_load(g.read_text(encoding="utf8")) or []) if g.is_file() else []
        for entrada in propio:
            entrada["categoria"] = CATEGORIAS.get(entrada["categoria"], entrada["categoria"])
        if propio:  # las lecciones usan el glosario de su tema; el del curso los une para la página «Glosario»
            volcar(mod / "glosario.yaml", propio)
        for entrada in propio:
            if entrada["id"] in glosario:
                continue
            previo = nombres.get(entrada["termino"].lower())
            if previo:  # el mismo término en otro tema: se queda la primera entrada
                continue
            alias = [a for a in entrada.get("alias") or () if a.lower() not in nombres]
            entrada.pop("alias", None)
            if alias:
                entrada["alias"] = alias
            glosario[entrada["id"]] = entrada
            for nombre in (entrada["termino"], *alias):
                nombres[nombre.lower()] = entrada["id"]

    cuentas = [sum(t["area"] == a for t in temas) for a, _ in areas]
    volcar(destino / "curso.yaml", {
        "slug": destino.name, "titulo": "Informática Básica", "proveedor": "Temario propio",
        "idioma": "es-ES",
        "dominios": [{"id": dominio_de[a], "nombre": nombre, "peso": w} for (a, nombre), w in zip(areas, pesos(cuentas))],
    })
    volcar(destino / "glosario.yaml", sorted(glosario.values(), key=lambda e: e["id"]))

    print(f"{len(temas)} temas, {sum(len([d for d in (t['_dir'] / 'lecciones').iterdir() if d.is_dir()]) for t in temas)} "
          f"lecciones, {total} preguntas de repaso, {len(glosario)} términos de glosario")
    print(f"Omitidos {repetidas} ejercicios repetidos en otro tema")
    print(f"{importar_autores(args.origen, destino)} autores")
    for i in invalidas:
        print(f"Omitido por no cumplir el esquema de pregunta: {i}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
