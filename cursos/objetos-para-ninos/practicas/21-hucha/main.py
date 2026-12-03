class Hucha:
    def __init__(self, duena: str) -> None:
        self._duena = duena
        self._monedas = 0

    def meter(self, cantidad: int) -> None:
        if cantidad > 0:
            self._monedas = self._monedas + cantidad
        else:
            print("¡Ups! Solo se pueden meter monedas de verdad")

    def sacar(self, cantidad: int) -> None:
        if cantidad <= self._monedas:
            self._monedas = self._monedas - cantidad
        else:
            print(f"¡Ups! {self._duena} solo tiene {self._monedas} monedas")

    @property
    def monedas(self) -> int:
        return self._monedas


hucha = Hucha("Lía")
hucha.meter(5)
hucha.meter(-3)
hucha.sacar(10)
hucha.sacar(2)
print(f"Monedas: {hucha.monedas}")
