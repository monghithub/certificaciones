class Instrumento:
    def nombre(self) -> str:
        return "El instrumento"

    def tocar(self) -> str:
        return "..."


class Tambor(Instrumento):
    def nombre(self) -> str:
        return "El tambor"

    def tocar(self) -> str:
        return "¡Pom, pom!"


class Flauta(Instrumento):
    def nombre(self) -> str:
        return "La flauta"

    def tocar(self) -> str:
        return "¡Fiu, fiu!"


class Guitarra(Instrumento):
    def nombre(self) -> str:
        return "La guitarra"

    def tocar(self) -> str:
        return "¡Tlan, tlan!"


orquesta: list[Instrumento] = [Tambor(), Flauta(), Guitarra()]
for instrumento in orquesta:
    print(f"{instrumento.nombre()} hace {instrumento.tocar()}")
