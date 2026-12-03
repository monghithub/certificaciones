# Java y Python, uno al lado del otro

## Lo que vas a aprender

- **1.4.2** Leer el mismo programa en Java y en Python.

## Dos idiomas, las mismas ideas

Java y Python son como dos idiomas: dicen lo mismo con palabras distintas. Las ideas que has aprendido (moldes, objetos, atributos, métodos y constructor) existen en los dos.

Este es el molde `Estrella` del robot en los dos lenguajes:

```java pestaña
class Estrella {
    int x;
    int y;
    boolean recogida = false;

    Estrella(int x, int y) {
        this.x = x;
        this.y = y;
    }

    String describir() {
        return "Estrella en (" + x + ", " + y + ")";
    }
}

void main() {
    var estrella = new Estrella(2, 1);
    IO.println(estrella.describir());
}
```

```python pestaña
class Estrella:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.recogida = False

    def describir(self) -> str:
        return f"Estrella en ({self.x}, {self.y})"


estrella = Estrella(2, 1)
print(estrella.describir())
```

```text
Estrella en (2, 1)
```

## El diccionario Java ↔ Python

| Qué quieres hacer | Java | Python |
|---|---|---|
| Crear un molde | `class Estrella { … }` | `class Estrella:` y sangría |
| Decir qué sabe | `int x;` dentro del molde | `self.x = x` en el constructor |
| Constructor | `Estrella(int x, int y) { … }` | `def __init__(self, x, y):` |
| «Yo mismo» | `this` (casi nunca hace falta) | `self` (siempre) |
| Un método | `String describir() { … }` | `def describir(self) -> str:` |
| Fabricar un objeto | `new Estrella(2, 1)` | `Estrella(2, 1)` |
| Verdadero / falso | `true` / `false` | `True` / `False` |
| Etiqueta vacía | `null` | `None` |
| «y» / «no» | `&&` / `!` | `and` / `not` |
| Mostrar | `IO.println(…)` | `print(…)` |
| Comentario | `// …` | `# …` |

## Las tres diferencias que más se notan

1. **Llaves o sangría.** Java agrupa las órdenes con `{ }` y acaba cada una en `;`. Python agrupa con la sangría y no usa `;`.
2. **Los tipos.** Java exige decir el tipo de cada atributo y de cada parámetro (`int x`). En Python son pistas opcionales (`x: int`).
3. **Dónde se declaran los atributos.** En Java se escriben arriba, en el molde. En Python nacen dentro de `__init__`, con `self.`.

## Nombres con varias palabras

Cada lenguaje junta las palabras a su manera:

- **Java:** la segunda palabra empieza con mayúscula: `ponerBola`, `comoEstas`. Se llama *camelCase*, porque las mayúsculas parecen las jorobas de un camello.
- **Python:** las palabras van en minúscula, unidas con guion bajo: `poner_bola`, `como_estas`. Se llama *snake_case*, «estilo serpiente».

Los moldes empiezan con mayúscula en los dos: `Estrella`, `Robot`.

## Para recordar

- Java y Python expresan las mismas ideas con palabras distintas.
- Java usa llaves, `;` y tipos obligatorios; Python, sangría y tipos opcionales.
- En Java los atributos se escriben en el molde; en Python, en `__init__` con `self.`.
- Java escribe `ponerBola`; Python, `poner_bola`. Los moldes empiezan con mayúscula.

## Para saber más

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/) (en inglés).
- PEP 8, [Naming Conventions](https://peps.python.org/pep-0008/#naming-conventions) (en inglés).
