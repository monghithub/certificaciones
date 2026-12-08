"""Validación de los diagramas con estilo editorial (Informática Básica, antes la biblioteca de conocimiento).

Se activa con `diagramas: editorial` en `curso.yaml`. El estilo de los demás cursos está en `diagramas.py`.

Reglas (ver AGENTS.md):
  * tipos admitidos: `flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `erDiagram` y `classDiagram`;
  * `flowchart`: sin `classDef`; cada nodo y subgrupo con etiqueta entre comillas que **no** empieza por emoji;
    cada nodo con una clase semántica (`class A,B tipo`) y, como mucho en 2 nodos, la clase extra `foco`;
  * justo después del diagrama hay un bloque ```nodos con la información de **cada** caja: nodos y subgrupos del
    flowchart, participantes de la secuencia, estados, entidades o clases.
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from . import glosario as glosario_mod
from .anclas import anclas_de

CLASES = ("idea", "componente", "capa", "actor", "dato", "proceso", "servicio", "accion", "aviso", "decision")
FOCO, MAX_FOCOS = "foco", 2
TIPOS = {"flowchart": "flowchart", "sequenceDiagram": "secuencia", "stateDiagram-v2": "estados", "erDiagram": "er",
         "classDiagram": "clases"}
CAMPOS_CAJA = {"concepto", "titulo", "texto", "usar_cuando", "no_usar_cuando", "enlaces", "seccion"}

_FENCE = re.compile(r"^(\s*)(`{3,})\s*([\w-]*)\s*$")
_ABRE = r"(?:\(\[|\[\(|\(\(|\[\[|\{\{|\[/|\[\\|\[|\(|\{)"  # incluye trapecios [/ … \] y [\ … /]
_CIERRA = r"(?:\]\)|\)\]|\)\)|\]\]|\}\}|/\]|\\\]|\]|\)|\})"
_NODO = re.compile(rf'(?<![\w|"-])([A-Za-z_][\w-]*)\s*{_ABRE}\s*"([^"]*)"\s*{_CIERRA}')
_SUBGRUPO = re.compile(r'^\s*subgraph\s+([A-Za-z_][\w-]*)\s*\[\s*"([^"]*)"\s*\]\s*$')
_SUBGRUPO_SIN_ETIQUETA = re.compile(r"^\s*subgraph\s+([A-Za-z_][\w-]*)\s*$")
_CLASE = re.compile(r"^\s*class\s+([\w,\s-]+?)\s+([\w-]+)\s*;?\s*$")
_FLECHA = re.compile(r"(?:<?[-=]{2,}[->ox]?|<?-\.+-?[>ox]?)")
_PALABRAS = {"end", "direction", "subgraph", "class", "flowchart", "graph", "TB", "TD", "BT", "RL", "LR", "style", "linkStyle", "click"}


@dataclass
class Diagrama:
    indice: int
    linea: int
    codigo: str
    info_texto: str | None = None
    errores: list[str] = field(default_factory=list)
    nodos: dict[str, str] = field(default_factory=dict)       # id -> etiqueta
    subgrupos: dict[str, str] = field(default_factory=dict)
    clases: dict[str, str] = field(default_factory=dict)       # id -> clase semántica
    focos: set[str] = field(default_factory=set)
    tipo: str = ""


def es_emoji(c: str) -> bool:
    o = ord(c)
    return 0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or 0x2B00 <= o <= 0x2BFF or 0x2300 <= o <= 0x23FF or 0x2190 <= o <= 0x21FF or o in (0x00A9, 0x00AE, 0x203C, 0x2049, 0x2122, 0x2139)


def _bloques(texto: str):
    """Bloques de código del Markdown: (info, contenido, línea de apertura (1), línea de cierre (1))."""
    resultado, lineas, i = [], texto.splitlines(), 0
    while i < len(lineas):
        m = _FENCE.match(lineas[i])
        if m:
            valla, info, ini, cuerpo = m.group(2), m.group(3), i, []
            i += 1
            while i < len(lineas) and not re.match(rf"^\s*{valla}\s*$", lineas[i]):
                cuerpo.append(lineas[i])
                i += 1
            resultado.append((info, "\n".join(cuerpo), ini + 1, i + 1))
        i += 1
    return resultado


def extraer(texto: str) -> list[Diagrama]:
    """Diagramas Mermaid del documento con su bloque `nodos` si va inmediatamente detrás (solo líneas en blanco entre ambos)."""
    lineas = texto.splitlines()
    bloques = _bloques(texto)
    diagramas = []
    for k, (info, cuerpo, ini, fin) in enumerate(bloques):
        if info != "mermaid":
            continue
        d = Diagrama(indice=len(diagramas) + 1, linea=ini, codigo=cuerpo)
        if k + 1 < len(bloques) and bloques[k + 1][0] == "nodos":
            entre = lineas[fin: bloques[k + 1][2] - 1]
            if all(not l.strip() for l in entre):
                d.info_texto = bloques[k + 1][1]
        _analizar(d)
        diagramas.append(d)
    return diagramas


def _analizar(d: Diagrama):
    lineas = [l for l in d.codigo.splitlines() if l.strip() and not l.strip().startswith("%%")]
    if not lineas:
        d.errores.append("diagrama vacío")
        return
    cabecera = lineas[0].split()[0]
    if cabecera not in TIPOS:
        d.errores.append(f"tipo de diagrama no admitido «{cabecera}» (se admiten: {', '.join(TIPOS)})")
        return
    d.tipo = TIPOS[cabecera]
    if "://" in d.codigo:
        d.errores.append("no pongas URL con esquema (http://…) en el diagrama: Mermaid las convierte en enlaces que no "
                         "sabe dibujar; escribe solo el host o la ruta, o pon el enlace en el bloque «nodos»")
    if d.tipo != "flowchart":
        _ANALIZADORES[d.tipo](d, lineas[1:])
        return
    declarados: set[str] = set()
    for l in lineas[1:]:
        if l.strip().startswith("classDef"):
            d.errores.append("no se permite «classDef»: el color se asigna con «class A,B tipo»")
            continue
        m = _SUBGRUPO.match(l)
        if m:
            d.subgrupos[m.group(1)] = m.group(2)
            continue
        m = _SUBGRUPO_SIN_ETIQUETA.match(l)
        if m:
            d.subgrupos[m.group(1)] = ""
            continue
        m = _CLASE.match(l)
        if m:
            for i in re.split(r"[,\s]+", m.group(1).strip()):
                if not i:
                    continue
                if m.group(2) == FOCO:
                    d.focos.add(i)
                elif i in d.clases and d.clases[i] != m.group(2):
                    d.errores.append(f"«{i}» tiene dos clases semánticas («{d.clases[i]}» y «{m.group(2)}»)")
                else:
                    d.clases[i] = m.group(2)
            continue
        for nid, etiqueta in _NODO.findall(l):
            d.nodos.setdefault(nid, etiqueta)
            declarados.add(nid)
    # nodos citados en una flecha sin haber declarado su etiqueta
    for l in lineas[1:]:
        if not _FLECHA.search(l) or _SUBGRUPO.match(l) or _CLASE.match(l):
            continue
        sin = _NODO.sub(lambda m: m.group(1), l)
        sin = re.sub(r"\|[^|]*\|", " ", sin)
        for parte in _FLECHA.split(sin):
            for nid in re.findall(r"(?<![\w-])[A-Za-z_][\w-]*", parte.replace("&", " ")):
                if nid not in d.nodos and nid not in d.subgrupos and nid not in _PALABRAS:
                    d.nodos.setdefault(nid, "")


# ------------------------------------------------------------------ otros tipos: ids de las cajas pulsables
_ID = r"[A-Za-z_][\w-]*"
_SEC_PARTICIPANTE = re.compile(rf"^\s*(?:participant|actor)\s+({_ID})(?:\s+as\s+.+)?\s*$")
_SID = r"[A-Za-z_]\w*"  # en las secuencias el guion forma parte de la flecha
_SEC_MENSAJE = re.compile(rf"^\s*({_SID})\s*(?:<<)?-{{1,2}}(?:>>|>|x|\)|)\s*[+-]?\s*({_SID})\s*:")
_SEC_IGNORAR = re.compile(r"^\s*(?:note|loop|alt|else|opt|par|and|critical|break|rect|end|autonumber|activate|deactivate|box|title)\b", re.I)


def _secuencia(d: Diagrama, lineas: list[str]):
    declarados = set()
    for l in lineas:
        m = _SEC_PARTICIPANTE.match(l)
        if m:
            d.nodos.setdefault(m.group(1), "")
            declarados.add(m.group(1))
    for l in lineas:
        if _SEC_IGNORAR.match(l) or _SEC_PARTICIPANTE.match(l):
            continue
        m = _SEC_MENSAJE.match(l)
        if m:
            for nid in m.groups():
                if nid not in declarados:
                    declarados.add(nid)
                    d.errores.append(f"el participante «{nid}» no está declarado (añade «participant {nid} as Nombre»)")


_EST_TRANSICION = re.compile(rf"^\s*(\[\*\]|{_ID})\s*-->\s*(\[\*\]|{_ID})\s*(?::.*)?$")
_EST_DECLARADO = re.compile(rf"^\s*state\s+(?:\"[^\"]*\"\s+as\s+)?({_ID})\b")
_EST_DESCRIPCION = re.compile(rf"^\s*({_ID})\s*:\s*\S")
_EST_IGNORAR = re.compile(r"^\s*(?:note|end note|direction|classDef|class|style|\}|--)\b", re.I)


def _estados(d: Diagrama, lineas: list[str]):
    for l in lineas:
        if _EST_IGNORAR.match(l):
            continue
        m = _EST_TRANSICION.match(l)
        if m:
            for nid in m.groups():
                if nid != "[*]":
                    d.nodos.setdefault(nid, "")
            continue
        m = _EST_DECLARADO.match(l) or _EST_DESCRIPCION.match(l)
        if m and m.group(1) != "state":
            d.nodos.setdefault(m.group(1), "")


_ER_RELACION = re.compile(rf"^\s*({_ID})\s+[|}}o][|o]?(?:--|\.\.)[|o]?[|{{o]\s+({_ID})\s*:")
_ER_BLOQUE = re.compile(rf"^\s*({_ID})\s*(?:\[[^\]]*\])?\s*\{{\s*$")


def _er(d: Diagrama, lineas: list[str]):
    dentro = False
    for l in lineas:
        if dentro:
            dentro = l.strip() != "}"
            continue
        m = _ER_BLOQUE.match(l)
        if m:
            d.nodos.setdefault(m.group(1), "")
            dentro = True
            continue
        m = _ER_RELACION.match(l)
        if m:
            for nid in m.groups():
                d.nodos.setdefault(nid, "")


_CL_CLASE = re.compile(rf"^\s*class\s+({_ID})(?:~[^~]*~)?(?:\s*\[[^\]]*\])?\s*\{{?\s*$")
_CL_RELACION = re.compile(rf'^\s*({_ID})\s*(?:"[^"]*"\s*)?(?:<\|--|\*--|o--|-->|--|\.\.>|\.\.\|>|\.\.|<--|--\*|--o|--\|>|<\.\.|<\|\.\.)\s*(?:"[^"]*"\s*)?({_ID})\s*(?::.*)?$')


def _clases(d: Diagrama, lineas: list[str]):
    dentro = False
    for l in lineas:
        if dentro:
            dentro = l.strip() != "}"
            continue
        m = _CL_CLASE.match(l)
        if m:
            d.nodos.setdefault(m.group(1), "")
            dentro = l.rstrip().endswith("{")
            continue
        m = _CL_RELACION.match(l)
        if m:
            for nid in m.groups():
                d.nodos.setdefault(nid, "")


_ANALIZADORES = {"secuencia": _secuencia, "estados": _estados, "er": _er, "clases": _clases}


def _comprobar_estilo(d: Diagrama):
    if d.tipo != "flowchart":
        return
    for nid, etiqueta in {**d.nodos, **d.subgrupos}.items():
        if not etiqueta:
            d.errores.append(f"«{nid}» no tiene etiqueta entre comillas (declárala como {nid}[\"<b>Texto</b>\"])")
        elif es_emoji(etiqueta.lstrip()[:1] or " "):
            d.errores.append(f"la etiqueta de «{nid}» no debe empezar por un emoji («{etiqueta[:30]}»): el estilo lo da la clase semántica")
    for nid in sorted(d.focos):
        if nid not in d.nodos:
            d.errores.append(f"«class … foco» se aplica a «{nid}», que no es un nodo del diagrama")
    if len(d.focos) > MAX_FOCOS:
        d.errores.append(f"hay {len(d.focos)} nodos con «foco»; como mucho {MAX_FOCOS}: el acento solo funciona si es escaso")
    for nid in d.nodos:
        c = d.clases.get(nid)
        if c is None:
            d.errores.append(f"el nodo «{nid}» no tiene clase semántica (usa «class {nid} {'|'.join(CLASES[:3])}|…»)")
    for nid, c in d.clases.items():
        if nid not in d.nodos and nid not in d.subgrupos:
            d.errores.append(f"«class» se aplica a «{nid}», que no existe en el diagrama")
        elif c not in CLASES:
            d.errores.append(f"clase «{c}» no válida para «{nid}» (permitidas: {', '.join(CLASES)})")


def _url_https(u) -> bool:
    return isinstance(u, str) and re.fullmatch(r"https://\S+", u) is not None


def _comprobar_info(d: Diagrama, glos, carpeta: Path):
    cajas = {**d.nodos, **d.subgrupos}
    if not cajas:
        return
    if d.info_texto is None:
        d.errores.append("falta el bloque ```nodos inmediatamente después del diagrama, con la información de cada caja")
        return
    try:
        info = yaml.safe_load(d.info_texto)
    except yaml.YAMLError as e:
        d.errores.append(f"el bloque «nodos» no es YAML válido ({str(e).splitlines()[0]})")
        return
    if not isinstance(info, dict):
        d.errores.append("el bloque «nodos» debe ser un mapa «id: información»")
        return
    for nid in cajas:
        if nid not in info:
            d.errores.append(f"la caja «{nid}» no tiene información en el bloque «nodos»")
    for nid, e in info.items():
        if nid not in cajas:
            d.errores.append(f"«nodos» incluye «{nid}», que no es una caja del diagrama")
            continue
        _comprobar_caja(d, str(nid), e, glos, carpeta)


def _comprobar_caja(d: Diagrama, nid: str, e, glos, carpeta: Path):
    if not isinstance(e, dict):
        d.errores.append(f"la información de «{nid}» debe ser un mapa")
        return
    for k in e:
        if k not in CAMPOS_CAJA:
            d.errores.append(f"«{nid}»: campo desconocido «{k}» (permitidos: {', '.join(sorted(CAMPOS_CAJA))})")
    concepto = e.get("concepto")
    if concepto is not None:
        if glos is None:
            d.errores.append(f"«{nid}»: usa «concepto» pero el tema no tiene glosario")
        elif concepto not in glos.entradas:
            d.errores.append(f"«{nid}»: el concepto «{concepto}» no existe en el glosario")
    elif not (isinstance(e.get("titulo"), str) and e["titulo"].strip() and isinstance(e.get("texto"), str) and e["texto"].strip()):
        d.errores.append(f"«{nid}»: indica «concepto» o bien «titulo» y «texto»")
    enlaces = e.get("enlaces")
    if enlaces is not None:
        if not isinstance(enlaces, list):
            d.errores.append(f"«{nid}»: «enlaces» debe ser una lista")
        else:
            for l in enlaces:
                if not (isinstance(l, dict) and l.get("texto") and _url_https(l.get("url"))):
                    d.errores.append(f"«{nid}»: cada enlace necesita «texto» y una «url» https ({l})")
    if "seccion" in e:
        _comprobar_seccion(d, nid, e["seccion"], carpeta)


def _comprobar_seccion(d: Diagrama, nid: str, destino, carpeta: Path):
    m = re.fullmatch(r"([\w-]+)/([\w-]+)(?:#(.+))?", destino) if isinstance(destino, str) else None
    if not m:
        d.errores.append(f"«{nid}»: «seccion» debe ser «modulo/leccion» o «modulo/leccion#ancla» ({destino})")
        return
    modulo, leccion, ancla = m.groups()
    ruta = carpeta / "modulos" / modulo / leccion / "README.md"
    if not ruta.is_file():
        d.errores.append(f"«{nid}»: la sección «{modulo}/{leccion}» no existe")
    elif ancla and ancla not in anclas_de(ruta.read_text(encoding="utf8")):
        d.errores.append(f"«{nid}»: el ancla «#{ancla}» no existe en «{modulo}/{leccion}»")


def validar(carpeta: Path, esquemas: Path | None = None) -> list[str]:
    """Errores de estilo e información de todos los diagramas de los Markdown de un curso con estilo editorial."""
    carpeta = Path(carpeta)
    glos, _ = glosario_mod.leer(carpeta, esquemas)
    errores = []
    for f in sorted(carpeta.rglob("*.md")):
        texto = f.read_text(encoding="utf8")
        if "```mermaid" not in texto:
            continue
        partes = f.relative_to(carpeta).parts
        modulo = carpeta / "modulos" / partes[1] if partes[0] == "modulos" else None
        propio = glosario_mod.leer(modulo, esquemas)[0] if modulo else None
        glos_f = glosario_mod.combinar(propio, [glos] if glos else []) if propio else glos
        for d in extraer(texto):
            if d.tipo:  # tipo no admitido o diagrama vacío: ya no se analiza más
                _comprobar_estilo(d)
                _comprobar_info(d, glos_f, carpeta)
            rel = f.relative_to(carpeta.parent)
            errores += [f"{rel}: diagrama {d.indice} (línea {d.linea}): {e}" for e in d.errores]
    return errores
