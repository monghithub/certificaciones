from collections.abc import Callable, Sequence


class Rectangulo:
    def __init__(self, ancho: int, alto: int) -> None:
        self.ancho = ancho
        self.alto = alto

    def set_ancho(self, ancho: int) -> None:
        self.ancho = ancho

    def area(self) -> int:
        return self.ancho * self.alto


# Viola Liskov: cambia lo que promete set_ancho (que el alto no cambia)
class Cuadrado(Rectangulo):
    def __init__(self, lado: int) -> None:
        super().__init__(lado, lado)

    def set_ancho(self, ancho: int) -> None:
        self.ancho = ancho
        self.alto = ancho


# Quien usa un Rectangulo confía en que cambiar el ancho no toca el alto
def duplicar_ancho(r: Rectangulo) -> str:
    antes = r.area()
    r.set_ancho(r.ancho * 2)
    return f"{antes} -> {r.area()}" + (" (lo esperado)" if r.area() == antes * 2 else " (¡sorpresa!)")


# Covarianza: Sequence es de solo lectura, así que Sequence[int] sirve donde se pide Sequence[float]
def sumar(numeros: Sequence[float]) -> float:
    return float(sum(numeros))


# Contravarianza: una función que acepta object sirve donde se pide una que acepte int
def aplicar(f: Callable[[int], None], valores: list[int]) -> None:
    for v in valores:
        f(v)


print("Rectángulo:", duplicar_ancho(Rectangulo(2, 3)))
print("Cuadrado:", duplicar_ancho(Cuadrado(3)))
print("Suma de enteros:", sumar([1, 2, 3]))
print("Suma de decimales:", sumar([1.5, 2.5]))
recogidos: list[object] = []
aplicar(recogidos.append, [1, 2, 3])
print("Recogidos:", recogidos)
