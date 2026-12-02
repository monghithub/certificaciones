# Herencia: la agenda ES un dict y quiere guardar los nombres en minúsculas
class AgendaHeredada(dict):
    def __setitem__(self, nombre: str, telefono: str) -> None:
        super().__setitem__(nombre.lower(), telefono)


# Composición: la agenda TIENE un diccionario y decide qué ofrece
class Agenda:
    def __init__(self) -> None:
        self._telefonos: dict[str, str] = {}

    def guardar(self, nombre: str, telefono: str) -> None:
        self._telefonos[nombre.lower()] = telefono

    def guardar_todos(self, otros: dict[str, str]) -> None:
        for nombre, telefono in otros.items():
            self.guardar(nombre, telefono)  # reutiliza la regla

    def buscar(self, nombre: str) -> str | None:
        return self._telefonos.get(nombre.lower())

    def ordenada(self) -> dict[str, str]:
        return dict(sorted(self._telefonos.items()))


heredada = AgendaHeredada()
heredada["Ana"] = "600111222"
heredada.update({"LUIS": "600333444"})  # update no pasa por __setitem__
print("Heredada:", dict(sorted(heredada.items())))

agenda = Agenda()
agenda.guardar("Ana", "600111222")
agenda.guardar_todos({"LUIS": "600333444"})
print("Compuesta:", agenda.ordenada())
print("Buscar Luis:", agenda.buscar("Luis"))
