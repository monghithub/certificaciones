import gc
import weakref

gc.disable()  # para que el ejemplo sea determinista: solo recogemos ciclos cuando lo pedimos


class Conexion:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        print("abierta", nombre)
        # Limpieza de respaldo: se ejecuta al liberarse el objeto, o antes si se llama a close()
        self._finalizador = weakref.finalize(self, print, "liberada", nombre)

    def close(self) -> None:
        self._finalizador()  # ejecuta la acción una sola vez

    def __enter__(self) -> "Conexion":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


with Conexion("bd-1"):
    print("usando bd-1")

c2 = Conexion("bd-2")
del c2  # CPython cuenta referencias: al llegar a cero, se libera al momento
print("tras del c2")


class Nodo:
    def __init__(self, nombre: str) -> None:
        self.otro: "Nodo | None" = None
        weakref.finalize(self, print, "liberado nodo", nombre)


a, b = Nodo("a"), Nodo("b")
a.otro, b.otro = b, a  # ciclo: el contador de referencias nunca llega a cero
del a, b
print("tras del a, b (el ciclo sigue en memoria)")
gc.collect()  # el recolector de ciclos sí los libera
print("tras gc.collect()")
