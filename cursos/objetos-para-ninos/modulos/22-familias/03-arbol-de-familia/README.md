# El árbol de familia

## Lo que vas a aprender

- **2.2.3** Dibujar el árbol de familia hasta `Object` y `object`.

## Las familias tienen abuelas

Una clase hija puede tener a su vez hijas. Por ejemplo: un `Cachorro` es un `Perro`, y un `Perro` es un `Animal`. Así se forma un **árbol de familia**, como el de tu familia: hijas, madres, abuelas…

El cachorro hereda de su madre `Perro` y, a través de ella, también de su abuela `Animal`.

## Arriba del todo

¿Y `Animal`? ¿No tiene madre? Sí que la tiene, aunque no la escribas. En los dos lenguajes, **todas las clases** tienen una antepasada común arriba del todo:

- **En Java** se llama `Object`, con mayúscula.
- **En Python** se llama `object`, con minúscula.

Si no escribes `extends` (Java) ni pones una madre entre paréntesis (Python), tu clase es hija de `Object` u `object`.

```mermaid
flowchart BT
    C["🍪 <b>Cachorro</b>"] -->|"👪 es un"| P["🍪 <b>Perro</b>"]
    G["🍪 <b>Gato</b>"] -->|"👪 es un"| A["🍪 <b>Animal</b>"]
    P -->|"👪 es un"| A
    A -->|"👪 es un"| O["🌳 <b>Object / object</b><br/>la antepasada de todas"]
    class C,P,G accion
    class A proceso
    class O servicio
```

```nodos
C:
  titulo: Cachorro
  texto: Hereda de Perro y, a través de Perro, de Animal y de Object.
P:
  titulo: Perro
  texto: Hija de Animal y madre de Cachorro.
G:
  titulo: Gato
  texto: Otra hija de Animal. Es hermana de Perro en el árbol.
A:
  titulo: Animal
  texto: No escribe extends ni pone una madre, así que es hija directa de Object (Java) u object (Python).
O:
  titulo: Object y object
  texto: La clase de arriba del todo. En Java se escribe con mayúscula y en Python con minúscula.
```

## Preguntar por la familia

Puedes preguntar si un objeto **es de** una familia:

- **Java:** `toby instanceof Animal`. *Instance of* significa «es un ejemplar de».
- **Python:** `isinstance(toby, Animal)`.

También puedes preguntar quién es la madre de un molde:

```java pestaña
class Animal {
}

class Perro extends Animal {
}

void main() {
    var toby = new Perro();
    IO.println(toby instanceof Animal);
    IO.println(Perro.class.getSuperclass().getSimpleName());
    IO.println(Animal.class.getSuperclass().getSimpleName());
}
```

```python pestaña
class Animal:
    pass


class Perro(Animal):
    pass


toby = Perro()
print(isinstance(toby, Animal))
print(Perro.__base__.__name__)
print(Animal.__base__.__name__)
```

Salida:

```java pestaña
true
Animal
Object
```

```python pestaña
True
Animal
object
```

Toby es un `Animal`. La madre de `Perro` es `Animal`, y la de `Animal` es `Object` (Java) u `object` (Python).

## Lo que regala la antepasada

Como todas las clases descienden de `Object` u `object`, todos los objetos saben hacer algunas cosas sin que las escribas. Por ejemplo, convertirse en texto para mostrarse. Lo verás en el módulo 26.

## Para recordar

- Las familias forman un árbol: hijas, madres, abuelas…
- Una clase hereda de su madre y de todas las que están por encima.
- Arriba del todo está `Object` en Java y `object` en Python.
- `instanceof` (Java) e `isinstance` (Python) preguntan si un objeto es de una familia.

## Para saber más

- dev.java, [Object as a Superclass](https://dev.java/learn/language/oop/inheritance/objects/) (en inglés).
- Documentación de Python, [isinstance()](https://docs.python.org/3/builtins/functions.html#isinstance) (en inglés).
