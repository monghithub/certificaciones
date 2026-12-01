"""Autores citados en las lecciones de un curso (autores.yaml y sus fotos en autores/): carga, validación y búsqueda de
sus nombres en el texto."""
import json
import re
from dataclasses import dataclass
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

RAIZ_REPO = Path(__file__).resolve().parent.parent

FICHERO = "autores.yaml"
CARPETA_FOTOS = "autores"
FOTO_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,62}\.(jpg|jpeg|png|webp)$")
MAX_FOTO = 400_000   # bytes


@dataclass(frozen=True)
class Foto:
    fichero: str
    autor: str
    licencia: str
    fuente: str
    url_licencia: str | None = None


@dataclass(frozen=True)
class Autor:
    id: str
    nombre: str
    bio: str
    alias: tuple[str, ...] = ()
    enlaces: tuple[tuple[str, str], ...] = ()   # (título, url)
    foto: Foto | None = None

    @property
    def nombres(self) -> tuple[str, ...]:
        return (self.nombre, *self.alias)

    @property
    def iniciales(self) -> str:
        partes = [p for p in re.split(r"[\s.]+", self.nombre) if p and p[0].isupper()]
        return (partes[0][0] + (partes[-1][0] if len(partes) > 1 else "")) if partes else "?"

    def a_json(self, base: str = "") -> dict:
        """Información para el modal: la misma estructura que un concepto, con la foto y su crédito."""
        datos = {"titulo": self.nombre, "categoria": "autor", "texto": self.bio, "iniciales": self.iniciales,
                 "enlaces": [{"texto": t, "url": u} for t, u in self.enlaces]}
        if self.foto:
            datos["foto"] = {"url": f"{base}/autores/{self.foto.fichero}", "alt": f"Foto de {self.nombre}",
                             "credito": f"Foto: {self.foto.autor} · {self.foto.licencia}", "fuente": self.foto.fuente}
        return datos


class Autores:
    def __init__(self, autores: list[Autor]):
        self.autores = {a.id: a for a in autores}
        self._por_nombre = {n: a.id for a in autores for n in a.nombres}
        nombres = sorted(self._por_nombre, key=len, reverse=True)
        # los nombres propios distinguen mayúsculas: «Martin» no casa con «martin» ni dentro de otra palabra
        self._regex = re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, nombres)) + r")(?![\w-])") if nombres else None

    def __len__(self):
        return len(self.autores)

    def __iter__(self):
        return iter(sorted(self.autores.values(), key=lambda a: a.nombre))

    def buscar(self, texto: str):
        """Coincidencias no solapadas, prefiriendo el nombre más largo: (inicio, fin, id)."""
        if not self._regex:
            return []
        return [(m.start(), m.end(), self._por_nombre[m.group(0)]) for m in self._regex.finditer(texto)]


def _esquema(esquemas: Path | None) -> Draft202012Validator:
    ruta = (esquemas or RAIZ_REPO / "schemas") / "autores.schema.json"
    return Draft202012Validator(json.loads(ruta.read_text(encoding="utf8")))


def leer(carpeta: Path, esquemas: Path | None = None) -> tuple[Autores | None, list[str]]:
    """Lee autores.yaml. Sin fichero no hay autores (no es un error)."""
    carpeta = Path(carpeta)
    f = carpeta / FICHERO
    if not f.is_file():
        return None, []
    try:
        datos = yaml.safe_load(f.read_text(encoding="utf8")) or []
    except yaml.YAMLError as e:
        return None, [f"{FICHERO}: YAML inválido ({e})"]
    errores = [f"{FICHERO}: [{'/'.join(map(str, e.path)) or '(raíz)'}] {e.message}"
               for e in sorted(_esquema(esquemas).iter_errors(datos), key=lambda e: list(map(str, e.path)))]
    if errores:
        return None, errores
    autores, ids, nombres = [], set(), {}
    for d in datos:
        if d["id"] in ids:
            errores.append(f"{FICHERO}: id duplicado «{d['id']}»")
        ids.add(d["id"])
        foto = None
        if d.get("foto"):
            p = d["foto"]
            ruta = carpeta / CARPETA_FOTOS / p["fichero"]
            if not FOTO_RE.match(p["fichero"]):
                errores.append(f"{FICHERO}: «{d['id']}»: nombre de foto no válido «{p['fichero']}»")
            elif not ruta.is_file():
                errores.append(f"{FICHERO}: «{d['id']}»: no existe {CARPETA_FOTOS}/{p['fichero']}")
            elif ruta.stat().st_size > MAX_FOTO:
                errores.append(f"{FICHERO}: «{d['id']}»: la foto pesa más de {MAX_FOTO // 1000} kB")
            else:
                foto = Foto(fichero=p["fichero"], autor=p["autor"], licencia=p["licencia"], fuente=p["fuente"],
                            url_licencia=p.get("url_licencia"))
        a = Autor(id=d["id"], nombre=d["nombre"], bio=" ".join(d["bio"].split()), alias=tuple(d.get("alias") or ()),
                  enlaces=tuple((e["titulo"], e["url"]) for e in d.get("enlaces") or ()), foto=foto)
        for n in a.nombres:
            previo = nombres.get(n)
            if previo and previo != a.id:
                errores.append(f"{FICHERO}: «{n}» está en «{previo}» y en «{a.id}»")
            nombres[n] = a.id
        autores.append(a)
    return (None if errores else Autores(autores)), errores


def ruta_foto(carpeta: Path, fichero: str) -> Path | None:
    """Ruta de una foto de autor si el nombre es válido y el fichero existe (nunca fuera de autores/)."""
    if not FOTO_RE.match(fichero):
        return None
    ruta = Path(carpeta) / CARPETA_FOTOS / fichero
    return ruta if ruta.is_file() else None
