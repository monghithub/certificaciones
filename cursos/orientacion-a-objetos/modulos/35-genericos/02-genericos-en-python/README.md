# Genéricos en Python

## Objetivos de aprendizaje

- **3.5.2** Definir genéricos en Python con parámetros de tipo.

## Para el verificador de tipos

En Python una lista ya acepta cualquier cosa. Los genéricos sirven para que un **verificador de tipos** (`mypy`, `pyright`) sepa qué contiene cada colección y avise de los errores antes de ejecutar. Desde Python 3.12 hay una sintaxis propia (PEP 695):

```python
class Pila[T]:                                 # T: parámetro de tipo
    def __init__(self) -> None:
        self._elementos: list[T] = []

    def apilar(self, elemento: T) -> None:
        self._elementos.append(elemento)

    def desapilar(self) -> T:
        if not self._elementos:
            raise IndexError("pila vacía")
        return self._elementos.pop()


def primero[T](valores: list[T]) -> T:         # función genérica
    return valores[0]


pila: Pila[str] = Pila()
pila.apilar("a")
```

Antes de 3.12 se escribía con `TypeVar` y `Generic`, forma que verás en código existente:

```python
from typing import Generic, TypeVar

T = TypeVar("T")

class Pila(Generic[T]):
    ...
```

## Al ejecutar no se comprueba nada

El intérprete **no** comprueba los parámetros de tipo: `pila.apilar(42)` en una `Pila[str]` funciona. Lo detecta el verificador. Con el código de la práctica, `mypy` 2.4 informa:

```text
error: Argument 1 to "apilar" of "Pila" has incompatible type "int"; expected "str"  [arg-type]
```

## Más posibilidades

| Necesidad | Sintaxis (Python 3.12+) |
|---|---|
| Límite superior | `def mayor[T: Comparable](valores: list[T]) -> T` |
| Tipos permitidos concretos | `def doble[T: (int, str)](x: T) -> T` |
| Valor por defecto del parámetro (3.13+, PEP 696) | `class Caja[T = int]: ...` |
| Alias de tipo genérico | `type Par[T] = tuple[T, T]` |

## Puntos clave

- En Python, los genéricos son para los verificadores de tipos, no para el intérprete.
- Python 3.12 introdujo `class Pila[T]:` y `def primero[T](...)` (PEP 695); antes se usaban `TypeVar` y `Generic`.
- El intérprete no impide apilar un `int` en una `Pila[str]`; `mypy` sí lo detecta.
- Se pueden poner límites (`[T: Comparable]`), tipos permitidos (`[T: (int, str)]`) y valores por defecto (3.13+).

## Referencias

- Documentación de Python, [`typing`: Generics](https://docs.python.org/3/library/typing.html#generics).
- PEP 695, [Type Parameter Syntax](https://peps.python.org/pep-0695/) y PEP 696, [Type Defaults for Type Parameters](https://peps.python.org/pep-0696/).
