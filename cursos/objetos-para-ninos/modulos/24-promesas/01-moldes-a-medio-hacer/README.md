# Moldes a medio hacer

## Lo que vas a aprender

- **2.4.1** Crear moldes a medio hacer que no fabrican objetos (clases abstractas).

## Un animal… ¿de qué tipo?

En la granja hay perros, gatos y vacas. Pero ¿has visto alguna vez «un animal» a secas, que no sea de ningún tipo? No. «Animal» es una idea que agrupa a todos, pero cada animal de verdad es de un tipo concreto.

En el módulo anterior, `Animal` decía «...» al hablar. Era un apaño: un animal de verdad siempre hace un sonido concreto. Lo que queremos decir es «todo animal sabe hablar, pero **cada tipo** dice cómo».

## El molde a medio hacer

Un molde puede quedar **a medio hacer**: tiene partes escritas y otras solo anunciadas, que sus hijas tienen que completar. Con un molde así **no se fabrican objetos**: solo sirve de madre. Los programadores lo llaman *clase abstracta*.

- **En Java** se escribe `abstract` delante de `class` y delante de cada método sin terminar.
- **En Python**, la clase es hija de `ABC` y cada método sin terminar lleva `@abstractmethod` encima. `ABC` y `abstractmethod` se traen de `abc` con un `import`.

```java pestaña
abstract class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    abstract String sonido();

    String presentarse() {
        return nombre + " dice " + sonido();
    }
}

class Vaca extends Animal {
    Vaca(String nombre) {
        super(nombre);
    }

    @Override
    String sonido() {
        return "¡muu!";
    }
}

void main() {
    var lola = new Vaca("Lola");
    IO.println(lola.presentarse());
}
```

```python pestaña
from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    @abstractmethod
    def sonido(self) -> str: ...

    def presentarse(self) -> str:
        return f"{self.nombre} dice {self.sonido()}"


class Vaca(Animal):
    def sonido(self) -> str:
        return "¡muu!"


lola = Vaca("Lola")
print(lola.presentarse())
```

```text
Lola dice ¡muu!
```

- `sonido` está **anunciado** pero sin terminar: en Java no tiene llaves y en Python tiene `...` en lugar de código.
- `presentarse` está **terminado** y lo heredan todas las hijas.
- `Vaca` completa lo que faltaba: su `sonido`.

## Intentar fabricar con un molde a medio hacer

Si intentas fabricar «un animal» a secas, los dos lenguajes se quejan:

```java pestaña
Main.java:6: error: Main.Animal is abstract; cannot be instantiated
    var algo = new Animal();
               ^
```

```python pestaña
TypeError: Can't instantiate abstract class Animal without an implementation for abstract method 'sonido'
```

Java dice: «`Animal` es abstracta; no se pueden fabricar objetos con ella». Python dice: «no puedo fabricar un `Animal` porque le falta el método `sonido`».

Lo mismo pasa con una hija que se olvida de completar algo: en Java no compila, y en Python no se puede fabricar.

```mermaid
flowchart TB
    A["🍪 <b>Animal</b><br/>a medio hacer<br/>🎮 sonido: sin terminar"]
    V["🍪 <b>Vaca</b><br/>🎮 sonido: ¡muu!"] -->|"👪 es un"| A
    G["🍪 <b>Gallina</b><br/>🎮 sonido: ¡coc!"] -->|"👪 es un"| A
    V -->|"fabrica"| L["🧸 <b>Lola</b>"]
    class A aviso
    class V,G accion
    class L dato
```

```nodos
A:
  titulo: El molde a medio hacer
  texto: Tiene presentarse terminado y sonido sin terminar. No fabrica objetos.
V:
  titulo: Vaca
  texto: Completa sonido, así que ya es un molde terminado y puede fabricar vacas.
G:
  titulo: Gallina
  texto: Otra hija que completa sonido a su manera.
L:
  titulo: Lola
  texto: Una vaca de verdad. Sabe presentarse gracias a la madre y sabe su sonido gracias a Vaca.
```

## Para recordar

- Un molde a medio hacer (*clase abstracta*) no fabrica objetos: solo sirve de madre.
- Puede tener métodos terminados y otros solo anunciados.
- Java: `abstract class` y `abstract` en los métodos. Python: hija de `ABC` y `@abstractmethod`.
- Las hijas tienen que completar todo lo que falta para poder fabricar objetos.

## Para saber más

- dev.java, [Abstract Methods and Classes](https://dev.java/learn/language/oop/inheritance/abstract-classes/) (en inglés).
- Documentación de Python, [abc](https://docs.python.org/3/library/abc.html) (en inglés).
