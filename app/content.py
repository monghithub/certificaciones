"""Carga del contenido del curso desde el sistema de ficheros (única fuente de verdad)."""
import json
import logging
import re
from urllib.parse import quote, unquote
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from markdown_it import MarkdownIt

from curso import alcance
from curso import autores as autores_mod
from curso import curvas
from curso import glosario as glosario_mod
from curso.anclas import GeneradorAnclas
from curso.cobertura import descripciones as descripciones_cobertura
from curso.cobertura import mapa as mapa_cobertura
from curso.secciones import SECCIONES, detectar_secciones
from curso.manifiesto import Manifiesto

log = logging.getLogger(__name__)

MODULO_RE = re.compile(r"^(\d{2})-[a-z0-9-]+$")


@dataclass
class Seccion:
    id: str
    titulo: str
    ruta: Path


@dataclass
class Modulo:
    id: str
    numero: str
    titulo: str
    secciones: list[Seccion] = field(default_factory=list)
    preguntas: list[str] = field(default_factory=list)  # banco de examen (preguntas.yaml)
    repaso: list[str] = field(default_factory=list)  # banco de repaso de conocimientos (repaso.yaml)
    libros: list[str] = field(default_factory=list)  # banco local opcional de las guías de estudio (libros.yaml, no versionado)
    grupo: str | None = None  # área a la que pertenece el módulo (tema.yaml), para agruparlo en el índice
    nivel: str | None = None  # básico, intermedio o avanzado (tema.yaml)
    resumen: str | None = None
    requisitos: list[str] = field(default_factory=list)  # ids de los módulos que conviene estudiar antes (tema.yaml)
    es_simulacro: bool = False


def _boton_concepto(texto: str, id_: str) -> str:
    return f'<button type="button" class="concepto" data-concepto="{_escapar(id_)}">{_escapar(texto)}</button>'


def _boton_autor(texto: str, id_: str) -> str:
    return f'<button type="button" class="concepto autor" data-autor="{_escapar(id_)}">{_escapar(texto)}</button>'


def _md(contenido: "Contenido | None" = None) -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")

    def fence(_renderer, tokens, idx, options, env):
        tok = tokens[idx]
        if tok.info.strip() == "mermaid":
            n = env.get("n_diagramas", 0)
            env["n_diagramas"] = n + 1
            return f'<figure class="diagrama" data-diagrama="{n}"><pre class="mermaid">{_escapar(tok.content)}</pre></figure>\n'
        if tok.info.strip() == "nodos":  # información de las cajas del diagrama anterior: se consume, no se muestra
            n = env.get("n_diagramas", 0) - 1
            if n >= 0:
                try:
                    datos = yaml.safe_load(tok.content)
                except yaml.YAMLError:
                    datos = None
                if isinstance(datos, dict):
                    env.setdefault("nodos", {})[n] = datos
            return ""
        lang = tok.info.strip().split(" ")[0]
        clase = f' class="language-{_escapar(lang)}"' if lang else ""
        bloque = f"<pre><code{clase}>{_escapar(tok.content)}</code></pre>\n"
        if not _es_pestana(tok):
            return bloque
        return _pestana(tokens, idx, bloque, env)

    md.add_render_rule("fence", fence)
    imagen_normal = md.renderer.rules["image"]

    def imagen(renderer, tokens, idx, options, env):  # ![texto](curva:n2): gráfica de crecimiento dibujada aquí
        src = tokens[idx].attrGet("src") or ""
        if src.startswith("curva:"):
            alt = renderer.renderInlineAsText(tokens[idx].children or [], options, env)
            return curvas.svg(src.removeprefix("curva:"), alt) or _escapar(alt)
        return imagen_normal(tokens, idx, options, env)

    md.add_render_rule("image", imagen)

    def marcar_texto(state, fuente, clave, boton):
        """Hace pulsable la primera aparición de cada nombre de `fuente` en cada apartado."""
        usados = state.env.setdefault(clave, set())
        vistos: set[str] = set()
        en_encabezado = False
        for tok in state.tokens:
            if tok.type == "heading_open":
                vistos.clear()
                en_encabezado = True
            elif tok.type == "heading_close":
                en_encabezado = False
            elif tok.type == "inline" and not en_encabezado and tok.children:
                nuevos, en_enlace = [], 0
                for hijo in tok.children:
                    if hijo.type == "link_open":
                        en_enlace += 1
                    elif hijo.type == "link_close":
                        en_enlace -= 1
                    if hijo.type == "text" and not en_enlace:
                        nuevos.extend(_marcar(state, hijo.content, fuente.buscar(hijo.content), vistos, usados, boton))
                    else:
                        nuevos.append(hijo)
                tok.children = nuevos

    def conceptos(state):
        if contenido and contenido.glosario is not None:
            marcar_texto(state, state.env.get("glosario") or contenido.glosario, "conceptos", _boton_concepto)

    def autores(state):
        if contenido and contenido.autores:
            marcar_texto(state, contenido.autores, "autores", _boton_autor)

    md.core.ruler.after("inline", "conceptos", conceptos)
    md.core.ruler.after("conceptos", "autores", autores)

    def ids_de_encabezados(state):
        """Pone un id a cada encabezado (formato GitHub) para que funcionen los enlaces #ancla."""
        gen = GeneradorAnclas()
        toks = state.tokens
        for i, tok in enumerate(toks):
            if tok.type == "heading_open" and i + 1 < len(toks) and toks[i + 1].type == "inline":
                texto = "".join(h.content for h in toks[i + 1].children or [] if h.type in ("text", "code_inline"))
                tok.attrSet("id", gen.unica(texto))

    md.core.ruler.before("conceptos", "ids_encabezados", ids_de_encabezados)
    return md


def _marcar(state, texto: str, coincidencias, vistos: set[str], usados: set[str], boton=_boton_concepto):
    """Parte un texto en tokens `text` y botones de concepto (solo la primera aparición de cada concepto)."""
    from markdown_it.token import Token
    salida, cursor = [], 0

    def texto_plano(s):
        if s:
            tk = Token("text", "", 0)
            tk.content = s
            salida.append(tk)

    for ini, fin, id_ in coincidencias:
        if id_ in vistos:
            continue
        vistos.add(id_)
        usados.add(id_)
        texto_plano(texto[cursor:ini])
        tk = Token("html_inline", "", 0)
        tk.content = boton(texto[ini:fin], id_)
        salida.append(tk)
        cursor = fin
    texto_plano(texto[cursor:])
    return salida or [_texto(texto)]


def _texto(s: str):
    from markdown_it.token import Token
    tk = Token("text", "", 0)
    tk.content = s
    return tk


NOMBRES_LENGUAJE = {"java": "Java", "python": "Python", "py": "Python", "ts": "TypeScript", "typescript": "TypeScript",
                    "js": "JavaScript", "javascript": "JavaScript", "kotlin": "Kotlin", "cpp": "C++", "text": "Salida"}


def _es_pestana(tok) -> bool:
    """Bloque de código con «pestaña» en la cabecera (```java pestaña): los consecutivos se muestran en pestañas."""
    return tok.type == "fence" and "pestaña" in tok.info.split()[1:]


def _pestana(tokens, idx: int, bloque: str, env) -> str:
    """Pestañas solo con CSS (radios y etiquetas), sin JavaScript: el primero del grupo abre el contenedor y pone las
    etiquetas de todo el grupo; el último lo cierra."""
    primero = not (idx > 0 and _es_pestana(tokens[idx - 1]))
    ultimo = not (idx + 1 < len(tokens) and _es_pestana(tokens[idx + 1]))
    salida = ""
    if primero:
        n = env.get("n_pestanas", 0)
        env["n_pestanas"] = n + 1
        grupo = []
        j = idx
        while j < len(tokens) and _es_pestana(tokens[j]):
            grupo.append(tokens[j].info.split()[0] if tokens[j].info.split() else "")
            j += 1
        salida = '<div class="pestanas-codigo">'
        for k, lang in enumerate(grupo):
            nombre = NOMBRES_LENGUAJE.get(lang.lower(), lang or f"Código {k + 1}")
            marcado = " checked" if k == 0 else ""
            salida += (f'<input type="radio" name="pc{n}" id="pc{n}-{k}"{marcado}>'
                       f'<label for="pc{n}-{k}">{_escapar(nombre)}</label>')
    salida += f'<div class="pestana">{bloque}</div>'
    if ultimo:
        salida += "</div>\n"
    return salida


def _escapar(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class Contenido:
    """Contenido de un curso: módulos, secciones y preguntas validadas."""

    def __init__(self, manifiesto: Manifiesto, esquemas: Path):
        self.manifiesto = manifiesto
        self.raiz = manifiesto.carpeta
        self.esquemas = Path(esquemas)
        self.modulos: dict[str, Modulo] = {}
        self.preguntas: dict[str, dict] = {}  # todas, de examen y de repaso; p["banco"] dice de cuál
        self.teoria: dict[str, tuple[str, str]] = {}  # objetivo -> (módulo, ancla) según los mapas de cobertura
        self.objetivos: dict[str, str] = {}  # objetivo oficial -> descripción, según los mapas de cobertura
        self.objetivos_ancla: dict[tuple[str, str], list[str]] = {}  # (módulo, ancla) -> objetivos que la enlazan
        self.avisos: list[str] = []
        self.glosario: glosario_mod.Glosario | None = None
        self.autores: autores_mod.Autores | None = None  # autores.yaml del curso, si lo tiene
        self._autores_usados: dict[tuple[str, str], set[str]] = {}
        self.glosarios: dict[str, glosario_mod.Glosario] = {}  # módulo -> glosario de sus lecciones, si lo tiene propio
        self._md = _md(self)
        self._html: dict[tuple[str, str], tuple[str, set[str]]] = {}
        self.cargar()

    def cargar(self):
        self.modulos, self.preguntas, self.teoria, self.avisos, self._html = {}, {}, {}, [], {}
        self.objetivos_ancla = {}
        self.objetivos = {}  # objetivo oficial -> descripción, en el orden de los mapas de cobertura
        self._indice = None  # índice de búsqueda: se crea en la primera búsqueda
        self.glosario, errores = glosario_mod.leer(self.raiz, self.esquemas)
        self.avisos += errores
        self.autores, errores = autores_mod.leer(self.raiz, self.esquemas)
        self.avisos += errores
        self._autores_usados = {}
        propios: dict[str, glosario_mod.Glosario] = {}
        esquema = self.esquemas / "pregunta.schema.json"
        validador = Draft202012Validator(json.loads(esquema.read_text(encoding="utf8"))) if esquema.exists() else None
        base = self.raiz / "modulos"
        for d in sorted(base.iterdir()) if base.is_dir() else []:
            m = MODULO_RE.match(d.name)
            if not d.is_dir() or not m:
                continue
            titulo = d.name[3:].replace("-", " ").capitalize()
            readme = d / "README.md"
            if readme.exists():
                texto = readme.read_text(encoding="utf8")
                desc = descripciones_cobertura(texto)
                for objetivo, anclas in mapa_cobertura(texto).items():
                    self.objetivos.setdefault(objetivo, desc.get(objetivo, ""))
                    if anclas:
                        self.teoria.setdefault(objetivo, (d.name, anclas[0]))
                    for ancla in anclas:
                        lista = self.objetivos_ancla.setdefault((d.name, unquote(ancla)), [])
                        if objetivo not in lista:
                            lista.append(objetivo)
                for linea in texto.splitlines():
                    if linea.startswith("# "):
                        titulo = linea[2:].strip()
                        break
            tema = d / "tema.yaml"
            datos_tema = (yaml.safe_load(tema.read_text(encoding="utf8")) or {}) if tema.is_file() else {}
            titulo = datos_tema.get("titulo") or titulo
            mod = Modulo(d.name, m.group(1), titulo, grupo=datos_tema.get("area"), nivel=datos_tema.get("nivel"),
                         resumen=datos_tema.get("resumen"), requisitos=list(datos_tema.get("requisitos") or []),
                         es_simulacro=d.name == self.manifiesto.simulacro)
            secciones_del_modulo = detectar_secciones(d)
            mod.secciones = [Seccion(i, t, d / f) for i, f, t in secciones_del_modulo if (d / f).is_file()]
            self.modulos[mod.id] = mod
            propio, errores = glosario_mod.leer(d, self.esquemas)
            self.avisos += errores
            if propio is not None:
                propios[mod.id] = propio
            self._cargar_preguntas(d, mod, validador)
            if not mod.es_simulacro:
                self._cargar_preguntas(d, mod, validador, repaso=True)
            self._cargar_libros(d, mod)
        self.glosarios = {i: glosario_mod.combinar(g, [propios[r] for r in self.modulos[i].requisitos if r in propios])
                          for i, g in propios.items()}
        if any(m.grupo for m in self.modulos.values()):
            # Los módulos agrupados por área (tema.yaml) se muestran en el orden de los dominios del curso, y dentro de
            # cada uno por número: así un tema nuevo se añade al final sin renumerar los demás (y sin perder progreso).
            orden = {d["nombre"]: n for n, d in enumerate(self.manifiesto.dominios.values())}
            self.modulos = dict(sorted(self.modulos.items(), key=lambda kv: (orden.get(kv[1].grupo, len(orden)), kv[0])))

    def _cargar_preguntas(self, d: Path, mod: Modulo, validador, repaso: bool = False):
        f = d / ("repaso.yaml" if repaso else "preguntas.yaml")
        if not f.is_file():
            return
        try:
            datos = yaml.safe_load(f.read_text(encoding="utf8")) or []
        except yaml.YAMLError as e:
            self.avisos.append(f"{mod.id}: YAML inválido ({e})")
            return
        for p in datos if isinstance(datos, list) else []:
            if not isinstance(p, dict) or "id" not in p:
                self.avisos.append(f"{mod.id}: pregunta sin id ignorada")
                continue
            errs = list(validador.iter_errors(p)) if validador else []
            if errs:
                self.avisos.append(f"{mod.id}:{p['id']}: no cumple el esquema ({errs[0].message})")
                continue
            if p["dominio"] not in self.manifiesto.dominios and not (repaso and p["dominio"] == 0 and self.manifiesto.previos):
                self.avisos.append(f"{mod.id}:{p['id']}: dominio {p['dominio']} no declarado en curso.yaml, ignorada")
                continue
            if p["id"] in self.preguntas:
                self.avisos.append(f"{mod.id}:{p['id']}: id duplicado, ignorada")
                continue
            p["modulo"] = mod.id
            p["banco"] = "repaso" if repaso else "examen"
            self.preguntas[p["id"]] = p
            (mod.repaso if repaso else mod.preguntas).append(p["id"])

    def _cargar_libros(self, d: Path, mod: Modulo):
        """Banco local opcional `libros.yaml`: preguntas de guías de estudio de terceros para uso personal.

        No se versiona (material con copyright) ni pasa por el esquema de las preguntas propias: solo se exige lo
        necesario para mostrarlas y corregirlas. Se usan únicamente en el test «Preguntas de los libros»."""
        f = d / "libros.yaml"
        if not f.is_file():
            return
        try:
            datos = yaml.safe_load(f.read_text(encoding="utf8")) or []
        except yaml.YAMLError as e:
            self.avisos.append(f"{mod.id}/libros.yaml: YAML inválido ({e})")
            return
        for p in datos if isinstance(datos, list) else []:
            ok = (isinstance(p, dict) and isinstance(p.get("id"), str) and p.get("tipo") in ("multiple_choice", "multiple_response")
                  and isinstance(p.get("enunciado"), str) and isinstance(p.get("opciones"), list) and p["opciones"]
                  and isinstance(p.get("correctas"), list) and p["correctas"]
                  and set(p["correctas"]) <= {o.get("id") for o in p["opciones"] if isinstance(o, dict)})
            if not ok:
                self.avisos.append(f"{mod.id}/libros.yaml: pregunta {p.get('id') if isinstance(p, dict) else '?'} incompleta, ignorada")
                continue
            if p["id"] in self.preguntas:
                self.avisos.append(f"{mod.id}/libros.yaml:{p['id']}: id duplicado, ignorada")
                continue
            dominio = p.get("dominio", 0)
            if isinstance(dominio, float) and dominio.is_integer():
                dominio = int(dominio)  # «1.0» en el YAML
            if type(dominio) is not int or not isinstance(p.get("tarea", "libros"), str):
                self.avisos.append(f"{mod.id}/libros.yaml:{p['id']}: dominio o tarea no válidos "
                                   f"({p.get('dominio')!r}, {p.get('tarea')!r}), ignorada")
                continue
            p["dominio"] = dominio
            p.setdefault("tarea", "libros")
            p.setdefault("explicacion", "")
            p["modulo"] = mod.id
            p["banco"] = "libros"
            self.preguntas[p["id"]] = p
            mod.libros.append(p["id"])

    def url_teoria(self, objetivo: str | None) -> str | None:
        """Sección de teoría que cubre un objetivo, según el mapa de cobertura de los README."""
        destino = self.teoria.get(objetivo or "")
        return self._url_seccion(f"{destino[0]}/teoria#{destino[1]}") if destino else None

    def url_dominio(self, dominio: int) -> str | None:
        """Teoría del módulo que cubre un dominio: el bloque `cobertura` del manifiesto asocia cada módulo a su fuente
        (`dominio-N.md`, o la de conocimientos previos para el dominio 0)."""
        fuente = self.manifiesto.previos if dominio == 0 else f"dominio-{dominio}.md"
        modulo = next((mod for mod, f in self.manifiesto.cobertura.items() if fuente and f == fuente), None)
        return self._url_seccion(f"{modulo}/teoria") if modulo else None

    def url_tarea(self, tarea: str | None) -> str | None:
        """Sección de teoría del primer objetivo de la tarea (`1.2` -> `1.2.1`) que tiene sitio en el mapa de cobertura."""
        def orden(o: str) -> tuple:
            return tuple(int(x) if x.isdigit() else -1 for x in o.split("."))
        objetivos = sorted((o for o in self.teoria if tarea and o.startswith(f"{tarea}.")), key=orden)
        return self.url_teoria(objetivos[0]) if objetivos else None

    def _url_seccion(self, destino: str) -> str | None:
        """`modulo/seccion#ancla` -> URL interna del curso, o None si el módulo o la sección no existen."""
        ruta, _, ancla = destino.partition("#")
        modulo, _, seccion = ruta.partition("/")
        mod = self.modulos.get(modulo)
        if not mod or not any(s.id == seccion for s in mod.secciones):
            return None
        return f"/c/{self.manifiesto.slug}/modulo/{modulo}/{seccion}" + (f"#{quote(ancla, safe='-_')}" if ancla else "")

    def _entrada(self, id_, modulo: str | None = None) -> glosario_mod.Entrada | None:
        """Entrada del glosario: la del módulo, si tiene glosario propio, o la del curso."""
        for g in (self.glosarios.get(modulo or ""), self.glosario):
            if g and id_ in g.entradas:
                return g.entradas[id_]
        return None

    def info_caja(self, entrada, modulo: str | None = None) -> dict | None:
        """Información de una caja de diagrama: parte del concepto del glosario (si lo hay) y la completan o sustituyen sus propios datos."""
        if not isinstance(entrada, dict):
            return None
        info: dict = {}
        if isinstance(entrada.get("concepto"), str) and (e := self._entrada(entrada["concepto"], modulo)):
            info = e.a_json()
        for origen, destino in (("titulo", "titulo"), ("texto", "texto"), ("usar_cuando", "usar_cuando"), ("no_usar_cuando", "no_usar_cuando")):
            if isinstance(entrada.get(origen), str) and entrada[origen].strip():
                info[destino] = entrada[origen].strip()
        enlaces = list(info.get("enlaces", []))
        for e in entrada.get("enlaces") or []:
            if isinstance(e, dict) and isinstance(e.get("url"), str) and e["url"].startswith("https://") and e.get("texto"):
                enlaces.append({"texto": str(e["texto"]), "url": e["url"]})
        if isinstance(entrada.get("seccion"), str) and (url := self._url_seccion(entrada["seccion"])):
            enlaces.append({"texto": "Ver en el curso", "url": url})
        if enlaces:
            info["enlaces"] = enlaces
        return info if info.get("titulo") or info.get("texto") else None

    def seccion(self, modulo: str, seccion: str) -> tuple[str, set[str], dict] | None:
        """HTML de una sección, los ids de los conceptos del glosario que usa y la información de las cajas de sus diagramas."""
        mod = self.modulos.get(modulo)
        sec = next((s for s in mod.secciones if s.id == seccion), None) if mod else None
        if not sec:
            return None
        clave = (modulo, seccion)
        if clave not in self._html:
            env: dict = {"glosario": self.glosarios.get(modulo)}
            html = self._md.render(sec.ruta.read_text(encoding="utf8"), env)
            self._autores_usados[clave] = set(env.get("autores", ()))
            diagramas = {str(n): {str(k): i for k, v in cajas.items() if (i := self.info_caja(v, modulo))}
                         for n, cajas in env.get("nodos", {}).items()}
            self._html[clave] = (html, set(env.get("conceptos", ())), diagramas)
        return self._html[clave]

    def autores_de(self, modulo: str, seccion: str) -> dict:
        """Datos para el modal de los autores citados en una sección (después de renderizarla con `seccion`)."""
        base = f"/c/{self.manifiesto.slug}"
        return {i: self.autores.autores[i].a_json(base) for i in sorted(self._autores_usados.get((modulo, seccion), ()))} if self.autores else {}

    def indice_busqueda(self) -> list:
        """Apartados de la teoría para el buscador (se rehace al recargar el contenido)."""
        if getattr(self, "_indice", None) is None:
            from .busqueda import indexar

            self._indice = indexar(self)
        return self._indice

    def seccion_html(self, modulo: str, seccion: str) -> str | None:
        r = self.seccion(modulo, seccion)
        return r[0] if r else None

    def pagina(self, nombre: str) -> tuple[str, set[str], dict] | None:
        """Como `seccion`, para un Markdown de la raíz del curso (por ejemplo, mapa-servicios.md)."""
        f = self.raiz / nombre
        if not f.is_file():
            return None
        clave = ("", nombre)
        if clave not in self._html:
            env: dict = {}
            html = self._md.render(f.read_text(encoding="utf8"), env)
            diagramas = {str(n): {str(k): i for k, v in cajas.items() if (i := self.info_caja(v))}
                         for n, cajas in env.get("nodos", {}).items()}
            self._html[clave] = (html, set(env.get("conceptos", ())), diagramas)
        return self._html[clave]

    @property
    def tiene_guia(self) -> bool:
        """La guía de estudio dibuja los requisitos entre módulos: sin ninguno no hay guía."""
        return any(m.requisitos for m in self.modulos.values())

    def guia(self) -> tuple[str, set[str], dict] | None:
        """Guía de estudio: un árbol por cada rama de temas relacionados (flecha de cada requisito al tema que lo
        necesita) y la lista de los temas que no dependen de ninguno ni son requisito de otro. Cada árbol es un
        diagrama Mermaid con su bloque `nodos`, para que cada caja abra la ficha del tema y enlace a él."""
        if not self.tiene_guia:
            return None
        clave = ("", "#guia")
        if clave not in self._html:
            mods = {m.id: m for m in self.modulos.values() if m.secciones and not m.es_simulacro}
            vecinos: dict[str, set[str]] = {i: set() for i in mods}
            for m in mods.values():
                for r in m.requisitos:
                    if r in mods:
                        vecinos[m.id].add(r)
                        vecinos[r].add(m.id)
            ramas, vistos = [], set()
            for i in mods:  # componentes conexas, en el orden del índice
                if i in vistos or not vecinos[i]:
                    continue
                rama, pila = [], [i]
                while pila:
                    x = pila.pop()
                    if x not in vistos:
                        vistos.add(x)
                        rama.append(x)
                        pila.extend(vecinos[x])
                ramas.append(sorted(rama))
            clase = {"basico": "accion", "intermedio": "proceso", "avanzado": "aviso"}
            nivel = {"basico": "básico"}
            partes = []
            for n, rama in enumerate(ramas, 1):
                raices = [mods[i].titulo for i in rama if not any(r in mods for r in mods[i].requisitos)]
                areas = list(dict.fromkeys(mods[i].grupo for i in rama if mods[i].grupo))
                partes.append(f"## Rama {n} ({len(rama)} temas)")
                partes.append(f"**Áreas:** {', '.join(areas)}. **Puntos de partida:** {'; '.join(raices)}.")
                nid = {i: f"m{k}" for k, i in enumerate(rama)}
                lineas = ["flowchart LR"]
                lineas += [f'    {nid[i]}["{mods[i].titulo.replace(chr(34), "")}"]' for i in rama]
                lineas += [f"    {nid[r]} --> {nid[i]}" for i in rama for r in mods[i].requisitos if r in nid]
                lineas += [f"    class {nid[i]} {clase[mods[i].nivel]}" for i in rama if mods[i].nivel in clase]
                nodos = {}
                for i in rama:
                    m = mods[i]
                    antes = [self.modulos[r].titulo for r in m.requisitos if r in self.modulos]
                    texto = " ".join(filter(None, [
                        f"{m.grupo} · nivel {nivel.get(m.nivel, m.nivel)}." if m.grupo and m.nivel else None, m.resumen,
                        f"Conviene estudiar antes: {', '.join(antes)}." if antes else "No tiene requisitos: se puede empezar por aquí."]))
                    nodos[nid[i]] = {"titulo": f"{m.numero} · {m.titulo}", "texto": texto, "seccion": f"{m.id}/{m.secciones[0].id}"}
                partes.append("```mermaid\n" + "\n".join(lineas) + "\n```")
                partes.append("```nodos\n" + yaml.safe_dump(nodos, allow_unicode=True, sort_keys=False) + "```")
            sueltos = [mods[i] for i in mods if not vecinos[i]]
            if sueltos:
                partes.append("## Temas independientes")
                partes.append("No dependen de otros temas ni son requisito de ninguno: se pueden estudiar en cualquier momento.")
                partes.append("\n".join(f"- [{m.numero} · {m.titulo}](/c/{self.manifiesto.slug}/modulo/{m.id}/{m.secciones[0].id})"
                                         f" — {m.grupo}, nivel {nivel.get(m.nivel, m.nivel)}" for m in sueltos))
            env: dict = {}
            html = self._md.render("\n\n".join(partes) + "\n", env)
            for n, rama in enumerate(ramas):  # las ramas grandes no se encogen hasta ser ilegibles: se desplazan
                if len(rama) > 8:
                    html = html.replace(f'<figure class="diagrama" data-diagrama="{n}">',
                                        f'<figure class="diagrama ancha" data-diagrama="{n}">')
            diagramas = {str(n): {str(k): i for k, v in cajas.items() if (i := self.info_caja(v))}
                         for n, cajas in env.get("nodos", {}).items()}
            self._html[clave] = (html, set(env.get("conceptos", ())), diagramas)
        return self._html[clave]

    @property
    def tiene_mapa(self) -> bool:
        """El mapa agrupa los servicios del glosario: sin ninguno no hay mapa."""
        return bool(self.glosario) and any(e.categoria == "servicio" for e in self.glosario)

    def mapa_servicios(self) -> list[dict]:
        """Servicios del glosario agrupados por la categoría oficial del examen, con su icono, su alcance y los módulos
        cuyo servicios.md los trata. Primero los grupos dentro de alcance (en el orden de la guía), después el resto."""
        if not self.glosario:
            return []
        f = self.raiz / "fuentes" / "servicios-alcance.md"
        oficiales = alcance.listas(f.read_text(encoding="utf8")) if f.is_file() else {"dentro": [], "fuera": []}

        def id_de(nombre):
            return self.glosario.id_de(nombre) or self.glosario.id_de(alcance.sin_parentesis(nombre))

        dentro = {i: cat for cat, n in oficiales["dentro"] if (i := id_de(n))}
        fuera = {i for _, n in oficiales["fuera"] if (i := id_de(n))}
        modulos: dict[str, list[dict]] = {}
        for mod in self.modulos.values():
            sec = next((s for s in mod.secciones if s.id == "servicios"), None)
            if not sec:
                continue
            for nombre in glosario_mod.servicios_de(sec.ruta.read_text(encoding="utf8")):
                i = self.glosario.id_de(nombre)
                if i and all(m["id"] != mod.id for m in modulos.get(i, [])):
                    modulos.setdefault(i, []).append({"id": mod.id, "numero": mod.numero, "titulo": mod.titulo,
                                                      "url": f"/c/{self.manifiesto.slug}/modulo/{mod.id}/servicios"})
        orden = list(dict.fromkeys(cat for cat, _ in oficiales["dentro"]))
        grupos: dict[str, dict] = {}
        for e in self.glosario:
            if e.categoria != "servicio":
                continue
            if e.id in dentro:
                clave, nombre, estado = dentro[e.id], alcance.CATEGORIAS_ES.get(dentro[e.id], dentro[e.id]), "dentro"
            elif e.id in fuera:
                clave, nombre, estado = "~fuera", "Fuera del alcance del examen (solo para reconocerlos)", "fuera"
            else:
                clave, nombre, estado = "~otros", "Funcionalidades y otros servicios citados en el curso", "otros"
            g = grupos.setdefault(clave, {"clave": clave, "nombre": nombre, "original": clave if estado == "dentro" else None,
                                          "estado": estado, "servicios": []})
            g["servicios"].append({"entrada": e, "modulos": sorted(modulos.get(e.id, []), key=lambda m: m["id"])})
        return sorted(grupos.values(), key=lambda g: (orden.index(g["clave"]) if g["clave"] in orden else len(orden) + (g["clave"] == "~fuera")))

    def datos_conceptos(self, ids, modulo: str | None = None) -> dict:
        """Datos de los conceptos indicados, listos para incrustar como JSON en la página."""
        return {i: e.a_json() for i in sorted(ids) if (e := self._entrada(i, modulo))}

    def datos_pagina(self, ids, diagramas: dict | None = None, modulo: str | None = None) -> dict:
        return {"conceptos": self.datos_conceptos(ids, modulo), "diagramas": diagramas or {}}
