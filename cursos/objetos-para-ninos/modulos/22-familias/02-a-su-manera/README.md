# Cada hija, a su manera

## Lo que vas a aprender

- **2.2.2** Hacer que la hija haga algo a su manera (sobrescribir).

## El mismo botón, otro sonido

Todos los animales saben hablar, pero cada uno a su manera: el perro dice «¡guau!» y el gato, «¡miau!». La madre `Animal` puede tener un método `hablar`, y cada hija lo puede **volver a escribir** a su manera. Los programadores lo llaman *sobrescribir*.

```java pestaña
class Animal {
    String hablar() {
        return "...";
    }
}

class Perro extends Animal {
    @Override
    String hablar() {
        return "¡guau!";
    }
}

class Pez extends Animal {
}

void main() {
    IO.println(new Perro().hablar());
    IO.println(new Pez().hablar());
}
```

```python pestaña
class Animal:
    def hablar(self) -> str:
        return "..."


class Perro(Animal):
    def hablar(self) -> str:
        return "¡guau!"


class Pez(Animal):
    pass


print(Perro().hablar())
print(Pez().hablar())
```

```text
¡guau!
...
```

- `Perro` sobrescribe `hablar`: usa el suyo.
- `Pez` no lo sobrescribe: usa el de la madre, que dice «...».

## `@Override`: una etiqueta que te protege

En Java, encima del método sobrescrito se pone `@Override`, que significa «sobrescribe». No cambia lo que hace el programa, pero Java comprueba que de verdad existe un método igual en la madre.

¿Para qué sirve? Imagina que te equivocas y escribes `habla` en lugar de `hablar`. Sin `@Override`, Java pensaría que es un método nuevo y el perro seguiría diciendo «...». Con `@Override`, Java te avisa:

```text
Main.java:8: error: method does not override or implement a method from a supertype
    @Override
    ^
```

Quiere decir: «este método no sobrescribe nada de la madre». Python no tiene esta comprobación, así que fíjate bien en los nombres.

## Añadir a lo de la madre

A veces la hija no quiere cambiarlo todo, sino **añadir algo** a lo que hace la madre. Para eso llama al método de la madre con `super` y luego añade lo suyo:

```java pestaña
class Animal {
    String nombre;

    Animal(String nombre) {
        this.nombre = nombre;
    }

    String presentarse() {
        return "Soy " + nombre;
    }
}

class Gato extends Animal {
    Gato(String nombre) {
        super(nombre);
    }

    @Override
    String presentarse() {
        return super.presentarse() + " y ronroneo";
    }
}

void main() {
    IO.println(new Gato("Misi").presentarse());
}
```

```python pestaña
class Animal:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    def presentarse(self) -> str:
        return f"Soy {self.nombre}"


class Gato(Animal):
    def presentarse(self) -> str:
        return super().presentarse() + " y ronroneo"


print(Gato("Misi").presentarse())
```

```text
Soy Misi y ronroneo
```

`super.presentarse()` (Java) y `super().presentarse()` (Python) significan «haz lo que hace mi madre». Luego el gato le añade « y ronroneo».

En Python, `Gato` no tiene `__init__`: usa el de su madre. En Java, en cambio, cada hija escribe su constructor, aunque solo llame a `super`.

## Para recordar

- Sobrescribir es volver a escribir en la hija un método de la madre, a su manera.
- Si la hija no lo sobrescribe, usa el de la madre.
- En Java, `@Override` comprueba que de verdad sobrescribes algo.
- Con `super.metodo()` (Java) o `super().metodo()` (Python) la hija usa lo de la madre y le añade lo suyo.

## Para saber más

- dev.java, [Overriding and Hiding Methods](https://dev.java/learn/language/oop/inheritance/overriding/) (en inglés).
- Documentación de Python, [super()](https://docs.python.org/3/builtins/functions.html#super) (en inglés).
