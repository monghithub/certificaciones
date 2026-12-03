class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 5

    def comer(self):
        self.hambre = self.hambre - 3
        if self.hambre < 0:
            self.hambre = 0

    def jugar(self):
        self.hambre = self.hambre + 2

    def como_estas(self):
        if self.hambre > 4:
            return f"{self.nombre} tiene mucha hambre (hambre {self.hambre})"
        return f"{self.nombre} está feliz (hambre {self.hambre})"


luna = Mascota("Luna")
coco = Mascota("Coco")

print(luna.como_estas())
luna.comer()
print(luna.como_estas())
print(coco.como_estas())

luna.jugar()
luna.jugar()
print(luna.como_estas())
