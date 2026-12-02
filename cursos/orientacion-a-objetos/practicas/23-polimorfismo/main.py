from functools import singledispatchmethod


class Figura:
    def nombre(self) -> str:
        return "figura"

    def area(self) -> int:
        return 0


class Rectangulo(Figura):
    def __init__(self, ancho: int, alto: int) -> None:
        self._ancho = ancho
        self._alto = alto

    def nombre(self) -> str:
        return f"rectángulo {self._ancho}x{self._alto}"

    def area(self) -> int:
        return self._ancho * self._alto


class Cuadrado(Rectangulo):
    def __init__(self, lado: int) -> None:
        super().__init__(lado, lado)


class Triangulo(Figura):
    def __init__(self, base: int, altura: int) -> None:
        self._base = base
        self._altura = altura

    def nombre(self) -> str:
        return f"triángulo {self._base}x{self._altura}"

    def area(self) -> int:
        return self._base * self._altura // 2


class Escalador:
    # Python no tiene sobrecarga; singledispatchmethod elige por el tipo del primer argumento
    @singledispatchmethod
    def escalar(self, factor: object) -> str:
        raise TypeError(f"tipo no admitido: {type(factor).__name__}")

    @escalar.register
    def _(self, factor: int) -> str:
        return f"entero {factor}"

    @escalar.register
    def _(self, factor: str) -> str:
        return f"texto {factor}"


figuras: list[Figura] = [Rectangulo(3, 4), Cuadrado(5), Triangulo(6, 3)]
total = 0
for f in figuras:
    # despacho dinámico: se ejecuta el area() de la clase real del objeto
    print(f"{f.nombre()} -> {f.area()}")
    total += f.area()
print("Área total:", total)

e = Escalador()
print(e.escalar(2))
print(e.escalar("doble"))
