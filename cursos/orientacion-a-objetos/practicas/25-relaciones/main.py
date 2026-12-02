class Cliente:  # asociación: el pedido conoce al cliente, pero el cliente vive por su cuenta
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


class Linea:  # composición: una línea solo existe dentro de su pedido
    def __init__(self, articulo: str, unidades: int, precio: int) -> None:
        self._articulo = articulo
        self._unidades = unidades
        self._precio = precio

    def importe(self) -> int:
        return self._unidades * self._precio

    def describir(self) -> str:
        return f"{self._unidades} x {self._articulo} = {self.importe()}"


class Pedido:
    def __init__(self, cliente: Cliente) -> None:
        self._cliente = cliente          # asociación
        self._lineas: list[Linea] = []   # composición

    def anadir(self, articulo: str, unidades: int, precio: int) -> None:
        self._lineas.append(Linea(articulo, unidades, precio))  # el pedido crea sus líneas

    def total(self) -> int:
        return sum(l.importe() for l in self._lineas)

    def mostrar(self) -> None:
        print(f"Pedido de {self._cliente.nombre}")
        for l in self._lineas:
            print("  " + l.describir())
        print(f"  Total: {self.total()}")


class Equipo:  # agregación: agrupa personas que existen sin el equipo
    def __init__(self) -> None:
        self._miembros: list[str] = []

    def incorporar(self, persona: str) -> None:
        self._miembros.append(persona)

    def miembros(self) -> list[str]:
        return list(self._miembros)


ana = Cliente("Ana")
p1 = Pedido(ana)
p1.anadir("Taza", 2, 450)
p1.anadir("Tetera", 1, 2000)
p1.mostrar()
p2 = Pedido(ana)  # el mismo cliente en otro pedido
p2.anadir("Té", 3, 300)
p2.mostrar()

soporte = Equipo()
soporte.incorporar("Luis")
soporte.incorporar("Marta")
print("Soporte:", ", ".join(soporte.miembros()))
