class Tarea:
    def __init__(self, titulo: str) -> None:
        self.titulo = titulo
        self.hecha = False

    def completar(self) -> None:
        self.hecha = True

    def describir(self) -> str:
        return ("[x] " if self.hecha else "[ ] ") + self.titulo


class ListaDeTareas:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.tareas: list[Tarea] = []

    def anadir(self, titulo: str) -> Tarea:
        tarea = Tarea(titulo)
        self.tareas.append(tarea)
        return tarea

    def pendientes(self) -> int:
        return sum(1 for t in self.tareas if not t.hecha)

    def mostrar(self) -> None:
        print(f"{self.nombre} ({self.pendientes()} pendientes)")
        for t in self.tareas:
            print("  " + t.describir())


casa = ListaDeTareas("Casa")
compra = casa.anadir("Hacer la compra")
casa.anadir("Regar las plantas")
casa.anadir("Pagar la luz")

compra.completar()
casa.mostrar()
