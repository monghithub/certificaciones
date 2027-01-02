"""Agente mínimo con límites. El módulo 12 construye esta pieza paso a paso.

Si se detiene por un límite, el texto sale vacío aunque ya se haya escrito algo: quien lo use debe mirar `motivo` y
`trayectoria`. El historial de una ejecución cortada por `max_tokens` termina en una llamada sin resultado.
"""
import json
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any

from .herramientas import ErrorHerramienta, Herramienta
from .modelo import Llamada, Mensaje, Modelo, Uso

INSTRUCCIONES = ("Eres Nara, el agente de atención al cliente de Tienda Alameda. Responde en español, de forma breve. "
                 "Usa las herramientas para consultar datos y no inventes ninguno.")


@dataclass
class Resultado:
    texto: str
    motivo: str  # "respuesta", "max_pasos" o "max_tokens"
    pasos: int
    uso: Uso
    trayectoria: list[tuple[str, dict[str, Any]]] = field(default_factory=list)  # llamadas pedidas, en orden
    mensajes: list[Mensaje] = field(default_factory=list)


@dataclass
class Agente:
    modelo: Modelo
    herramientas: Sequence[Herramienta]
    instrucciones: str = INSTRUCCIONES
    max_pasos: int = 6
    max_tokens: int = 20_000
    autorizar: Callable[[Herramienta, dict[str, Any]], str | None] | None = None  # devuelve el motivo del rechazo, o None
    al_ocurrir: Callable[[str, dict[str, Any]], None] | None = None  # recibe cada suceso: "modelo" o "herramienta"

    def _avisar(self, suceso: str, **datos: Any) -> None:
        if self.al_ocurrir:
            self.al_ocurrir(suceso, datos)

    def _usar(self, llamada: Llamada) -> dict[str, Any]:
        """Ejecuta una llamada. Los errores previstos vuelven al modelo como datos, para que se corrija."""
        h = next((h for h in self.herramientas if h.nombre == llamada.nombre), None)
        if h is None:
            return {"error": f"no existe la herramienta «{llamada.nombre}»"}
        try:
            h.validar(llamada.argumentos)
            if self.autorizar and (rechazo := self.autorizar(h, llamada.argumentos)):
                return {"error": f"acción no autorizada: {rechazo}"}
            return {"resultado": h.ejecutar(llamada.argumentos)}
        except ErrorHerramienta as e:
            return {"error": str(e)}

    def ejecutar(self, peticion: str, historial: Sequence[Mensaje] = ()) -> Resultado:
        mensajes: list[Mensaje] = [{"role": "system", "content": self.instrucciones}, *historial,
                                   {"role": "user", "content": peticion}]
        esquemas = [h.esquema() for h in self.herramientas]
        uso, trayectoria = Uso(), []
        for paso in range(1, self.max_pasos + 1):
            r = self.modelo.responder(mensajes, esquemas)
            uso += r.uso
            self._avisar("modelo", paso=paso, modelo=self.modelo.nombre, uso=r.uso, llamadas=len(r.llamadas))
            mensajes.append({"role": "assistant", "content": r.texto, **({"tool_calls": [
                {"function": {"name": l.nombre, "arguments": l.argumentos}} for l in r.llamadas]} if r.llamadas else {})})
            if not r.llamadas:
                return Resultado(r.texto, "respuesta", paso, uso, trayectoria, mensajes)
            if uso.entrada + uso.salida > self.max_tokens:
                return Resultado("", "max_tokens", paso, uso, trayectoria, mensajes)
            for llamada in r.llamadas:
                trayectoria.append((llamada.nombre, llamada.argumentos))
                salida = self._usar(llamada)
                self._avisar("herramienta", paso=paso, nombre=llamada.nombre, argumentos=llamada.argumentos, salida=salida)
                mensajes.append({"role": "tool", "tool_name": llamada.nombre, "content": json.dumps(salida, ensure_ascii=False)})
        return Resultado("", "max_pasos", self.max_pasos, uso, trayectoria, mensajes)
