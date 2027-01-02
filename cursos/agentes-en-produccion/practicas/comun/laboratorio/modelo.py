"""Modelos de lenguaje del laboratorio: simulados (repetibles) y uno real servido por Ollama."""
import json
import math
import os
import urllib.request
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any, Protocol

Mensaje = dict[str, Any]  # {"role": "system" | "user" | "assistant" | "tool", "content": "…", …}


@dataclass(frozen=True)
class Llamada:
    """Petición del modelo para usar una herramienta. La aplicación decide si la ejecuta."""
    nombre: str
    argumentos: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Uso:
    entrada: int = 0
    salida: int = 0

    def __add__(self, otro: "Uso") -> "Uso":
        return Uso(self.entrada + otro.entrada, self.salida + otro.salida)


@dataclass(frozen=True)
class Respuesta:
    texto: str = ""
    llamadas: tuple[Llamada, ...] = ()
    uso: Uso = Uso()


class Modelo(Protocol):
    nombre: str

    def responder(self, mensajes: Sequence[Mensaje], herramientas: Sequence[dict[str, Any]] = ()) -> Respuesta: ...


def contar_tokens(texto: str) -> int:
    """Aproximación de cuatro caracteres por token. Sirve para el laboratorio; un modelo real usa su tokenizador."""
    return math.ceil(len(texto) / 4)


def _con_uso(r: Respuesta, mensajes: Sequence[Mensaje], herramientas: Sequence[dict[str, Any]]) -> Respuesta:
    """Añade el consumo estimado a una respuesta simulada que no lo trae."""
    if r.uso != Uso():
        return r
    entrada = contar_tokens(json.dumps([list(mensajes), list(herramientas)], ensure_ascii=False))
    salida = contar_tokens(r.texto + "".join(l.nombre + json.dumps(l.argumentos, ensure_ascii=False) for l in r.llamadas))
    return Respuesta(r.texto, r.llamadas, Uso(entrada, salida))


class ModeloGuion:
    """Devuelve, en orden, las respuestas de un guion. Un elemento que sea una excepción se lanza."""

    def __init__(self, guion: Sequence[Respuesta | Exception], nombre: str = "simulado-guion") -> None:
        self.nombre = nombre
        self._guion = list(guion)
        self.peticiones: list[list[Mensaje]] = []  # lo que ha recibido, para inspeccionarlo

    def responder(self, mensajes: Sequence[Mensaje], herramientas: Sequence[dict[str, Any]] = ()) -> Respuesta:
        self.peticiones.append([dict(m) for m in mensajes])
        if not self._guion:
            raise RuntimeError("el guion no tiene más respuestas")
        r = self._guion.pop(0)
        if isinstance(r, Exception):
            raise r
        return _con_uso(r, mensajes, herramientas)


class ModeloReglas:
    """Decide la respuesta con una función de los mensajes. Para simular errores al azar, usa random.Random(semilla) en ella."""

    def __init__(self, regla: Callable[[Sequence[Mensaje]], Respuesta], nombre: str = "simulado-reglas") -> None:
        self.nombre = nombre
        self._regla = regla

    def responder(self, mensajes: Sequence[Mensaje], herramientas: Sequence[dict[str, Any]] = ()) -> Respuesta:
        return _con_uso(self._regla(mensajes), mensajes, herramientas)


class ModeloOllama:
    """Modelo real servido por Ollama (POST /api/chat). Su salida varía aunque se fije la semilla en otra máquina."""

    def __init__(self, nombre: str | None = None, url: str | None = None, *, temperatura: float = 0.0,
                 semilla: int | None = 7, formato: dict[str, Any] | str | None = None, limite: float = 180.0) -> None:
        self.nombre = nombre or os.environ.get("MODELO", "qwen3:1.7b")
        self._url = (url or os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")).rstrip("/") + "/api/chat"
        self._opciones: dict[str, Any] = {"temperature": temperatura}
        if semilla is not None:
            self._opciones["seed"] = semilla
        self._formato = formato  # esquema JSON para pedir una salida estructurada
        self._limite = limite

    def responder(self, mensajes: Sequence[Mensaje], herramientas: Sequence[dict[str, Any]] = ()) -> Respuesta:
        cuerpo: dict[str, Any] = {"model": self.nombre, "messages": list(mensajes), "stream": False, "think": False,
                                  "options": self._opciones}
        if herramientas:
            cuerpo["tools"] = list(herramientas)
        if self._formato is not None:
            cuerpo["format"] = self._formato
        peticion = urllib.request.Request(self._url, json.dumps(cuerpo).encode(), {"Content-Type": "application/json"})
        with urllib.request.urlopen(peticion, timeout=self._limite) as r:
            datos = json.load(r)
        if datos.get("done_reason") == "length":  # una respuesta cortada no es una respuesta final
            raise RuntimeError("el modelo ha agotado el límite de tokens de salida o de contexto")
        m = datos["message"]
        llamadas = tuple(Llamada(t["function"]["name"], t["function"].get("arguments") or {}) for t in m.get("tool_calls") or [])
        return Respuesta(m.get("content", ""), llamadas, Uso(datos.get("prompt_eval_count", 0), datos.get("eval_count", 0)))
