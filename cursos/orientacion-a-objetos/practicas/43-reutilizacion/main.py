# Herencia múltiple en diamante: Base <- Registrable, Exportable <- Informe
class Base:
    def etiqueta(self) -> list[str]:
        return ["base"]


class Registrable(Base):
    def etiqueta(self) -> list[str]:
        return ["registrable"] + super().etiqueta()  # super() sigue el MRO, no la superclase directa


class Exportable(Base):
    def etiqueta(self) -> list[str]:
        return ["exportable"] + super().etiqueta()


class Informe(Registrable, Exportable):
    pass


print([c.__name__ for c in Informe.__mro__])
print(Informe().etiqueta())  # cada clase una sola vez, en el orden del MRO


# Mixin: una clase pequeña que añade comportamiento y no se usa sola
class ReprMixin:
    def __repr__(self) -> str:
        campos = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({campos})"


class Pila(ReprMixin):
    def __init__(self) -> None:
        self.elementos: list[int] = []

    def apilar(self, x: int) -> None:
        self.elementos.append(x)


p = Pila()
p.apilar(1)
p.apilar(2)
print(p)
