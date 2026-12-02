from collections.abc import Callable
from typing import Protocol


# Estrategia: el cálculo del descuento es intercambiable
class Descuento(Protocol):
    def aplicar(self, importe: int) -> int: ...


class SinDescuento:
    def aplicar(self, importe: int) -> int:
        return importe


class Porcentaje:
    def __init__(self, porcentaje: int) -> None:
        self._porcentaje = porcentaje

    def aplicar(self, importe: int) -> int:
        return importe - importe * self._porcentaje // 100


# Fábrica: crea el descuento a partir del nombre de la campaña
CAMPANAS: dict[str, Callable[[], Descuento]] = {
    "ninguna": SinDescuento,
    "rebajas": lambda: Porcentaje(20),
}


def descuento_para(campana: str) -> Descuento:
    try:
        return CAMPANAS[campana]()
    except KeyError:
        raise ValueError(f"campaña desconocida: {campana}") from None


# Observador: la caja avisa a quien se suscriba, sin conocerlos
class Caja:
    def __init__(self) -> None:
        self._suscriptores: list[Callable[[int], None]] = []

    def suscribir(self, suscriptor: Callable[[int], None]) -> None:
        self._suscriptores.append(suscriptor)

    def cobrar(self, importe: int, descuento: Descuento) -> None:
        total = descuento.aplicar(importe)
        for s in self._suscriptores:
            s(total)


# Decorador: añade comportamiento envolviendo a otro objeto del mismo tipo
class DescuentoConTope:
    def __init__(self, envuelto: Descuento, tope: int) -> None:
        self._envuelto = envuelto
        self._tope = tope

    def aplicar(self, importe: int) -> int:
        con_descuento = self._envuelto.aplicar(importe)
        return max(con_descuento, importe - self._tope)  # nunca descuenta más del tope


caja = Caja()
caja.suscribir(lambda total: print(f"Contabilidad: {total}"))
caja.suscribir(lambda total: print(f"Fidelización: {total // 100} puntos"))

caja.cobrar(10000, descuento_para("ninguna"))
caja.cobrar(10000, descuento_para("rebajas"))
caja.cobrar(10000, DescuentoConTope(descuento_para("rebajas"), 1000))
