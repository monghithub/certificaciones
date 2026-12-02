class Empleado:
    def __init__(self, nombre: str, sueldo_base: int) -> None:
        self._nombre = nombre
        self._sueldo_base = sueldo_base

    def sueldo(self) -> int:
        return self._sueldo_base

    def nombre(self) -> str:
        return self._nombre

    def __str__(self) -> str:
        return f"{self._nombre} cobra {self.sueldo()}"


class Responsable(Empleado):
    def __init__(self, nombre: str, sueldo_base: int, complemento: int) -> None:
        super().__init__(nombre, sueldo_base)  # inicializa la parte de Empleado
        self._complemento = complemento

    def sueldo(self) -> int:
        return super().sueldo() + self._complemento  # reutiliza el cálculo de la superclase


eva = Empleado("Eva", 2000)
raul = Responsable("Raúl", 2000, 600)
print(eva)
print(raul)
print("¿Raúl es un Empleado?", "sí" if isinstance(raul, Empleado) else "no")
print("Superclase de Responsable:", Responsable.__base__.__name__)
print("Superclase de Empleado:", Empleado.__base__.__name__)
