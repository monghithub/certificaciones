# Mismo nombre, otros ingredientes

## Lo que vas a aprender

- **2.3.2** Reconocer métodos con el mismo nombre y distintos ingredientes (sobrecarga en Java).

## Dos recetas con el mismo nombre

Un robot puede saludar de dos formas: «¡Hola!» a secas, o «¡Hola, Lía!» si sabe tu nombre. En Java puedes escribir **dos métodos con el mismo nombre** si reciben ingredientes distintos. Los programadores lo llaman *sobrecarga*.

```java pestaña
class Robot {
    String saludar() {
        return "¡Hola!";
    }

    String saludar(String nombre) {
        return "¡Hola, " + nombre + "!";
    }
}

void main() {
    var bip = new Robot();
    IO.println(bip.saludar());
    IO.println(bip.saludar("Lía"));
}
```

```python pestaña
class Robot:
    def saludar(self, nombre: str = "") -> str:
        if nombre == "":
            return "¡Hola!"
        return f"¡Hola, {nombre}!"


bip = Robot()
print(bip.saludar())
print(bip.saludar("Lía"))
```

```text
¡Hola!
¡Hola, Lía!
```

Java mira los ingredientes que le das y elige el método que encaja: sin nada, el primero; con un texto, el segundo.

## Python lo hace de otra forma

Python **no tiene sobrecarga**: si escribes dos métodos con el mismo nombre, el segundo borra al primero. En su lugar, un ingrediente puede tener un **valor por defecto**: `nombre: str = ""` significa «si no me das nombre, uso un texto vacío». Así, un solo método sirve para las dos formas.

## No confundas sobrecarga y sobrescritura

Las dos palabras se parecen, pero son cosas distintas:

| | Sobrecarga | Sobrescritura |
|---|---|---|
| Qué es | Mismo nombre, **distintos ingredientes** | Mismo nombre y mismos ingredientes, **en la hija** |
| Dónde | En el mismo molde | En una clase hija |
| Ejemplo | `saludar()` y `saludar(nombre)` | `hablar()` del perro sustituye al del animal |
| En Python | No existe; se usan valores por defecto | Sí existe |

Truco para recordarlo: so**bre**carga = **más** recetas en el mismo molde; sobres**cri**tura = la hija **escribe** otra vez la receta de su madre.

## Para recordar

- Sobrecarga: varios métodos con el mismo nombre y distintos ingredientes, en el mismo molde.
- Java elige el método según los ingredientes que le das.
- Python no tiene sobrecarga: usa valores por defecto (`nombre: str = ""`).
- Sobrescritura es otra cosa: la hija vuelve a escribir un método de la madre.

## Para saber más

- dev.java, [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/) (en inglés; apartado *Overloading Methods*).
- Documentación de Python, [Default Argument Values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) (en inglés).
