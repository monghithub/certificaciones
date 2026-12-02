# Práctica: dinero inmutable y una cesta protegida

## Objetivos de aprendizaje

- **3.3.1** Crear un objeto de valor con `record` y `dataclass(frozen=True)`.
- **3.3.2** Proteger una colección con una copia defensiva.

## Qué vas a hacer

`Dinero`, un objeto de valor que valida en su construcción y suma devolviendo otro objeto, y `Cesta`, que copia la lista que recibe para que nadie la cambie desde fuera.

## El código

[//]: # (practica:33-inmutabilidad)

```java pestaña
import java.util.ArrayList;
import java.util.List;

// Objeto de valor inmutable: record genera constructor, accesores, equals, hashCode y toString
record Dinero(int centimos, String moneda) {
    Dinero { // constructor compacto: valida
        if (centimos < 0) {
            throw new IllegalArgumentException("céntimos negativos");
        }
    }

    Dinero sumar(Dinero otro) { // no cambia este objeto: devuelve otro
        if (!moneda.equals(otro.moneda)) {
            throw new IllegalArgumentException("monedas distintas");
        }
        return new Dinero(centimos + otro.centimos, moneda);
    }
}

// Copia defensiva: la cesta no comparte su lista con quien se la pasó
record Cesta(List<String> articulos) {
    Cesta {
        articulos = List.copyOf(articulos);
    }
}

public class Main {
    public static void main(String[] args) {
        Dinero cinco = new Dinero(500, "EUR");
        Dinero total = cinco.sumar(new Dinero(250, "EUR"));
        System.out.println(cinco + " + 250 = " + total);
        System.out.println("¿Iguales por valor? " + total.equals(new Dinero(750, "EUR")));

        List<String> lista = new ArrayList<>(List.of("pan", "leche"));
        Cesta cesta = new Cesta(lista);
        lista.add("huevos"); // cambia la lista original, no la de la cesta
        System.out.println("Cesta: " + cesta.articulos());
        try {
            cesta.articulos().add("café");
        } catch (UnsupportedOperationException e) {
            System.out.println("No se puede cambiar la cesta");
        }
    }
}
```

```python pestaña
from dataclasses import dataclass


# Objeto de valor inmutable: frozen=True genera __init__, __eq__, __hash__ y __repr__ y prohíbe asignar
@dataclass(frozen=True)
class Dinero:
    centimos: int
    moneda: str

    def __post_init__(self) -> None:  # valida tras el __init__ generado
        if self.centimos < 0:
            raise ValueError("céntimos negativos")

    def sumar(self, otro: "Dinero") -> "Dinero":  # no cambia este objeto: devuelve otro
        if self.moneda != otro.moneda:
            raise ValueError("monedas distintas")
        return Dinero(self.centimos + otro.centimos, self.moneda)


# Copia defensiva: la cesta no comparte su lista con quien se la pasó
@dataclass(frozen=True)
class Cesta:
    articulos: tuple[str, ...]

    def __init__(self, articulos: list[str]) -> None:
        object.__setattr__(self, "articulos", tuple(articulos))


cinco = Dinero(500, "EUR")
total = cinco.sumar(Dinero(250, "EUR"))
print(f"{cinco} + 250 = {total}")
print("¿Iguales por valor?", total == Dinero(750, "EUR"))

lista = ["pan", "leche"]
cesta = Cesta(lista)
lista.append("huevos")  # cambia la lista original, no la de la cesta
print("Cesta:", list(cesta.articulos))
try:
    cesta.articulos = ("café",)
except AttributeError:
    print("No se puede cambiar la cesta")
```

Salida:

```java pestaña
Dinero[centimos=500, moneda=EUR] + 250 = Dinero[centimos=750, moneda=EUR]
¿Iguales por valor? true
Cesta: [pan, leche]
No se puede cambiar la cesta
```

```python pestaña
Dinero(centimos=500, moneda='EUR') + 250 = Dinero(centimos=750, moneda='EUR')
¿Iguales por valor? True
Cesta: ['pan', 'leche']
No se puede cambiar la cesta
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **`cinco` sigue valiendo 500** después de sumar: `sumar` devuelve un objeto nuevo.
2. **La representación la genera el lenguaje:** `Dinero[centimos=500, moneda=EUR]` en Java y `Dinero(centimos=500, moneda='EUR')` en Python. Por eso hay dos salidas.
3. **«huevos» no entra en la cesta:** la cesta guardó su propia copia.
4. **La cesta no se puede cambiar:** en Java, la lista de `List.copyOf` rechaza `add`; en Python, asignar a una `dataclass(frozen=True)` lanza `FrozenInstanceError`, que es un `AttributeError`.

## Ejercicios

1. Quita la copia defensiva (`List.copyOf`, `tuple(...)`) y vuelve a ejecutar. ¿Entra «huevos»?
2. Añade a `Dinero` un método `multiplicar(int)` y una validación de moneda (tres letras en mayúsculas).
3. Usa `Dinero` como clave de un mapa (`HashMap`, `dict`) de importes a nombres. ¿Por qué funciona sin escribir `equals` ni `__hash__`?

### Preguntas de reflexión

- **¿Por qué `sumar` no cambia el objeto?** Porque es un valor: 5 € más 2,50 € es otro importe, no el mismo billete alterado.
- **¿Basta `frozen=True` para que la cesta sea inmutable?** No: hay que guardar un tipo inmutable (tupla); con una lista, se podría cambiar por dentro.
