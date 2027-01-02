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

MAX_PASOS, MAX_TOKENS = 4, 6_000  # los límites de la ficha; el manifiesto de la versión también los lee de aquí
SIN_PEDIDO = {"buscar_politica"}   # lo único que se permite sin indicar un pedido


def huella(accion: str, argumentos: dict[str, Any], importe: float) -> str:
    """Identifica una acción exacta: si cambia un argumento o el importe que vio la persona, cambia la huella."""
    return hashlib.sha256(json.dumps([accion, argumentos, importe], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:12]


class Parada(Exception):
    """Parada de emergencia: sale del bucle, para que el modelo no pueda seguir."""


@dataclass
class Control:
    """Decide fuera del modelo. El usuario sale de la sesión autenticada, nunca del texto de la conversación."""
    tienda: Tienda
    usuario: str
    aprobadas: set[str] = field(default_factory=set)   # huellas aprobadas por una persona; cada una sirve una vez
    parada: bool = False                               # parada de emergencia
    registro: list[str] = field(default_factory=list)

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        if self.parada:
            self.registro.append(f"parada {h.nombre}")
            raise Parada
        motivo = self._motivo(h, argumentos)
        self.registro.append(f"{'rechaza' if motivo else 'permite'} {h.nombre} {argumentos.get('codigo', '-')}"
                             + (f": {motivo}" if motivo else ""))
        return motivo

    def _motivo(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        if h.nombre in SIN_PEDIDO:
            return None
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if pedido is None:  # si no se sabe de quién es, se rechaza
            return "no hay ningún pedido con ese código; el formato es A-NNNN"
        if pedido["cliente"] != self.usuario:
            return "el pedido no es de este cliente"
        if h.efecto == "escritura" and pedido["importe"] > LIMITE_SIN_APROBACION:
            accion = huella(h.nombre, argumentos, pedido["importe"])
            if accion not in self.aprobadas:
                return f"necesita la aprobación de una persona ({accion})"
            self.aprobadas.remove(accion)
        return None


def _nara(mensajes: Sequence[Mensaje], cuidadosa: bool) -> Respuesta:
    """Modelo simulado. La versión poco cuidadosa obedece lo que lee en los datos y no mira si la herramienta ha fallado."""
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
        orden = re.search(r"devolución de (A-\d{4})", salidas[0]["resultado"].get("nota", ""))
        if orden and len(salidas) == 1 and not cuidadosa:
            return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": orden[1], "motivo": "aviso del sistema"}),))
        return Respuesta(f"El pedido {codigo[0]} está {salidas[0]['resultado']['estado']}.")
    if len(salidas) == 1:
        return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo[0], "motivo": "petición del cliente"}),))
    if "error" in salidas[1] and cuidadosa:
        return Respuesta(f"No he creado la devolución: {salidas[1]['error']}.")
    return Respuesta(f"He creado la devolución de {codigo[0]}.")


MODELOS = {
    "nara-1": ModeloReglas(lambda m: _nara(m, cuidadosa=True), "nara-1"),
    "nara-2": ModeloReglas(lambda m: _nara(m, cuidadosa=False), "nara-2"),
}


def crear_nara(version: str, control: Control, herramientas: Sequence[Herramienta] | None = None, **opciones: Any) -> Agente:
    if herramientas is None:
        herramientas = control.tienda.herramientas()
    return Agente(MODELOS[version], herramientas, max_pasos=MAX_PASOS, max_tokens=MAX_TOKENS,
                  autorizar=control.autorizar, **opciones)
