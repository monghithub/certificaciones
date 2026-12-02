# Práctica: diamantes, defaults y mixins

## Objetivos de aprendizaje

- **4.3.1** Ver el MRO y `super()` cooperativo en un diamante.
- **4.3.2** Resolver un conflicto entre métodos `default`.
- **4.3.3** Añadir comportamiento con un mixin.

## Qué vas a hacer

En Java, un `Informe` que implementa dos interfaces con el mismo `default` y resuelve el conflicto. En Python, un diamante con `super()` cooperativo y un `ReprMixin`.

Las dos versiones no hacen exactamente lo mismo: cada una muestra el mecanismo propio de su lenguaje, que es el objetivo de la práctica.

## El código

[//]: # (practica:43-reutilizacion)

```java pestaña
import java.util.ArrayList;
import java.util.List;

// Métodos default: una interfaz puede traer comportamiento
interface Registrable {
    default String etiqueta() {
        return "registrable";
    }

    default List<String> registro() {
        return List.of("registrado como " + etiqueta());
    }
}

interface Exportable {
    default String etiqueta() {
        return "exportable";
    }
}

// Dos interfaces con el mismo método default: la clase está obligada a resolver el conflicto
class Informe implements Registrable, Exportable {
    @Override
    public String etiqueta() {
        return Registrable.super.etiqueta() + "+" + Exportable.super.etiqueta();
    }
}

// Java no tiene herencia múltiple de clases: se combinan interfaces y composición
class Pila implements Registrable {
    private final List<Integer> elementos = new ArrayList<>();

    void apilar(int x) {
        elementos.add(x);
    }

    @Override
    public String etiqueta() {
        return "pila de " + elementos.size();
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Informe().etiqueta());
        System.out.println(new Informe().registro());
        Pila p = new Pila();
        p.apilar(1);
        p.apilar(2);
        System.out.println(p.registro());
    }
}
```

```python pestaña
# Herencia múltiple en diamante: Base <- Registrable, Exportable <- Informe
class Base:
    def etiqueta(self) -> list[str]:
        return ["base"]


class Registrable(Base):
    def etiqueta(self) -> list[str]:
        return ["registrable"] + super().etiqueta()  # super() sigue el MRO, no la superclase directa


class Exportable(Base):
    def etiqueta(self) -> list[str]:
        return ["exportable"] + super().etiqueta()


class Informe(Registrable, Exportable):
    pass


print([c.__name__ for c in Informe.__mro__])
print(Informe().etiqueta())  # cada clase una sola vez, en el orden del MRO


# Mixin: una clase pequeña que añade comportamiento y no se usa sola
class ReprMixin:
    def __repr__(self) -> str:
        campos = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({campos})"


class Pila(ReprMixin):
    def __init__(self) -> None:
        self.elementos: list[int] = []

    def apilar(self, x: int) -> None:
        self.elementos.append(x)


p = Pila()
p.apilar(1)
p.apilar(2)
print(p)
```

Salida:

```java pestaña
registrable+exportable
[registrado como registrable+exportable]
[registrado como pila de 2]
```

```python pestaña
['Informe', 'Registrable', 'Exportable', 'Base', 'object']
['registrable', 'exportable', 'base']
Pila(elementos=[1, 2])
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **`registro()` usa la `etiqueta()` resuelta:** el `default` de `Registrable` llama a `etiqueta()`, que en `Informe` es la combinada.
2. **Cada clase del diamante aparece una vez** en `['registrable', 'exportable', 'base']`.
3. **`ReprMixin` funciona con cualquier clase:** recorre sus atributos con `vars(self)`.

## Ejercicios

1. En Java, quita el `etiqueta()` de `Informe` y lee el error del compilador.
2. En Python, cambia el orden a `class Informe(Exportable, Registrable)`. ¿Cómo cambian el MRO y la salida?
3. Escribe un `ComparableMixin` que, a partir de `__lt__`, añada `__le__`, `__gt__` y `__ge__`. Compáralo con `functools.total_ordering`.

### Preguntas de reflexión

- **¿Qué pasaría si `Registrable` llamara a `Base.etiqueta(self)` en lugar de `super()`?** Se saltaría `Exportable` y `Base` se ejecutaría por el camino directo: la cooperación se rompe.
- **¿Por qué los mixins no deberían tener `__init__` con parámetros propios?** Porque, en el MRO, varias clases se encadenan en `__init__` y los parámetros tendrían que coordinarse.
