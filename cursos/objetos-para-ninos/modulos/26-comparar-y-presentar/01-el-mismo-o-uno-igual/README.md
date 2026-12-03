# ¿El mismo o uno igual?

## Lo que vas a aprender

- **2.6.1** Distinguir «el mismo objeto» de «un objeto igual» (`record`, `@dataclass`).

## Dos cromos iguales

Lía y Teo tienen cada uno un cromo del Triceratops, número 7. ¿Son **el mismo** cromo? No: son dos cromos, uno en cada álbum. ¿Son **iguales**? Sí: tienen el mismo dinosaurio y el mismo número.

Son dos preguntas distintas:

| Pregunta | Qué compara | Java | Python |
|---|---|---|---|
| ¿Es **el mismo** objeto? | La identidad 🧸 | `==` | `is` |
| ¿Es **igual**? | Lo que saben 🎒 | `equals(...)` | `==` |

¡Cuidado con `==`! En Java pregunta «¿el mismo?», y en Python, «¿igual?».

## Con un molde normal, «igual» es «el mismo»

Si escribes un molde normal, ni Java ni Python saben qué significa que dos cromos sean iguales. Por eso, si no les dices nada, preguntan si son el mismo:

```java pestaña
class Cromo {
    String dinosaurio;
    int numero;

    Cromo(String dinosaurio, int numero) {
        this.dinosaurio = dinosaurio;
        this.numero = numero;
    }
}

void main() {
    var deLia = new Cromo("Triceratops", 7);
    var deTeo = new Cromo("Triceratops", 7);
    IO.println(deLia.equals(deTeo));
}
```

```python pestaña
class Cromo:
    def __init__(self, dinosaurio: str, numero: int) -> None:
        self.dinosaurio = dinosaurio
        self.numero = numero


de_lia = Cromo("Triceratops", 7)
de_teo = Cromo("Triceratops", 7)
print(de_lia == de_teo)
```

Salida:

```java pestaña
false
```

```python pestaña
False
```

Dice que no son iguales, aunque tengan lo mismo. No es lo que queremos.

## Moldes de datos: `record` y `@dataclass`

Algunos objetos son sobre todo **datos**, como un cromo. Para ellos, los dos lenguajes tienen un molde especial que ya sabe comparar por lo que guarda:

- **Java:** `record`. Se escribe en una línea con los datos entre paréntesis.
- **Python:** `@dataclass` encima de la clase, y los datos como atributos con su tipo. Se trae de `dataclasses` con un `import`.

```java pestaña
record Cromo(String dinosaurio, int numero) {
}

void main() {
    var deLia = new Cromo("Triceratops", 7);
    var deTeo = new Cromo("Triceratops", 7);
    IO.println(deLia == deTeo);
    IO.println(deLia.equals(deTeo));
}
```

```python pestaña
from dataclasses import dataclass


@dataclass
class Cromo:
    dinosaurio: str
    numero: int


de_lia = Cromo("Triceratops", 7)
de_teo = Cromo("Triceratops", 7)
print(de_lia is de_teo)
print(de_lia == de_teo)
```

Salida:

```java pestaña
false
true
```

```python pestaña
False
True
```

Ahora sí: **no son el mismo** cromo (primera línea), pero **son iguales** (segunda línea).

`record` y `@dataclass` hacen además el constructor por ti: no hace falta escribir `this.dinosaurio = dinosaurio`.

## ¿Cuándo usarlos?

- **Para datos que se comparan por lo que guardan:** un cromo, un punto en el mapa (x, y), un color. Usa `record` o `@dataclass`.
- **Para cosas con su propia vida:** una mascota que come y juega, un robot que se mueve. Aunque dos se llamen igual, son dos mascotas distintas. Usa un molde normal.

## Para recordar

- «El mismo» compara la identidad; «igual» compara lo que saben.
- Java: `==` es «el mismo» y `equals` es «igual». Python: `is` es «el mismo» y `==` es «igual».
- En un molde normal, si no dices nada, «igual» significa «el mismo».
- `record` (Java) y `@dataclass` (Python) comparan por los datos y crean el constructor solos.

## Para saber más

- dev.java, [Using Records to Model Immutable Data](https://dev.java/learn/language/oop/records/) (en inglés).
- Documentación de Python, [dataclasses](https://docs.python.org/3/library/dataclasses.html) (en inglés).
