class Cuenta:
    def __init__(self, titular: str, saldo_inicial: int = 0) -> None:
        self.titular = titular
        self.saldo = saldo_inicial  # en céntimos, para no arrastrar errores de redondeo

    def ingresar(self, cantidad: int) -> None:
        self.saldo += cantidad

    def retirar(self, cantidad: int) -> bool:
        if cantidad > self.saldo:
            return False
        self.saldo -= cantidad
        return True

    def describir(self) -> str:
        return f"{self.titular} tiene {self.saldo} céntimos"


ana = Cuenta("Ana", 5000)
luis = Cuenta("Luis")

ana.ingresar(1500)
print("¿Retira 10000?", "sí" if ana.retirar(10000) else "no")
print(ana.describir())
print(luis.describir())

otra_variable = ana  # copia la referencia, no la cuenta
otra_variable.ingresar(500)
print(ana.describir())
print("¿Mismo objeto?", "sí" if otra_variable is ana else "no")

sin_cuenta = None
try:
    sin_cuenta.ingresar(100)
except AttributeError:
    print("Error: no hay ninguna cuenta a la que enviar el mensaje")
