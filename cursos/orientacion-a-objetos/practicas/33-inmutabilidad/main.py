from dataclasses import dataclass


# Objeto de valor inmutable: frozen=True genera __init__, __eq__, __hash__ y __repr__ y prohíbe asignar
@dataclass(frozen=True)
class Dinero:
    centimos: int
    moneda: str

    def __post_init__(self) -> None:  # valida tras el __init__ generado
        if self.centimos < 0:
            raise ValueError("céntimos negativos")

    def sumar(self, otro: "Dinero") -> "Dinero":  # no cambia este objeto: devuelve otro
        if self.moneda != otro.moneda:
            raise ValueError("monedas distintas")
        return Dinero(self.centimos + otro.centimos, self.moneda)


# Copia defensiva: la cesta no comparte su lista con quien se la pasó
@dataclass(frozen=True)
class Cesta:
    articulos: tuple[str, ...]

    def __init__(self, articulos: list[str]) -> None:
        object.__setattr__(self, "articulos", tuple(articulos))


cinco = Dinero(500, "EUR")
total = cinco.sumar(Dinero(250, "EUR"))
print(f"{cinco} + 250 = {total}")
print("¿Iguales por valor?", total == Dinero(750, "EUR"))

lista = ["pan", "leche"]
cesta = Cesta(lista)
lista.append("huevos")  # cambia la lista original, no la de la cesta
print("Cesta:", list(cesta.articulos))
try:
    cesta.articulos = ("café",)
except AttributeError:
    print("No se puede cambiar la cesta")
