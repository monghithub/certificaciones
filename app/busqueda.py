"""Búsqueda de texto en la teoría y el glosario de un curso (sin las preguntas, para no desvelar respuestas)."""
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from html import escape

from curso.anclas import ENCABEZADO, GeneradorAnclas

MAX_CONSULTA = 100
MAX_RESULTADOS = 50
FRAGMENTO = 160
_BLOQUE_OCULTO = re.compile(r"^```(?:mermaid|nodos)\b.*?^```\s*$", re.M | re.S)
_ENLACE = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
_HTML = re.compile(r"<[^>]+>")
_MARCAS = re.compile(r"[*_`>|#~]+")
# Palabras vacías: no deciden si un apartado coincide ni cuentan para ordenar (salvo que la consulta solo tenga estas).
VACIAS = {"a", "al", "de", "del", "el", "en", "la", "las", "lo", "los", "o", "para", "por", "que", "se", "su", "un", "una", "y",
          "the", "of", "and", "to", "in", "for", "on"}


@lru_cache(maxsize=512)
def _patron(w: str) -> re.Pattern:
    """Coincidencia al principio de palabra (admite plurales y derivados); las palabras cortas, enteras."""
    return re.compile(r"(?<!\w)" + re.escape(w) + (r"(?!\w)" if len(w) <= 3 else ""))


def normalizar(texto: str) -> str:
    """Minúsculas y sin tildes, conservando la longitud carácter a carácter (para resaltar en el texto original)."""
    salida = []
    for ch in texto:
        base = unicodedata.normalize("NFD", ch)[0]
        salida.append(base.lower() if len(base.lower()) == 1 else base)
    return "".join(salida)


def texto_plano(markdown: str) -> str:
    t = _BLOQUE_OCULTO.sub(" ", markdown)
    t = _ENLACE.sub(r"\1", t)
    t = _HTML.sub(" ", t)
    t = _MARCAS.sub(" ", t)
    return re.sub(r"\s+", " ", t).strip()


@dataclass
class Apartado:
    modulo: str
    modulo_titulo: str
    seccion: str
    seccion_titulo: str
    ancla: str
    ruta: list[str]  # encabezados desde el título del documento hasta este
    texto: str
    norm: str
    norm_titulo: str


def indexar(contenido) -> list[Apartado]:
    """Un apartado por encabezado de cada sección de cada módulo, con el ancla que le pone la consola."""
    apartados = []
    for mod in contenido.modulos.values():
        for sec in mod.secciones:
            try:
                md = sec.ruta.read_text(encoding="utf8")
            except OSError:
                continue
            gen, pila, actual, lineas, en_codigo = GeneradorAnclas(), [], None, [], False

            def cerrar():
                if actual:
                    texto = texto_plano("\n".join(lineas))
                    titulo = actual[1][-1]
                    apartados.append(Apartado(mod.id, mod.titulo, sec.id, sec.titulo, actual[0], actual[1], texto,
                                              normalizar(texto), normalizar(titulo)))

            for linea in md.splitlines():
                if linea.lstrip().startswith("```"):
                    en_codigo = not en_codigo
                m = None if en_codigo else ENCABEZADO.match(linea)
                if m:
                    cerrar()
                    nivel, titulo = len(m.group(1)), texto_plano(m.group(2))
                    pila = [p for p in pila if p[0] < nivel] + [(nivel, titulo)]
                    actual, lineas = (gen.unica(m.group(2)), [t for _, t in pila]), []
                else:
                    lineas.append(linea)
            cerrar()
    return apartados


def _formas(consulta: str, glosario) -> list[list[str]]:
    """La consulta y, si coincide con un término o un alias del glosario, sus demás nombres (cada forma, en palabras)."""
    nq = normalizar(consulta).strip()
    formas = [nq]
    for g in glosario:
        if not g:
            continue
        for e in g.entradas.values():
            nombres = [normalizar(n) for n in e.nombres]
            if nq in nombres:
                formas += [n for n in nombres if n not in formas]
    salida = []
    for f in formas:
        palabras = f.split()
        utiles = [w for w in palabras if w not in VACIAS] or palabras
        if utiles:
            salida.append(utiles)
    return salida


def _fragmento(ap: Apartado, palabras: list[str]) -> str:
    pos = min((m.start() for w in palabras if (m := _patron(w).search(ap.norm))), default=0)
    ini = max(0, pos - FRAGMENTO // 3)
    fin = min(len(ap.texto), ini + FRAGMENTO)
    trozo, ntrozo = ap.texto[ini:fin], ap.norm[ini:fin]
    marcas = []
    for w in palabras:
        marcas += [(m.start(), m.end()) for m in _patron(w).finditer(ntrozo)]
    html, ult = [], 0
    for a, b in sorted(marcas):
        if a < ult:
            continue
        html += [escape(trozo[ult:a]), "<mark>", escape(trozo[a:b]), "</mark>"]
        ult = b
    html.append(escape(trozo[ult:]))
    return ("…" if ini else "") + "".join(html) + ("…" if fin < len(ap.texto) else "")


def buscar(contenido, consulta: str) -> tuple[list, list[dict]]:
    """(entradas del glosario, apartados) que contienen todas las palabras de la consulta o de uno de sus sinónimos."""
    consulta = (consulta or "").strip()[:MAX_CONSULTA]
    if not consulta:
        return [], []
    formas = _formas(consulta, [contenido.glosario])
    entradas = []
    if contenido.glosario:
        for e in contenido.glosario:
            texto = normalizar(" ".join((*e.nombres, e.definicion)))
            if any(all(_patron(w).search(texto) for w in f) for f in formas):
                entradas.append(e)
    resultados = []
    for orden, ap in enumerate(contenido.indice_busqueda()):
        forma = next((f for f in formas if all(_patron(w).search(ap.norm) or _patron(w).search(ap.norm_titulo) for w in f)), None)
        if not forma:
            continue
        en_titulo = all(_patron(w).search(ap.norm_titulo) for w in forma)
        veces = sum(len(_patron(w).findall(ap.norm)) for w in forma)
        resultados.append(((not en_titulo, -veces, orden), ap, forma))
    resultados.sort(key=lambda r: r[0])
    base = f"/c/{contenido.manifiesto.slug}"
    salida = [{"modulo": ap.modulo_titulo, "seccion": ap.seccion_titulo, "ruta": ap.ruta,
               "url": f"{base}/modulo/{ap.modulo}/{ap.seccion}#{ap.ancla}", "fragmento": _fragmento(ap, forma)}
              for _, ap, forma in resultados[:MAX_RESULTADOS]]
    return entradas, salida
