# record y dataclass

## Objetivos de aprendizaje

- **3.3.1** Crear objetos inmutables con `record` y `dataclass(frozen=True)`.

## Por qué inmutables

Un objeto **inmutable** no cambia después de construirlo. Para «cambiarlo» se crea otro. Ventajas:

- **Se puede compartir sin miedo:** nadie lo altera a tus espaldas.
- **Basta validar una vez**, en el constructor.
- **Igualdad y hash estables:** sirve como clave de un mapa o elemento de un conjunto.
- **Seguro entre hilos**, porque no hay escrituras que coordinar.

## Java: `record`

Desde Java 16, un `record` declara sus componentes y el compilador genera constructor, accesores (`centimos()`, no `getCentimos()`), `equals`, `hashCode` y `toString`. Sus campos son `private final` y la clase es `final`.

```java pestaña
record Dinero(int centimos, String moneda) {
    Dinero {                                   // constructor compacto: valida
        if (centimos < 0) {
            throw new IllegalArgumentException("céntimos negativos");
        }
    }

    Dinero sumar(Dinero otro) {                // devuelve otro objeto
        return new Dinero(centimos + otro.centimos, moneda);
    }
}
// toString(): Dinero[centimos=500, moneda=EUR]
```

```python pestaña
from dataclasses import dataclass

@dataclass(frozen=True)
class Dinero:
    centimos: int
    moneda: str

    def __post_init__(self) -> None:          # valida tras el __init__ generado
        if self.centimos < 0:
            raise ValueError("céntimos negativos")

    def sumar(self, otro: "Dinero") -> "Dinero":   # devuelve otro objeto
        return Dinero(self.centimos + otro.centimos, self.moneda)
# repr: Dinero(centimos=500, moneda='EUR')
```

## Python: `dataclass(frozen=True)`

`@dataclass` genera `__init__`, `__repr__` y `__eq__` a partir de los atributos anotados. Con `frozen=True`, además:

- asignar un atributo lanza `FrozenInstanceError` (subclase de `AttributeError`);
- genera `__hash__` coherente con `__eq__`.

Sin `frozen=True`, una `dataclass` es mutable y **no tiene hash** (`__hash__ = None`), como cualquier clase que define `__eq__`.

| | `record` (Java) | `dataclass(frozen=True)` (Python) |
|---|---|---|
| Genera | Constructor, accesores, `equals`, `hashCode`, `toString` | `__init__`, `__repr__`, `__eq__`, `__hash__` |
| Validar | Constructor compacto | `__post_init__` |
| Herencia | No hereda de otra clase (hereda de `java.lang.Record`); puede implementar interfaces | Puede heredar de otra dataclass |
| ¿Impide cambiar el estado? | Sí: no hay forma de reasignar los campos | Sí, al asignar; se puede forzar con `object.__setattr__` |

## Inmutable no es «profundamente inmutable»

Las dos construcciones son **superficiales**: si un componente es una lista mutable, la lista se puede cambiar por dentro. Lo resuelve la copia defensiva, que es la lección siguiente.

## Puntos clave

- Un objeto inmutable no cambia tras construirse; para cambiar, se crea otro.
- Se comparte sin riesgo, se valida una vez y su igualdad y hash son estables.
- `record` (Java 16+) genera constructor, accesores, `equals`, `hashCode` y `toString`; valida en el constructor compacto.
- `dataclass(frozen=True)` genera `__init__`, `__repr__`, `__eq__` y `__hash__`, e impide asignar; valida en `__post_init__`.
- La inmutabilidad de los dos es superficial: los componentes mutables siguen siendo mutables.

## Referencias

- dev.java, [Using Record to Model Immutable Data](https://dev.java/learn/language/oop/records/).
- OpenJDK, [JEP 395: Records](https://openjdk.org/jeps/395).
- Documentación de Python, [`dataclasses`](https://docs.python.org/3/library/dataclasses.html).
