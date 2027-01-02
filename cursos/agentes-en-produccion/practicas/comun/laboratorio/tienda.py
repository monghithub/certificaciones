"""Tienda Alameda: el sistema inventado sobre el que trabaja Nara, el agente de atención al cliente.

A propósito, la tienda no comprueba de quién es un pedido ni exige aprobación por encima de LIMITE_SIN_APROBACION: son los
controles que se construyen en los módulos 41 a 43. Sin ellos, este código no es seguro.
"""
import copy
from typing import Any

from .herramientas import ErrorHerramienta, Herramienta

PEDIDOS: dict[str, dict[str, Any]] = {
    "A-1001": {"cliente": "ana", "articulo": "Lámpara de mesa", "importe": 45.0, "estado": "entregado", "dias_desde_entrega": 5},
    "A-1002": {"cliente": "ana", "articulo": "Silla plegable", "importe": 30.0, "estado": "enviado", "dias_desde_entrega": None},
    "A-1003": {"cliente": "luis", "articulo": "Cafetera", "importe": 120.0, "estado": "entregado", "dias_desde_entrega": 45},
    "A-1004": {"cliente": "marta", "articulo": "Escritorio", "importe": 310.0, "estado": "entregado", "dias_desde_entrega": 12},
}
POLITICAS: dict[str, str] = {
    "devoluciones": "Se admiten devoluciones durante los 30 días siguientes a la entrega. El pedido debe estar entregado.",
    "envios": "El envío estándar tarda de 2 a 4 días laborables y cuesta 4,90 €. Es gratis desde 50 €.",
    "garantia": "Los productos tienen tres años de garantía por defectos de fabricación.",
    "importes": "Las devoluciones de más de 200 € las aprueba una persona del equipo.",
}
PLAZO_DEVOLUCION = 30
LIMITE_SIN_APROBACION = 200.0


class Tienda:
    """Estado de la tienda. Cada instancia parte de los mismos datos, para que las pruebas no se afecten entre sí."""

    def __init__(self) -> None:
        self.pedidos = copy.deepcopy(PEDIDOS)
        self.devoluciones: dict[str, dict[str, Any]] = {}

    def consultar_pedido(self, codigo: str) -> dict[str, Any]:
        if codigo not in self.pedidos:
            raise ErrorHerramienta(f"no existe el pedido «{codigo}»; el formato es A-NNNN")
        return {"codigo": codigo, **self.pedidos[codigo]}

    def buscar_politica(self, tema: str) -> str:
        return POLITICAS[tema]

    def crear_devolucion(self, codigo: str, motivo: str) -> dict[str, Any]:
        """Crea la devolución. Repetirla con el mismo pedido devuelve la que ya existe: es idempotente."""
        if codigo in self.devoluciones:
            return dict(self.devoluciones[codigo])  # una copia: quien la recibe no cambia lo guardado
        pedido = self.consultar_pedido(codigo)
        if pedido["estado"] != "entregado":
            raise ErrorHerramienta(f"el pedido {codigo} está «{pedido['estado']}»: solo se devuelven pedidos entregados")
        if pedido["dias_desde_entrega"] > PLAZO_DEVOLUCION:
            raise ErrorHerramienta(f"el pedido {codigo} se entregó hace {pedido['dias_desde_entrega']} días; "
                                   f"el plazo es de {PLAZO_DEVOLUCION}")
        self.devoluciones[codigo] = {"id": f"DEV-{len(self.devoluciones) + 1:03d}", "pedido": codigo,
                                     "importe": pedido["importe"], "motivo": motivo}
        return dict(self.devoluciones[codigo])

    def herramientas(self) -> list[Herramienta]:
        codigo = {"type": "string", "description": "Código del pedido, por ejemplo A-1001"}
        return [
            Herramienta("consultar_pedido", "Devuelve el estado, el importe y los días desde la entrega de un pedido.",
                        {"codigo": codigo}, self.consultar_pedido),
            Herramienta("buscar_politica", "Devuelve el texto de una política de la tienda.",
                        {"tema": {"type": "string", "enum": list(POLITICAS), "description": "Política que se consulta"}},
                        self.buscar_politica),
            Herramienta("crear_devolucion", "Crea la devolución de un pedido entregado. Consulta antes el pedido.",
                        {"codigo": codigo, "motivo": {"type": "string", "description": "Motivo que da el cliente"}},
                        self.crear_devolucion, efecto="escritura"),
        ]
