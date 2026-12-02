# Mixins

## Objetivos de aprendizaje

- **4.3.3** Diseñar *mixins*.

## Comportamiento para mezclar

Un ***mixin*** es una clase pequeña que **aporta un comportamiento** a otras por herencia múltiple y **no se usa sola**. No expresa «es un», sino «además sabe…».

```python
class ReprMixin:
    def __repr__(self) -> str:
        campos = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({campos})"


class Pila(ReprMixin):
    def __init__(self) -> None:
        self.elementos: list[int] = []

# repr(pila) → Pila(elementos=[1, 2])
```

La biblioteca estándar de Python usa la idea: `socketserver.ThreadingMixIn` añade hilos a un servidor, y las clases de `collections.abc` aportan métodos derivados (si defines `__getitem__` y `__len__` en una `Sequence`, recibes `__contains__`, `__iter__`, `index`…).

## Reglas para un buen mixin

| Regla | Por qué |
|---|---|
| **Sin estado propio**, o muy poco | Evita conflictos de atributos y de `__init__` con otras clases |
| **Pequeño y con un propósito** | Se combina sin sorpresas |
| **Nombre terminado en `Mixin`** | Deja claro que no se instancia solo |
| **Cooperativo:** si sobrescribe un método, llama a `super()` | Respeta el MRO y a las demás clases |
| **Se pone a la izquierda** de la clase base principal | `class Pila(ReprMixin, Base)`: su método se busca antes |

## En Java

Java no tiene herencia múltiple de clases, pero los métodos `default` permiten algo parecido: una interfaz con métodos `default` construidos sobre uno abstracto es un *mixin* sin estado. `Comparable` con métodos de utilidad, o el `Registrable` de la práctica, siguen esa idea.

## Mixin o composición

Si el comportamiento necesita **estado propio** o es grande, la composición es más clara: un objeto colaborador al que se delega. Los *mixins* brillan para comportamientos **pequeños, sin estado y transversales** (representación, comparación, serialización sencilla).

## Puntos clave

- Un mixin aporta un comportamiento pequeño por herencia múltiple y no se usa solo.
- Debe tener poco o ningún estado, un único propósito, ser cooperativo con `super()` y nombrarse con `Mixin`.
- Se coloca antes que la clase base principal en la lista de herencia.
- En Java, una interfaz con métodos `default` hace un papel parecido, sin estado.
- Si hace falta estado o mucho comportamiento, compón.

## Referencias

- Documentación de Python, [Multiple Inheritance](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance), [`collections.abc`](https://docs.python.org/3/library/collections.abc.html) y [`socketserver`](https://docs.python.org/3/library/socketserver.html).
- Oracle, [Default Methods](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html).
