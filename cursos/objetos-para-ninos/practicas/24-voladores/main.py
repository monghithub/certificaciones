from abc import ABC, abstractmethod
from typing import Protocol


class Volador(Protocol):
    def volar(self) -> str: ...


class Animal(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    @abstractmethod
    def sonido(self) -> str: ...

    def presentarse(self) -> str:
        return f"{self.nombre} dice {self.sonido()}"


class Pajaro(Animal):
    def sonido(self) -> str:
        return "¡pío!"

    def volar(self) -> str:
        return f"{self.nombre} vuela batiendo las alas"


class Avion:
    def volar(self) -> str:
        return "El avión vuela con sus motores"


def exhibicion(voladores: list[Volador]) -> None:
    for volador in voladores:
        print(volador.volar())


pipo = Pajaro("Pipo")
print(pipo.presentarse())
exhibicion([pipo, Avion()])
