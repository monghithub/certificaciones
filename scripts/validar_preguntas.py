#!/usr/bin/env python3
"""Valida de cada curso: manifiesto, bancos de preguntas de examen (modulos/*/preguntas.yaml) y de repaso
(modulos/*/repaso.yaml), glosario y estilo e información de los diagramas."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

import yaml
from jsonschema import Draft202012Validator

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from curso.correccion import HUECO  # noqa: E402
from curso import autores, curvas, diagramas, diagramas_editorial, glosario, simulacro as composicion  # noqa: E402
from curso.manifiesto import Manifiesto, descubrir  # noqa: E402

TOLERANCIA = 10
PROHIBIDAS = re.compile(r"(todas|ninguna)( de)? las anteriores|all of the above|none of the above", re.I)
# Calidad del banco (ver AGENTS.md, «Calidad del banco de preguntas»)
ABSOLUTOS = re.compile(r"\b(siempre|nunca|cualquier[a]?|garantiza[r]?|todos los|todas las)\b", re.I)
MIN_ENUNCIADO = 80          # caracteres: por debajo suele ser una pregunta de definición, no un escenario
MAX_POSICION = 40           # % máximo de respuestas de opción múltiple en una misma letra
MIN_MC_POSICION = 12        # nº de preguntas de opción múltiple a partir del cual se comprueba el reparto
ID_SIMULACRO = re.compile(r"^S-\d{3}$")
SIMILITUD_SIMULACRO = 0.5   # Jaccard (enunciado + correctas) a partir del cual una pregunta del simulacro se parece demasiado


def normalizar(texto: str) -> str:
    """Enunciado en minúsculas, sin signos de puntuación ni espacios repetidos (para detectar copias)."""
    return " ".join(re.sub(r"[^\w\s]", " ", str(texto).lower()).split())


def huella(p: dict) -> str:
    """Enunciado normalizado y código de la pregunta (solo sin espacios repetidos: en el código, la puntuación cuenta).
    Dos preguntas con el mismo enunciado genérico («¿Qué imprime este código?») y distinto código no son copias."""
    codigo = p.get("codigo") if isinstance(p.get("codigo"), dict) else {}
    return normalizar(p["enunciado"]) + "\n" + " ".join(str(codigo.get("fuente") or "").split())


def palabras(texto: str) -> set[str]:
    """Palabras significativas (más de 3 letras) de un texto normalizado."""
    return {w for w in normalizar(texto).split() if len(w) > 3}


def texto_correctas(p: dict) -> str:
    """Texto de las opciones correctas (en emparejamiento, las opciones emparejadas)."""
    cor = p.get("correctas") or []
    ids = {c[1] for c in cor if isinstance(c, list) and len(c) == 2} if p.get("tipo") == "matching" else set(map(str, cor))
    return " ".join(str(o.get("texto", "")) for o in p.get("opciones") or [] if o.get("id") in ids)


def tareas_oficiales(curso: Manifiesto) -> dict[int, set[str]]:
    resultado = {}
    for n in curso.dominios:
        f = curso.carpeta / "fuentes" / f"dominio-{n}.md"
        if f.exists():
            resultado[n] = set(re.findall(r"^## Task Statement (\d+\.\d+)\s*$", f.read_text(encoding="utf8"), re.M))
    return resultado


def objetivos_oficiales(curso: Manifiesto) -> dict[int, set[str]]:
    resultado = {}
    for n in curso.dominios:
        f = curso.carpeta / "fuentes" / f"dominio-{n}.md"
        if f.exists():
            resultado[n] = set(re.findall(r"\*\*(\d+\.\d+\.\d+)\*\*", f.read_text(encoding="utf8")))
    return resultado


def objetivos_previos(curso: Manifiesto) -> set[str]:
    """Objetivos CP.N de la fuente de conocimientos previos (dominio 0 de los bancos de repaso)."""
    f = curso.carpeta / "fuentes" / curso.previos if curso.previos else None
    return set(re.findall(r"\*\*(CP\.\d+)\*\*", f.read_text(encoding="utf8"))) if f and f.is_file() else set()


def ids_de(items):
    return [i.get("id") for i in items or []]


def comprobar_pregunta(p: dict, curso: Manifiesto, tareas: dict[int, set[str]], objetivos: dict[int, set[str]] | None = None,
                       repaso: bool = False) -> list[str]:
    objetivos = objetivos or {}
    errs = []
    tipo = p.get("tipo")
    opc = set(ids_de(p.get("opciones")))
    pro = set(ids_de(p.get("prompts")))
    cor = p.get("correctas") or []
    if len(opc) != len(p.get("opciones") or []):
        errs.append("ids de opciones duplicados")
    if len(pro) != len(p.get("prompts") or []):
        errs.append("ids de prompts duplicados")
    if tipo == "completar":  # los marcadores [[n]] y los huecos coinciden uno a uno y en orden
        marcas = HUECO.findall((p.get("codigo") or {}).get("fuente", ""))
        huecos = ids_de(p.get("huecos"))
        if marcas != huecos or huecos != [str(k) for k in range(1, len(huecos) + 1)]:
            errs.append(f"los marcadores del código {marcas} no coinciden con los huecos {huecos}, numerados 1, 2, 3… en orden")
        if not repaso:
            errs.append("el tipo completar solo se admite en bancos de repaso")
    if tipo in ("multiple_choice", "multiple_response", "ordering"):
        faltan = [c for c in cor if c not in opc]
        if faltan:
            errs.append(f"correctas referencia opciones inexistentes: {faltan}")
    if tipo == "matching":
        for par in cor:
            if len(par) == 2 and (par[0] not in pro or par[1] not in opc):
                errs.append(f"par inexistente en correctas: {par}")
        if len({par[0] for par in cor if par}) != len(cor):
            errs.append("un prompt aparece en más de un par")
        if pro and {par[0] for par in cor if par} != pro:
            errs.append("todos los prompts deben tener un par en correctas")
    if tipo == "ordering" and len(opc) < len(cor):
        errs.append("ordering: hay menos opciones que elementos en correctas")
    # distractores: toda opción incorrecta debe estar explicada
    if tipo in ("multiple_choice", "multiple_response"):
        incorrectas = opc - set(cor)
    elif tipo == "matching":
        incorrectas = opc - {par[1] for par in cor if len(par) == 2}
    else:
        incorrectas = set()
    dist = set((p.get("distractores") or {}).keys())
    for o in sorted(incorrectas - dist):
        errs.append(f"opción incorrecta '{o}' sin explicación en distractores")
    for o in sorted(dist - incorrectas):
        errs.append(f"distractores incluye '{o}', que no es una opción incorrecta")
    # dominio y tarea oficiales del curso
    d = p.get("dominio")
    t = p.get("tarea")
    obj = p.get("objetivo")
    if d == 0:
        if not (repaso and curso.previos):
            errs.append("el dominio 0 (conocimientos previos) solo se admite en bancos de repaso de cursos con `repaso.previos`")
        else:
            if t != "CP":
                errs.append(f"tarea '{t}' no válida en el dominio 0: debe ser 'CP'")
            if obj not in objetivos_previos(curso):
                errs.append(f"objetivo '{obj}' no existe en fuentes/{curso.previos}")
        d = None  # el resto de comprobaciones de dominio no aplican
    elif t == "CP":
        errs.append("la tarea 'CP' solo se admite en el dominio 0")
        d = None
    if isinstance(d, int) and d not in curso.dominios:
        errs.append(f"dominio {d} no declarado en curso.yaml de {curso.slug}")
    elif isinstance(t, str) and isinstance(d, int) and (curso.carpeta / "fuentes").is_dir():  # sin guía oficial no hay trazabilidad
        if not t.startswith(f"{d}."):
            errs.append(f"tarea '{t}' no pertenece al dominio {d}")
        elif d in tareas and t not in tareas[d]:
            errs.append(f"tarea '{t}' no existe en fuentes/dominio-{d}.md")
        elif d not in tareas:
            errs.append(f"falta fuentes/dominio-{d}.md")
    if isinstance(obj, str) and isinstance(d, int):
        if not obj.startswith(f"{d}."):
            errs.append(f"objetivo '{obj}' no pertenece al dominio {d}")
        elif isinstance(t, str) and not obj.startswith(f"{t}."):
            errs.append(f"objetivo '{obj}' no pertenece a la tarea {t}")
        elif d in objetivos and obj not in objetivos[d]:
            errs.append(f"objetivo '{obj}' no existe en fuentes/dominio-{d}.md")
    ref = p.get("referencia")
    if isinstance(ref, str) and curso.fuentes_oficiales and not referencia_oficial(ref, curso.fuentes_oficiales):
        errs.append(f"la referencia {ref} no pertenece a las fuentes oficiales del curso ({', '.join(curso.fuentes_oficiales)})")
    textos = [p.get("enunciado", "")] + [o.get("texto", "") for o in p.get("opciones") or []]
    if any(PROHIBIDAS.search(x) for x in textos):
        errs.append("contiene 'todas/ninguna de las anteriores'")
    opciones_txt = [str(o.get("texto", "")).strip().lower() for o in p.get("opciones") or []]
    if len(set(opciones_txt)) != len(opciones_txt):
        errs.append("hay opciones con el mismo texto")
    return errs


def referencia_oficial(url: str, hosts: tuple[str, ...]) -> bool:
    """True si el host de `url` es uno de `hosts` o un subdominio suyo."""
    host = (urlparse(url).hostname or "").lower()
    return any(host == h or host.endswith("." + h) for h in hosts)


def avisos_calidad(p: dict, repaso: bool = False) -> list[str]:
    """Heurísticas de calidad que no bloquean: pistas en los distractores y enunciados de definición (estos, solo en los
    bancos de examen: las preguntas de repaso son directas a propósito)."""
    avisos = []
    tipo = p.get("tipo")
    if tipo in ("multiple_choice", "multiple_response"):
        cor = set(p.get("correctas") or [])
        absolutas = [o["id"] for o in p.get("opciones") or [] if o.get("id") not in cor and ABSOLUTOS.search(str(o.get("texto", "")))]
        if absolutas:
            avisos.append(f"distractores con términos absolutos que delatan la respuesta: {absolutas}")
        if not repaso and len(str(p.get("enunciado", ""))) < MIN_ENUNCIADO:
            avisos.append("enunciado muy corto: plantéalo como un escenario de negocio")
    return avisos


def _validar_curso(raiz: Path, curso: Manifiesto, validador, minimos: bool, info: list[str] | None = None):
    errores, avisos, resumen = [], [], {}
    banco_simulacro: list[dict] = []  # preguntas del simulacro con dominio y tipo, para comprobar la composición
    tareas = tareas_oficiales(curso)
    objetivos = objetivos_oficiales(curso)
    ids_vistos: dict[str, str] = {}
    enunciados_modulos: dict[str, str] = {}   # enunciado normalizado -> id (bancos de los módulos)
    palabras_modulos: list[tuple[str, int, set[str]]] = []  # (id, dominio, palabras de enunciado + correctas)
    simulacro: list[tuple[str, str, str, int, set[str]]] = []  # (fichero, id, enunciado normalizado, dominio, palabras)
    repasos: list[tuple[str, str, str]] = []  # (fichero, id, enunciado normalizado) de los bancos de repaso
    if curso.simulacro and not (curso.carpeta / "modulos" / curso.simulacro).is_dir():
        errores.append(f"{curso.slug}: el módulo de simulacro '{curso.simulacro}' no existe")
    bancos = sorted((curso.carpeta / "modulos").glob("*/preguntas.yaml")) + sorted((curso.carpeta / "modulos").glob("*/repaso.yaml"))
    for f in bancos:
        rel = f.relative_to(raiz)
        es_repaso = f.name == "repaso.yaml"
        if es_repaso and f.parent.name == curso.simulacro:
            errores.append(f"{rel}: el módulo de simulacro no lleva banco de repaso")
        try:
            datos = yaml.safe_load(f.read_text(encoding="utf8")) or []
        except yaml.YAMLError as e:
            errores.append(f"{rel}: YAML inválido: {e}")
            continue
        if not isinstance(datos, list):
            errores.append(f"{rel}: se esperaba una lista de preguntas")
            continue
        for i, p in enumerate(datos):
            pid = p.get("id", f"#{i}") if isinstance(p, dict) else f"#{i}"
            for e in sorted(validador.iter_errors(p), key=lambda e: list(map(str, e.path))):
                ruta = "/".join(map(str, e.path)) or "(raíz)"
                errores.append(f"{rel}:{pid}: esquema [{ruta}]: {e.message}")
            if not isinstance(p, dict):
                continue
            errores += [f"{rel}:{pid}: {m}" for m in comprobar_pregunta(p, curso, tareas, objetivos, es_repaso)]
            avisos += [f"{rel}:{pid}: {m}" for m in avisos_calidad(p, es_repaso)]
            if pid in ids_vistos:
                errores.append(f"{rel}:{pid}: id duplicado (también en {ids_vistos[pid]})")
            ids_vistos[pid] = str(rel)
            es_del_simulacro = f.parent.name == curso.simulacro and not es_repaso
            if isinstance(pid, str) and es_del_simulacro and not ID_SIMULACRO.match(pid):
                errores.append(f"{rel}:{pid}: las preguntas del simulacro llevan id S-NNN")
            elif isinstance(pid, str) and not es_del_simulacro and pid.startswith("S-"):
                errores.append(f"{rel}:{pid}: los ids S-NNN son exclusivos del simulacro")
            if es_del_simulacro and isinstance(p.get("dominio"), int) and isinstance(p.get("tipo"), str):
                banco_simulacro.append(p)
            if p.get("enunciado"):
                clave = palabras(f"{p['enunciado']} {texto_correctas(p)}")
                if es_repaso:
                    repasos.append((str(rel), pid, huella(p)))
                elif f.parent.name == curso.simulacro:
                    simulacro.append((str(rel), pid, huella(p), p.get("dominio"), clave))
                else:
                    enunciados_modulos.setdefault(huella(p), pid)
                    palabras_modulos.append((pid, p.get("dominio"), clave))
        tipos = Counter(p.get("tipo") for p in datos if isinstance(p, dict))
        posiciones = Counter((p.get("correctas") or [None])[0] for p in datos
                             if isinstance(p, dict) and p.get("tipo") == "multiple_choice")
        n_mc = sum(posiciones.values())
        if n_mc >= MIN_MC_POSICION:
            letra, veces = posiciones.most_common(1)[0]
            if 100 * veces / n_mc > MAX_POSICION:
                errores.append(f"{rel}: la respuesta correcta de opción múltiple es «{letra}» en el "
                               f"{100 * veces / n_mc:.0f} % de las preguntas (máximo {MAX_POSICION} %): reparte las posiciones")
        resumen[str(rel)] = (len(datos), tipos)
        n = len(datos)
        es_simulacro = f.parent.name == curso.simulacro
        exigido = curso.repaso_minimo_por_modulo if es_repaso else curso.minimo_simulacro if es_simulacro else curso.minimo_por_modulo
        if minimos and n and exigido and n < exigido:
            errores.append(f"{rel}: {n} preguntas, mínimo {exigido}")
        if es_simulacro and curso.examen_tipos and set(curso.examen_distribucion) - set(curso.examen_tipos):
            errores.append(f"{curso.slug}: examen.distribucion usa tipos que no están en examen.tipos: "
                           f"{', '.join(sorted(set(curso.examen_distribucion) - set(curso.examen_tipos)))}")
        if es_simulacro and curso.examen_tipos:
            for t in sorted(set(tipos) - set(curso.examen_tipos) - {None}):
                errores.append(f"{rel}: el simulacro tiene {tipos[t]} preguntas de tipo {t}, que la guía oficial no enumera "
                               f"(tipos del examen: {', '.join(curso.examen_tipos)})")
        if n and exigido and n >= exigido and not es_repaso:
            reparto = curso.examen_distribucion if es_simulacro and curso.examen_distribucion else curso.distribucion
            for t, obj in reparto.items():
                real = 100 * tipos.get(t, 0) / n
                if abs(real - obj) > TOLERANCIA:
                    avisos.append(f"{rel}: {t} es el {real:.0f} % (objetivo ~{obj:g} %)")
    if curso.tiene_simulacro and banco_simulacro:
        e, a, r = composicion.comprobar_banco(curso, banco_simulacro)
        rel = f"cursos/{curso.slug}/modulos/{curso.simulacro}/preguntas.yaml"
        errores += [f"{rel}: {m}" for m in e]
        avisos += [f"{rel}:{pid}: {m}" if pid else f"{rel}: {m}" for pid, m in a]
        if info is not None:
            info += [f"{rel}: {m}" for m in r]
    vistos_repaso: dict[str, str] = {}
    for rel, pid, texto in repasos:
        if texto in enunciados_modulos:
            errores.append(f"{rel}:{pid}: el repaso no debe copiar preguntas de examen y repite el enunciado de {enunciados_modulos[texto]}")
        if texto in vistos_repaso:
            errores.append(f"{rel}:{pid}: repite el enunciado de {vistos_repaso[texto]}")
        vistos_repaso.setdefault(texto, pid)
    vistos_simulacro: dict[str, str] = {}
    for rel, pid, texto, dominio, clave in simulacro:
        if texto in enunciados_modulos:
            errores.append(f"{rel}:{pid}: el simulacro debe ser inédito y repite el enunciado de {enunciados_modulos[texto]}")
        if texto in vistos_simulacro:
            errores.append(f"{rel}:{pid}: repite el enunciado de {vistos_simulacro[texto]} del propio simulacro")
        vistos_simulacro.setdefault(texto, pid)
        parecidas = [(len(clave & otra) / len(clave | otra), mid) for mid, dom, otra in palabras_modulos
                     if dom == dominio and clave and otra]
        if parecidas:
            sim, mid = max(parecidas)
            if sim >= SIMILITUD_SIMULACRO:
                avisos.append(f"{rel}:{pid}: se parece mucho a {mid} (similitud {sim:.2f}): usa un escenario y una decisión nuevos")
    return errores, avisos, resumen


OBJETIVO_RE = re.compile(r"^\s*-\s+\*\*(\d+\.\d+)\*\*", re.M)


def validar_temas(curso: Manifiesto) -> list[str]:
    """Módulos con `tema.yaml` (Informática Básica): requisitos existentes y sin ciclos, temas planificados coherentes, `referencia` de cada pregunta de
    repaso dentro de las `fuentes` del tema y `tarea` igual a un objetivo («- **N.M**») de la lección N del módulo."""
    errores, requisitos = [], {}
    modulos = {d.name: d for d in (curso.carpeta / "modulos").glob("*/") if (d / "tema.yaml").is_file()}
    for nombre, d in sorted(modulos.items()):
        rel = f"{curso.slug}/modulos/{nombre}"
        tema = yaml.safe_load((d / "tema.yaml").read_text(encoding="utf8")) or {}
        requisitos[nombre] = list(tema.get("requisitos") or [])
        for r in requisitos[nombre]:
            if not (curso.carpeta / "modulos" / r).is_dir():
                errores.append(f"{rel}/tema.yaml: el requisito «{r}» no es un módulo del curso")
        fuentes = tuple(tema.get("fuentes") or ())
        objetivos = {}
        for leccion in d.glob("*/README.md"):
            m = re.match(r"(\d+)-", leccion.parent.name)
            if m:
                objetivos[int(m.group(1))] = set(OBJETIVO_RE.findall(leccion.read_text(encoding="utf8")))
        repaso = d / "repaso.yaml"
        for p in (yaml.safe_load(repaso.read_text(encoding="utf8")) or []) if repaso.is_file() else []:
            ref, tarea = p.get("referencia"), str(p.get("tarea", ""))
            if fuentes and isinstance(ref, str) and not _host_en(ref, fuentes):
                errores.append(f"{rel}/repaso.yaml:{p.get('id')}: la referencia {ref} no pertenece a las fuentes del tema")
            if objetivos and re.fullmatch(r"\d+\.\d+", tarea):
                if tarea not in objetivos.get(int(tarea.split(".")[0]), set()):
                    errores.append(f"{rel}/repaso.yaml:{p.get('id')}: el objetivo {tarea} no está en su lección")
    planificados = curso.carpeta / "planificados.yaml"
    plan = (yaml.safe_load(planificados.read_text(encoding="utf8")) or []) if planificados.is_file() else []
    slugs_plan = {t.get("slug") for t in plan}
    escritos = {n.split("-", 1)[1] for n in modulos}
    for t in plan:
        if t.get("slug") in escritos:
            errores.append(f"{curso.slug}/planificados.yaml: «{t['slug']}» ya es un módulo: quítalo de la lista")
        for r in t.get("requisitos") or []:
            if r not in modulos and r not in slugs_plan:
                errores.append(f"{curso.slug}/planificados.yaml: el requisito «{r}» de «{t.get('slug')}» no existe")
    visitando, hechos = set(), set()

    def ciclo(n: str) -> bool:
        if n in hechos:
            return False
        if n in visitando:
            return True
        visitando.add(n)
        hay = any(ciclo(r) for r in requisitos.get(n, ()) if r in requisitos)
        visitando.discard(n)
        hechos.add(n)
        return hay

    for n in sorted(requisitos):
        if ciclo(n):
            errores.append(f"{curso.slug}/modulos/{n}/tema.yaml: los requisitos forman un ciclo")
            break
    return errores


def _host_en(url: str, hosts: tuple[str, ...]) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return any(host == h or host.endswith("." + h) for h in hosts)


def validar(raiz: Path, minimos: bool = True, cursos: list[str] | None = None, info: list[str] | None = None):
    """Valida los cursos de raiz/cursos (o solo los indicados). Devuelve (errores, avisos, resumen). Si se pasa `info`,
    añade en ella las líneas informativas (composición de los intentos del simulacro rotatorio)."""
    raiz = Path(raiz)
    validador = Draft202012Validator(json.loads((raiz / "schemas" / "pregunta.schema.json").read_text(encoding="utf8")))
    manifiestos, errores = descubrir(raiz / "cursos", raiz / "schemas")
    avisos, resumen = [], {}
    if cursos is not None:
        faltan = [c for c in cursos if c not in manifiestos]
        errores = [e for e in errores if any(e.startswith(f"{c}:") for c in cursos)]
        errores += [f"curso '{c}' no encontrado o inválido" for c in faltan if not any(e.startswith(f"{c}:") for e in errores)]
        manifiestos = {k: v for k, v in manifiestos.items() if k in cursos}
    for curso in manifiestos.values():
        e, a, r = _validar_curso(raiz, curso, validador, minimos, info)
        if curso.diagramas == "editorial":
            errores += diagramas_editorial.validar(curso.carpeta, raiz / "schemas")
        else:
            errores += diagramas.validar(curso.carpeta, raiz / "schemas",
                                         estilo=curso.diagramas == "emoji" or (curso.carpeta / "fuentes").is_dir())
        errores += e + glosario.validar(curso.carpeta, raiz / "schemas") + curvas.validar(curso.carpeta)
        if (curso.carpeta / "autores.yaml").is_file():
            errores += [f"{curso.slug}/{x}" for x in autores.leer(curso.carpeta, raiz / "schemas")[1]]
        if curso.diagramas == "editorial":  # temario de la antigua biblioteca: lecciones con objetivos propios
            errores += validar_temas(curso)
        avisos += a
        resumen.update(r)
    return errores, avisos, resumen


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raiz", type=Path, default=RAIZ, help="raíz del repositorio")
    ap.add_argument("--curso", action="append", help="slug del curso a validar (repetible); por defecto, todos")
    ap.add_argument("--sin-minimos", action="store_true", help="no exigir nº mínimo de preguntas")
    a = ap.parse_args(argv)
    info: list[str] = []
    errores, avisos, resumen = validar(a.raiz, minimos=not a.sin_minimos, cursos=a.curso, info=info)
    for r, (n, tipos) in resumen.items():
        print(f"{r}: {n} preguntas {dict(tipos)}")
    for linea in info:
        print(linea)
    if not resumen:
        print("No hay bancos de preguntas todavía.")
    for w in avisos:
        print(f"AVISO {w}")
    for e in errores:
        print(f"ERROR {e}", file=sys.stderr)
    if errores:
        print(f"{len(errores)} error(es).", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
