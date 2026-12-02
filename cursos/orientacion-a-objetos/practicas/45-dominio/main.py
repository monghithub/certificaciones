from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class Dinero:
    centimos: int

    def __post_init__(self) -> None:
        if self.centimos < 0:
            raise ValueError("importe negativo")

    def mas(self, otro: "Dinero") -> "Dinero":
        return Dinero(self.centimos + otro.centimos)

    def por(self, n: int) -> "Dinero":
        return Dinero(self.centimos * n)


class Linea:
    """Entidad interna del agregado: solo se crea y cambia a través del pedido."""

    def __init__(self, articulo: str, unidades: int, precio: Dinero) -> None:
        self.articulo = articulo
        self._unidades = unidades
        self._precio = precio

    def importe(self) -> Dinero:
        return self._precio.por(self._unidades)

    def sumar(self, mas: int) -> None:
        self._unidades += mas


class Estado(Enum):
    ABIERTO = "ABIERTO"
    CONFIRMADO = "CONFIRMADO"


class Pedido:
    """Raíz del agregado: protege los invariantes de todo el conjunto."""

    LIMITE = Dinero(50000)

    def __init__(self, id_: str) -> None:
        self._id = id_
        self._lineas: list[Linea] = []
        self._estado = Estado.ABIERTO

    def anadir(self, articulo: str, unidades: int, precio: Dinero) -> None:
        if self._estado is not Estado.ABIERTO:
            raise RuntimeError(f"el pedido {self._id} ya está confirmado")
        if unidades <= 0:
            raise ValueError("unidades no válidas")
        if self.total().mas(precio.por(unidades)).centimos > Pedido.LIMITE.centimos:
            raise RuntimeError(f"superaría el límite de {Pedido.LIMITE.centimos}")
        for linea in self._lineas:
            if linea.articulo == articulo:  # mismo artículo: se suma a su línea
                linea.sumar(unidades)
                return
        self._lineas.append(Linea(articulo, unidades, precio))

    def confirmar(self) -> None:
        if not self._lineas:
            raise RuntimeError("no se puede confirmar un pedido vacío")
        self._estado = Estado.CONFIRMADO

    def total(self) -> Dinero:
        t = Dinero(0)
        for linea in self._lineas:
            t = t.mas(linea.importe())
        return t

    def resumen(self) -> str:
        return f"{self._id} {self._estado.value}: {len(self._lineas)} líneas, total {self.total().centimos}"


def intentar(accion: Callable[[], None]) -> None:
    try:
        accion()
    except (RuntimeError, ValueError) as e:
        print("Rechazado:", e)


p = Pedido("P-1")
intentar(p.confirmar)
p.anadir("taza", 2, Dinero(450))
p.anadir("taza", 1, Dinero(450))
intentar(lambda: p.anadir("cafetera", 1, Dinero(49000)))
p.confirmar()
intentar(lambda: p.anadir("té", 1, Dinero(300)))
print(p.resumen())
