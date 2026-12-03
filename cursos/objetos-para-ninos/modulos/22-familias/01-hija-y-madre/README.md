# La clase hija y la clase madre

## Lo que vas a aprender

- **2.2.1** Crear una clase hija que aprovecha lo de su madre (`extends`, `super`).

## Lo que se repite

Imagina un juego con perros y gatos. Los dos tienen nombre, los dos comen y los dos duermen. Si escribes un molde `Perro` y otro `Gato`, repetirás casi todo dos veces.

Pero un perro **es un** animal, y un gato también **es un** animal. Lo que tienen en común se puede escribir una sola vez en un molde `Animal`.

## Familias de moldes 👪

Un molde puede ser **hijo** de otro. La clase hija recibe todo lo que tiene la madre (sus atributos y sus métodos) y puede añadir cosas nuevas. Los programadores lo llaman *herencia*: la hija *hereda* de la madre.

- La madre también se llama *superclase* o clase *padre*.
- La hija también se llama *subclase*.

```java pestaña
class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    String dormir() {
        return nombre + " duerme: zzz";
    }
}

class Perro extends Animal {
    Perro(String nombre) {
        super(nombre);
    }

    String traerPelota() {
        return nombre + " trae la pelota";
    }
}

void main() {
    var toby = new Perro("Toby");
    IO.println(toby.dormir());
    IO.println(toby.traerPelota());
}
```

```python pestaña
class Animal:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    def dormir(self) -> str:
        return f"{self.nombre} duerme: zzz"


class Perro(Animal):
    def __init__(self, nombre: str) -> None:
        super().__init__(nombre)

    def traer_pelota(self) -> str:
        return f"{self.nombre} trae la pelota"


toby = Perro("Toby")
print(toby.dormir())
print(toby.traer_pelota())
```

```text
Toby duerme: zzz
Toby trae la pelota
```

El molde `Perro` no tiene ningún método `dormir`, pero Toby sabe dormir: lo **hereda** de `Animal`. Además, sabe traer la pelota, que es solo de los perros.

## Cómo se dice «es hija de»

- **En Java** se escribe `extends` después del nombre: `class Perro extends Animal`. *Extends* significa «amplía».
- **En Python** se escribe la madre entre paréntesis: `class Perro(Animal):`.

```mermaid
flowchart TB
    A["🍪 <b>Animal</b><br/>🎒 nombre<br/>🎮 dormir"]
    P["🍪 <b>Perro</b><br/>🎮 traerPelota"] -->|"👪 es un"| A
    G["🍪 <b>Gato</b><br/>🎮 trepar"] -->|"👪 es un"| A
    class A proceso
    class P,G accion
```

```nodos
A:
  titulo: La clase madre
  texto: Tiene lo común a todos los animales. Las hijas lo reciben sin escribirlo otra vez.
P:
  titulo: Una clase hija
  texto: Un Perro es un Animal. Tiene nombre y sabe dormir porque lo hereda, y además sabe traer la pelota.
G:
  titulo: Otra clase hija
  texto: Un Gato también es un Animal. Hereda lo mismo y añade lo suyo.
```

## `super`: avisar a la madre

Cuando nace un perro, también tiene que prepararse su parte de animal, por ejemplo su nombre. Eso lo hace el constructor de `Animal`. Por eso el constructor de `Perro` llama primero al de su madre con `super`:

- **Java:** `super(nombre);` en la primera línea del constructor.
- **Python:** `super().__init__(nombre)`.

*Super* significa «de arriba»: la clase que está por encima en la familia.

Si en Java se te olvida, la madre se queda sin su nombre y Java se queja:

```text
Main.java:10: error: constructor Animal in class Main.Animal cannot be applied to given types;
    Perro(String nombre) {
                         ^
  required: String
  found:    no arguments
```

Quiere decir: «el constructor de `Animal` necesita un `String` (*required*) y no le has dado nada (*found: no arguments*)».

## La prueba del «es un»

Antes de hacer una familia, di la frase en voz alta: «un perro **es un** animal». Si suena bien, la herencia encaja. «Una rueda es un coche» suena mal: una rueda no es un coche, sino una parte suya. Eso se hace de otra forma, que verás en el módulo 25.

## Para recordar

- La clase hija hereda todo lo de la madre y puede añadir cosas nuevas.
- Java: `class Perro extends Animal`. Python: `class Perro(Animal):`.
- El constructor de la hija llama al de la madre con `super`.
- Usa herencia solo si «la hija es una madre» suena bien.

## Para saber más

- dev.java, [Inheritance](https://dev.java/learn/language/oop/inheritance/) (en inglés).
- Documentación de Python, [Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance) (en inglés).
