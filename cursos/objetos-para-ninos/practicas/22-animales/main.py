class Animal:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    def hablar(self) -> str:
        return "..."

    def presentarse(self) -> str:
        return f"Soy {self.nombre} y digo {self.hablar()}"


class Perro(Animal):
    def __init__(self, nombre: str) -> None:
        super().__init__(nombre)

    def hablar(self) -> str:
        return "¡guau!"


class Gato(Animal):
    def __init__(self, nombre: str) -> None:
        super().__init__(nombre)

    def hablar(self) -> str:
        return "¡miau!"

    def presentarse(self) -> str:
        return super().presentarse() + " y ronroneo"


toby = Perro("Toby")
misi = Gato("Misi")
burbuja = Animal("Burbuja")
print(toby.presentarse())
print(misi.presentarse())
print(burbuja.presentarse())

print(isinstance(toby, Animal))
print(Perro.__base__.__name__)
print(Animal.__base__.__name__)
