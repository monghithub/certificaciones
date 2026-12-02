from typing import Any


# Descriptor: controla el acceso a un atributo desde la clase que lo usa
class Positivo:
    def __set_name__(self, propietario: type, nombre: str) -> None:
        self._nombre = "_" + nombre

    def __get__(self, obj: Any, tipo: type | None = None) -> int:
        return getattr(obj, self._nombre)

    def __set__(self, obj: Any, valor: int) -> None:
        if valor <= 0:
            raise ValueError(f"{self._nombre[1:]} debe ser positivo: {valor}")
        setattr(obj, self._nombre, valor)


# __init_subclass__: la superclase se entera de cada subclase al definirse
class Exportador:
    registro: dict[str, type["Exportador"]] = {}

    def __init_subclass__(cls, formato: str, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        Exportador.registro[formato] = cls


class ExportadorCsv(Exportador, formato="csv"):
    pass


class ExportadorJson(Exportador, formato="json"):
    pass


class Producto:
    precio = Positivo()  # un mismo descriptor sirve para muchos atributos
    stock = Positivo()

    def __init__(self, precio: int, stock: int) -> None:
        self.precio = precio
        self.stock = stock


taza = Producto(450, 10)
print("Precio:", taza.precio, "stock:", taza.stock)
try:
    taza.stock = 0
except ValueError as e:
    print("Rechazado:", e)
print("Formatos:", sorted(Exportador.registro))
print("Atributos de la clase:", [n for n in vars(Producto) if not n.startswith("__")])
print("Llamada por nombre:", getattr(taza, "precio"))
