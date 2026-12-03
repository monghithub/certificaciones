class Estrella:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.recogida = False


class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.x = 0
        self.y = 0
        self.estrellas = 0

    def mover(self, direccion: str) -> None:
        if direccion == "derecha":
            self.x = self.x + 1
        elif direccion == "arriba":
            self.y = self.y + 1

    def recoger(self, estrella: Estrella) -> None:
        if estrella.x == self.x and estrella.y == self.y and not estrella.recogida:
            estrella.recogida = True
            self.estrellas = self.estrellas + 1
            print(f"{self.nombre} recoge una estrella. Lleva {self.estrellas}")
        else:
            print(f"{self.nombre} no ve ninguna estrella aquí")

    def donde(self) -> str:
        return f"{self.nombre} está en ({self.x}, {self.y})"


bip = Robot("Bip")
estrella = Estrella(2, 1)

bip.mover("derecha")
bip.recoger(estrella)
bip.mover("derecha")
bip.mover("arriba")
print(bip.donde())
bip.recoger(estrella)
bip.recoger(estrella)
