"""Corrección de respuestas, compartida por la CLI (scripts/quiz.py) y la consola web."""

import re

TIPOS = ("multiple_choice", "multiple_response", "ordering", "matching", "completar")
HUECO = re.compile(r"\[\[(\d{1,2})\]\]")  # marcador de hueco en el código de una pregunta «completar»: [[1]], [[2]]…


def _normalizar(texto: str, mayusculas: bool) -> str:
    t = " ".join(str(texto).split())
    return t if mayusculas else t.lower()


def hueco_correcto(hueco: dict, respuesta: str) -> bool:
    may = hueco.get("mayusculas", True)
    return _normalizar(respuesta, may) in {_normalizar(r, may) for r in hueco["respuestas"]}


def solucion(p: dict) -> list:
    """Solución para mostrar: en «completar», la primera respuesta aceptada de cada hueco."""
    return [h["respuestas"][0] for h in p["huecos"]] if p["tipo"] == "completar" else p["correctas"]


def corregir(p: dict, respuesta) -> bool:
    """Corrección exacta. multiple_*: conjunto; ordering: secuencia; matching: conjunto de pares;
    completar: cada hueco debe coincidir con alguna de sus respuestas aceptadas."""
    if p["tipo"] == "completar":
        return len(respuesta) == len(p["huecos"]) and all(hueco_correcto(h, r) for h, r in zip(p["huecos"], respuesta))
    c = p["correctas"]
    if p["tipo"] in ("multiple_choice", "multiple_response"):
        return set(respuesta) == set(c)
    if p["tipo"] == "ordering":
        return list(respuesta) == list(c)
    return {tuple(x) for x in respuesta} == {tuple(x) for x in c}
