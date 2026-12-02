class SaldoInsuficienteError(Exception):
    """Excepción propia del dominio."""

    def __init__(self, falta: int) -> None:
        super().__init__(f"faltan {falta} céntimos")
        self.falta = falta


class Cuenta:
    def __init__(self, saldo: int) -> None:
        self._saldo = saldo

    def retirar(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError(f"cantidad no válida: {cantidad}")  # error de programación
        if cantidad > self._saldo:
            raise SaldoInsuficienteError(cantidad - self._saldo)
        self._saldo -= cantidad


class Registro:
    """Recurso que hay que cerrar siempre, haya error o no (gestor de contexto)."""

    def __enter__(self) -> "Registro":
        print("registro abierto")
        return self

    def anotar(self, texto: str) -> None:
        print("  " + texto)

    def __exit__(self, tipo, valor, traza) -> None:
        print("registro cerrado")  # devuelve None: la excepción sigue su camino


cuenta = Cuenta(1000)
try:
    with Registro() as registro:
        cuenta.retirar(400)
        registro.anotar("retirados 400")
        cuenta.retirar(900)
        registro.anotar("retirados 900")  # no llega a ejecutarse
except SaldoInsuficienteError as e:
    print("Operación rechazada:", e)
try:
    cuenta.retirar(-5)
except (ValueError, SaldoInsuficienteError) as e:
    print("Error:", e)
