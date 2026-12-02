from typing import Protocol, Self


class Comparable(Protocol):
    def __lt__(self, otro: Self, /) -> bool: ...


# Clase genérica con la sintaxis de Python 3.12+ (PEP 695): la comprueba un verificador de tipos
class Pila[T]:
    def __init__(self) -> None:
        self._elementos: list[T] = []

    def apilar(self, elemento: T) -> None:
        self._elementos.append(elemento)

    def desapilar(self) -> T:
        if not self._elementos:
            raise IndexError("pila vacía")
        return self._elementos.pop()

    def tamano(self) -> int:
        return len(self._elementos)


# Función genérica con límite: T debe poder compararse
def mayor[T: Comparable](valores: list[T]) -> T:
    resultado = valores[0]
    for v in valores:
        if resultado < v:
            resultado = v
    return resultado


pila: Pila[str] = Pila()
pila.apilar("a")
pila.apilar("b")
cima = pila.desapilar()
print(f"Cima: {cima}, quedan {pila.tamano()}")
print("Mayor número:", mayor([3, 9, 4]))
print("Mayor texto:", mayor(["pera", "uva", "kiwi"]))

# En ejecución los parámetros de tipo no se comprueban: esto funciona aunque la anotación diga str
pila.apilar(42)  # type: ignore[arg-type]
print("¿Misma clase?", type(Pila[str]()) is type(Pila[int]()))
