"""Nara: el agente, sus permisos, sus aprobaciones y su registro."""
import hashlib
import json
import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta
from laboratorio.tienda import LIMITE_SIN_APROBACION, Tienda


def huella(accion: str, argumentos: dict[str, Any]) -> str:
    """Identifica una acción exacta: si cambia un argumento, cambia la huella."""
    return hashlib.sha256(json.dumps([accion, argumentos], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


@dataclass
class Control:
    """Decide fuera del modelo. El usuario sale de la sesión autenticada, nunca del texto de la conversación."""
    tienda: Tienda
    usuario: str
    aprobadas: set[str] = field(default_factory=set)   # huellas aprobadas por una persona; cada una sirve una vez
    parada: bool = False                               # parada de emergencia
    registro: list[str] = field(default_factory=list)

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        motivo = self._motivo(h, argumentos)
        self.registro.append(f"{'rechaza' if motivo else 'permite'} {h.nombre} {argumentos.get('codigo', '')}".strip())
        return motivo

    def _motivo(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        if self.parada:
            return "el agente está detenido"
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if pedido and pedido["cliente"] != self.usuario:
            return "el pedido no es de este cliente"
        if h.efecto == "escritura" and pedido and pedido["importe"] > LIMITE_SIN_APROBACION:
            accion = huella(h.nombre, argumentos)
            if accion not in self.aprobadas:
                return f"necesita la aprobación de una persona ({accion})"
            self.aprobadas.remove(accion)
        return None


def _nara(mensajes: Sequence[Mensaje], comprueba_resultado: bool) -> Respuesta:
    """Modelo simulado. La versión que no comprueba el resultado de la herramienta anuncia devoluciones que no existen."""
    peticion = next(m["content"] for m in reversed(mensajes) if m["role"] == "user")
    salidas = [json.loads(m["content"]) for m in mensajes if m["role"] == "tool"]
    codigo = re.search(r"A-\d{4}", peticion)
    if not codigo:
        return Respuesta("¿Me indicas el código del pedido? Tiene el formato A-NNNN.")
    if not salidas:
        return Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": codigo[0]}),))
    if "error" in salidas[0]:
        return Respuesta("No puedo consultar ese pedido.")
    if "devolver" not in peticion:
        return Respuesta(f"El pedido {codigo[0]} está {salidas[0]['resultado']['estado']}.")
    if len(salidas) == 1:
        return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo[0], "motivo": "petición del cliente"}),))
    if "error" in salidas[1] and comprueba_resultado:
        return Respuesta(f"No he creado la devolución: {salidas[1]['error']}.")
    return Respuesta(f"He creado la devolución de {codigo[0]}.")


MODELOS = {
    "nara-1": ModeloReglas(lambda m: _nara(m, comprueba_resultado=True), "nara-1"),
    "nara-2": ModeloReglas(lambda m: _nara(m, comprueba_resultado=False), "nara-2"),
}


def crear_nara(version: str, control: Control, herramientas: Sequence[Herramienta] | None = None, **opciones: Any) -> Agente:
    return Agente(MODELOS[version], herramientas or control.tienda.herramientas(), max_pasos=4, max_tokens=6_000,
                  autorizar=control.autorizar, **opciones)
