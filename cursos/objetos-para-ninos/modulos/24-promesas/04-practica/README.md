# Práctica: la exhibición de vuelo

## Lo que vas a aprender

- **2.4.1** Usar un molde a medio hacer (`Animal`) que sus hijas completan.
- **2.4.2** Escribir y cumplir una lista de promesas (`Volador`).
- **2.4.3** Escribir un método que pide «algo que sepa volar».

## Qué vas a hacer

Vas a organizar una exhibición de vuelo:

- 🍪 `Animal` es un molde a medio hacer: sabe presentarse, pero cada animal tiene que decir su `sonido`.
- 📜 `Volador` es una lista de promesas: quien la cumpla sabe `volar()`.
- 🍪 `Pajaro` es hijo de `Animal` **y además** cumple `Volador`.
- 🍪 `Avion` no es un animal, pero también cumple `Volador`.
- 🎮 `exhibicion` recibe una lista de voladores y les pide que vuelen.

## El código

[//]: # (practica:24-voladores)

```java pestaña
interface Volador {
    String volar();
}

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

class Pajaro extends Animal implements Volador {
    Pajaro(String nombre) {
        super(nombre);
    }

    @Override
    String sonido() {
        return "¡pío!";
    }

    @Override
    public String volar() {
        return nombre + " vuela batiendo las alas";
    }
}

class Avion implements Volador {
    @Override
    public String volar() {
        return "El avión vuela con sus motores";
    }
}

void exhibicion(List<Volador> voladores) {
    for (Volador volador : voladores) {
        IO.println(volador.volar());
    }
}

void main() {
    var pipo = new Pajaro("Pipo");
    IO.println(pipo.presentarse());
    exhibicion(List.of(pipo, new Avion()));
}
```

```python pestaña
from abc import ABC, abstractmethod
from typing import Protocol


class Volador(Protocol):
    def volar(self) -> str: ...


class Animal(ABC):
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre

    @abstractmethod
    def sonido(self) -> str: ...

    def presentarse(self) -> str:
        return f"{self.nombre} dice {self.sonido()}"


class Pajaro(Animal):
    def sonido(self) -> str:
        return "¡pío!"

    def volar(self) -> str:
        return f"{self.nombre} vuela batiendo las alas"


class Avion:
    def volar(self) -> str:
        return "El avión vuela con sus motores"


def exhibicion(voladores: list[Volador]) -> None:
    for volador in voladores:
        print(volador.volar())


pipo = Pajaro("Pipo")
print(pipo.presentarse())
exhibicion([pipo, Avion()])
```

Salida (la misma en los dos lenguajes):

```text
Pipo dice ¡pío!
Pipo vuela batiendo las alas
El avión vuela con sus motores
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Dos cosas a la vez:** Pipo es un `Animal` (sabe presentarse) y es un `Volador` (sabe volar).
2. **Familias distintas, misma promesa:** el avión no es un animal, pero entra en la exhibición porque sabe volar.
3. **`exhibicion` no conoce a nadie:** solo pide voladores. No sabe si son pájaros o aviones.
4. **Java firma, Python no:** en Java, `Pajaro` y `Avion` escriben `implements Volador`. En Python les basta con tener `volar()`.

## Retos

1. Añade un `Dragon` que vuele echando fuego y mételo en la exhibición.
2. Intenta fabricar un `new Animal("algo")` (Java) o un `Animal("algo")` (Python). Lee el error.
3. Crea un `Pinguino` hijo de `Animal` con su sonido. ¿Debería cumplir `Volador`? ¿Qué pasa si intentas meterlo en la exhibición de Java?
4. En Java, quita `public` de `volar()` en `Avion` y lee el error.

### Preguntas para pensar

1. ¿Por qué `Animal` es un molde a medio hacer y no una lista de promesas? *Porque tiene código ya escrito (`presentarse`) que heredan sus hijas.*
2. ¿Por qué `Volador` es una lista de promesas y no una madre? *Porque cosas de familias distintas, como pájaros y aviones, pueden volar.*
