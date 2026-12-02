from collections.abc import Callable
from dataclasses import dataclass
from functools import reduce


@dataclass(frozen=True)
class Venta:
    producto: str
    importe: int
    region: str


# Una función que devuelve otra captura las variables de su entorno: es un cierre
def con_iva(porcentaje: int) -> Callable[[int], int]:
    return lambda importe: importe + importe * porcentaje // 100


ventas = [Venta("taza", 900, "norte"), Venta("tetera", 2000, "sur"),
          Venta("té", 300, "norte"), Venta("cafetera", 4500, "norte")]

# Estilo funcional: datos inmutables y una tubería de transformaciones sin estado
iva21 = con_iva(21)
total = sum(iva21(v.importe) for v in ventas if v.region == "norte")
print("Total norte con IVA:", total)


# Las funciones son objetos: se guardan, se pasan y se componen
def componer(*fs: Callable[[str], str]) -> Callable[[str], str]:
    return lambda x: reduce(lambda acc, f: f(acc), fs, x)


print(componer(str.upper, lambda s: f"*{s}*")("oferta"))
print("Una función también es un objeto con atributos:", con_iva.__name__)
