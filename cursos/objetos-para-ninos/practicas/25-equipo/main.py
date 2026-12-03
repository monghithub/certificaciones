class Bateria:
    def __init__(self) -> None:
        self.carga = 100


class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.bateria = Bateria()   # está hecho de: el robot crea su batería


class Entrenadora:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


class Equipo:
    def __init__(self, nombre: str, entrenadora: Entrenadora) -> None:
        self.nombre = nombre
        self.entrenadora = entrenadora       # conoce a
        self.robots: list[Robot] = []        # tiene

    def fichar(self, robot: Robot) -> None:
        self.robots.append(robot)

    def despedir(self, robot: Robot) -> None:
        self.robots.remove(robot)

    def presentar(self) -> None:
        print(f"Equipo {self.nombre}, entrena {self.entrenadora.nombre}")
        for robot in self.robots:
            print(f"  {robot.nombre} (batería {robot.bateria.carga})")


ana = Entrenadora("Ana")
rayos = Equipo("Rayos", ana)
bip = Robot("Bip")
bop = Robot("Bop")

rayos.fichar(bip)
rayos.fichar(bop)
rayos.presentar()

rayos.despedir(bop)
rayos.presentar()
print(f"{bop.nombre} sigue existiendo fuera del equipo")
