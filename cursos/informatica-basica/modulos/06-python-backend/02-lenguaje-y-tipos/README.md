# Lenguaje y tipos

## Objetivos de aprendizaje

- **2.1** Escribir genéricos y alias de tipo con la sintaxis de Python 3.12 en adelante.
- **2.2** Modelar datos con dataclasses inmutables y `match`.
- **2.3** Usar las novedades de Python 3.14 y 3.15 que importan en un servicio.

## Genéricos y alias

Desde el PEP 695 (Python 3.12), los genéricos se declaran entre corchetes, sin `TypeVar`:

```python
type Id = int

class Repositorio[T]:
    def __init__(self) -> None:
        self.datos: dict[Id, T] = {}

    def guardar(self, id: Id, x: T) -> None:
        self.datos[id] = x

    def buscar(self, id: Id) -> T | None:
        return self.datos.get(id)
```

`T | None` indica que puede no haber resultado, y mypy obliga a tratar ese caso antes de usar el valor.

## Dataclasses y match

```python
@dataclass(frozen=True)
class Importe:
    centimos: int
    moneda: str = "EUR"

def describir(x: object) -> str:
    match x:
        case Importe(centimos=c) if c > 100_000:
            return "importe alto"
        case Importe(centimos=c, moneda=m):
            return f"{c / 100:.2f} {m}"
        case {"tipo": "bizum", "telefono": tel}:
            return f"Bizum a {tel}"
        case _:
            return "desconocido"
```

Salida:

```text
19.99 EUR | importe alto | Bizum a 600123123 | desconocido
```

- `@dataclass(frozen=True)` genera constructor, `__eq__` y `__repr__`, e impide modificar los campos: es el equivalente de un record de Java.
- `match` (PEP 634, Python 3.10) compara la **forma** de los datos: clases con sus atributos, diccionarios con sus claves, con guardas `if`. Los casos se prueban en orden, y `case _` recoge el resto.

## Novedades de 3.14 y 3.15

| Versión | Novedad | Para qué |
|---|---|---|
| 3.14 | Evaluación diferida de anotaciones (PEP 649) | Las anotaciones se evalúan solo cuando se piden; las referencias a clases definidas más abajo funcionan sin comillas |
| 3.14 | Plantillas `t"…"` (PEP 750) | Como una f-string, pero devuelve un objeto `Template` con las partes separadas, para escapar valores de forma segura (SQL, HTML) |
| 3.15 | `lazy import` (PEP 810) | El módulo no se carga hasta que se usa: arranques más rápidos |
| 3.15 | `frozendict` (PEP 814) | Diccionario inmutable incorporado |

Probado con Python 3.15.2:

```python
lazy import json
print("json" in sys.modules)   # False
json.dumps({})
print("json" in sys.modules)   # True

config = frozendict(moneda="EUR", iva=21)
config["iva"] = 10             # TypeError: 'frozendict' object does not support item assignment

nombre = "Ana"
plantilla = t"Hola, {nombre}"  # Template; strings ('Hola, ', ''), valores ['Ana']
```

mypy también detecta la asignación al `frozendict` sin ejecutar el código.

## Puntos clave

- `class Repositorio[T]` y `type Id = int` sustituyen a `TypeVar` y a los alias antiguos.
- `T | None` obliga a tratar la ausencia de valor.
- `@dataclass(frozen=True)` crea objetos valor inmutables.
- `match` descompone datos por su forma, con guardas y en orden.
- Python 3.14 trae anotaciones diferidas y plantillas `t"…"`; 3.15, `lazy import` y `frozendict`.

## Referencias

- PEP 695, [Type Parameter Syntax](https://peps.python.org/pep-0695/).
- PEP 636, [Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/).
- Python, [What's new in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html) y [What's new in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html).
- PEP 750, [Template Strings](https://peps.python.org/pep-0750/); PEP 810, [Explicit lazy imports](https://peps.python.org/pep-0810/); PEP 814, [frozendict](https://peps.python.org/pep-0814/).
