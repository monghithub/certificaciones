class Dinero:
    creados = 0  # atributo de clase: uno para todas las instancias

    def __init__(self, centimos: int, moneda: str) -> None:
        self._centimos = centimos
        self._moneda = moneda
        Dinero.creados += 1

    @classmethod
    def total_creados(cls) -> int:  # método de clase: recibe la clase, no una instancia
        return cls.creados

    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Dinero):
            return NotImplemented
        return (self._centimos, self._moneda) == (otro._centimos, otro._moneda)

    def __hash__(self) -> int:  # obligatorio si se redefine __eq__ y se quiere usar en conjuntos
        return hash((self._centimos, self._moneda))

    def __repr__(self) -> str:
        return f"Dinero({self._centimos}, {self._moneda})"


a = Dinero(500, "EUR")
b = Dinero(500, "EUR")
c = Dinero(500, "USD")
print("a is b:", a is b)
print("a == b:", a == b)
print("a == c:", a == c)
distintos = {a, c}
distintos.add(b)
print("Distintos:", len(distintos))
print("Texto:", a)
print("Creados:", Dinero.total_creados())
