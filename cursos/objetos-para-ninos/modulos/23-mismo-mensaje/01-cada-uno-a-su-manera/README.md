# Cada uno responde a su manera

## Lo que vas a aprender

- **2.3.1** Explicar que cada objeto responde al mismo mensaje a su manera.

## «¡A hablar!»

Imagina que en una granja dices «¡a hablar!». El perro ladra, el gato maúlla y la vaca muge. Has dado **un solo mensaje** ✉️, pero cada animal responde **a su manera**.

Los programadores lo llaman *polimorfismo*, que quiere decir «muchas formas»: el mismo mensaje toma muchas formas según quién lo recibe.

## Primero, las listas

Para hablar con todos los animales a la vez, necesitas guardarlos juntos. Para eso sirve una **lista**: una fila de etiquetas, una detrás de otra.

```java pestaña
void main() {
    List<String> frutas = List.of("manzana", "pera", "uva");
    for (String fruta : frutas) {
        IO.println("Me gusta la " + fruta);
    }
}
```

```python pestaña
frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print("Me gusta la " + fruta)
```

```text
Me gusta la manzana
Me gusta la pera
Me gusta la uva
```

- **En Java**, `List.of(...)` crea la lista y `List<String>` dice que guarda textos. `for (String fruta : frutas)` se lee «para cada fruta de la lista».
- **En Python**, la lista se escribe entre corchetes `[ ]` y `for fruta in frutas:` se lee igual.

## El mismo mensaje a toda la granja

Ahora guarda animales en la lista y envía a cada uno el mensaje `hablar()`:

```java pestaña
class Animal {
    String hablar() {
        return "...";
    }
}

class Perro extends Animal {
    @Override
    String hablar() {
        return "¡Guau!";
    }
}

class Gato extends Animal {
    @Override
    String hablar() {
        return "¡Miau!";
    }
}

class Vaca extends Animal {
    @Override
    String hablar() {
        return "¡Muu!";
    }
}

void main() {
    List<Animal> granja = List.of(new Perro(), new Gato(), new Vaca());
    for (Animal animal : granja) {
        IO.println(animal.hablar());
    }
}
```

```python pestaña
class Animal:
    def hablar(self) -> str:
        return "..."


class Perro(Animal):
    def hablar(self) -> str:
        return "¡Guau!"


class Gato(Animal):
    def hablar(self) -> str:
        return "¡Miau!"


class Vaca(Animal):
    def hablar(self) -> str:
        return "¡Muu!"


granja: list[Animal] = [Perro(), Gato(), Vaca()]
for animal in granja:
    print(animal.hablar())
```

```text
¡Guau!
¡Miau!
¡Muu!
```

Fíjate en el `for`: la etiqueta `animal` es de tipo `Animal`, y el código siempre escribe lo mismo: `animal.hablar()`. Pero cada vez responde **el objeto de verdad**: primero el perro, luego el gato y luego la vaca.

```mermaid
flowchart LR
    F["🔁 <b>for</b><br/>animal.hablar()"] -->|"✉️ hablar"| P["🧸 <b>Perro</b><br/>¡Guau!"]
    F -->|"✉️ hablar"| G["🧸 <b>Gato</b><br/>¡Miau!"]
    F -->|"✉️ hablar"| V["🧸 <b>Vaca</b><br/>¡Muu!"]
    class F proceso
    class P,G,V accion
```

```nodos
F:
  titulo: El bucle
  texto: Envía el mismo mensaje a cada animal de la lista, sin preguntar de qué tipo es.
P:
  titulo: El perro
  texto: Recibe hablar y usa su propio método.
G:
  titulo: El gato
  texto: Recibe el mismo mensaje y responde a su manera.
V:
  titulo: La vaca
  texto: Lo mismo. Cada objeto decide cómo cumplir el mensaje.
```

## Por qué es tan útil

Si mañana añades una oveja, **el bucle no cambia**: solo escribes el molde `Oveja` con su `hablar` y la metes en la lista. El código que habla con la granja no necesita saber qué animales hay.

Sin polimorfismo tendrías que preguntar uno por uno: «si es un perro, ladra; si es un gato, maúlla; si es una vaca…». Y cada animal nuevo te obligaría a añadir otra pregunta.

## Para recordar

- Polimorfismo: el mismo mensaje, cada objeto responde a su manera.
- Una lista guarda varias etiquetas en fila. Con `for` recorres la lista.
- El código envía `animal.hablar()` y responde el objeto de verdad.
- Para añadir un animal nuevo no hace falta cambiar el bucle.

## Para saber más

- dev.java, [Polymorphism](https://dev.java/learn/language/oop/inheritance/polymorphism/) (en inglés).
- Documentación de Python, [Lists](https://docs.python.org/3/tutorial/introduction.html#lists) (en inglés).
