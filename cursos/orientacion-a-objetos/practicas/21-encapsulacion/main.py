class Producto:
    def __init__(self, nombre: str, precio: int, stock: int) -> None:
        if precio < 0 or stock < 0:
            raise ValueError("precio y stock no pueden ser negativos")
        self._nombre = nombre
        self._precio = precio  # en céntimos; invariante: nunca negativo
        self._stock = stock    # invariante: nunca negativo

    @property
    def precio(self) -> int:
        return self._precio

    @precio.setter
    def precio(self, precio: int) -> None:
        if precio < 0:
            raise ValueError(f"precio negativo: {precio}")
        self._precio = precio

    # Sin setter para el stock: solo cambia vendiendo o reponiendo
    def vender(self, unidades: int) -> bool:
        if unidades <= 0 or unidades > self._stock:
            return False
        self._stock -= unidades
        return True

    def reponer(self, unidades: int) -> None:
        if unidades <= 0:
            raise ValueError(f"unidades no válidas: {unidades}")
        self._stock += unidades

    def describir(self) -> str:
        return f"{self._nombre}: {self._precio} céntimos, {self._stock} en stock"


taza = Producto("Taza", 450, 10)
print("¿Vende 3?", "sí" if taza.vender(3) else "no")
print("¿Vende 20?", "sí" if taza.vender(20) else "no")
taza.precio = 500  # parece una asignación, pero ejecuta el setter
print(taza.describir())
try:
    taza.precio = -1
except ValueError as e:
    print("Rechazado:", e)
print(taza.describir())
