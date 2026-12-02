# Práctica: figuras y escalados

## Objetivos de aprendizaje

- **2.3.1** Ver el despacho dinámico recorriendo una lista de figuras.
- **2.3.2** Comparar la sobrecarga de Java con `singledispatchmethod` de Python.

## Qué vas a hacer

Una jerarquía `Figura` → `Rectangulo` → `Cuadrado` y `Figura` → `Triangulo`. Un bucle pide el nombre y el área de cada figura sin saber cuál es. Además, un `Escalador` con un método `escalar` que se comporta distinto con un entero y con un texto.

Las áreas son enteras para que la salida sea idéntica en los dos lenguajes; el triángulo usa división entera (`/` entre enteros en Java, `//` en Python).

## El código

[//]: # (practica:23-polimorfismo)

```java pestaña
import java.util.List;

class Figura {
    String nombre() {
        return "figura";
    }

    int area() {
        return 0;
    }
}

class Rectangulo extends Figura {
    private final int ancho, alto;

    Rectangulo(int ancho, int alto) {
        this.ancho = ancho;
        this.alto = alto;
    }

    @Override
    String nombre() {
        return "rectángulo " + ancho + "x" + alto;
    }

    @Override
    int area() {
        return ancho * alto;
    }
}

class Cuadrado extends Rectangulo {
    Cuadrado(int lado) {
        super(lado, lado);
    }
}

class Triangulo extends Figura {
    private final int base, altura;

    Triangulo(int base, int altura) {
        this.base = base;
        this.altura = altura;
    }

    @Override
    String nombre() {
        return "triángulo " + base + "x" + altura;
    }

    @Override
    int area() {
        return base * altura / 2;
    }
}

class Escalador {
    // Sobrecarga: mismo nombre, distintos parámetros; el compilador elige
    String escalar(int factor) {
        return "entero " + factor;
    }

    String escalar(String factor) {
        return "texto " + factor;
    }
}

public class Main {
    public static void main(String[] args) {
        List<Figura> figuras = List.of(new Rectangulo(3, 4), new Cuadrado(5), new Triangulo(6, 3));
        int total = 0;
        for (Figura f : figuras) {
            // despacho dinámico: se ejecuta el area() de la clase real del objeto
            System.out.println(f.nombre() + " -> " + f.area());
            total += f.area();
        }
        System.out.println("Área total: " + total);

        Escalador e = new Escalador();
        System.out.println(e.escalar(2));
        System.out.println(e.escalar("doble"));
    }
}
```

```python pestaña
from functools import singledispatchmethod


class Figura:
    def nombre(self) -> str:
        return "figura"

    def area(self) -> int:
        return 0


class Rectangulo(Figura):
    def __init__(self, ancho: int, alto: int) -> None:
        self._ancho = ancho
        self._alto = alto

    def nombre(self) -> str:
        return f"rectángulo {self._ancho}x{self._alto}"

    def area(self) -> int:
        return self._ancho * self._alto


class Cuadrado(Rectangulo):
    def __init__(self, lado: int) -> None:
        super().__init__(lado, lado)


class Triangulo(Figura):
    def __init__(self, base: int, altura: int) -> None:
        self._base = base
        self._altura = altura

    def nombre(self) -> str:
        return f"triángulo {self._base}x{self._altura}"

    def area(self) -> int:
        return self._base * self._altura // 2


class Escalador:
    # Python no tiene sobrecarga; singledispatchmethod elige por el tipo del primer argumento
    @singledispatchmethod
    def escalar(self, factor: object) -> str:
        raise TypeError(f"tipo no admitido: {type(factor).__name__}")

    @escalar.register
    def _(self, factor: int) -> str:
        return f"entero {factor}"

    @escalar.register
    def _(self, factor: str) -> str:
        return f"texto {factor}"


figuras: list[Figura] = [Rectangulo(3, 4), Cuadrado(5), Triangulo(6, 3)]
total = 0
for f in figuras:
    # despacho dinámico: se ejecuta el area() de la clase real del objeto
    print(f"{f.nombre()} -> {f.area()}")
    total += f.area()
print("Área total:", total)

e = Escalador()
print(e.escalar(2))
print(e.escalar("doble"))
```

Salida (la misma en los dos lenguajes):

```text
rectángulo 3x4 -> 12
rectángulo 5x5 -> 25
triángulo 6x3 -> 9
Área total: 46
entero 2
texto doble
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **`Cuadrado` no define `area()` ni `nombre()`:** usa los de `Rectangulo`. Por eso aparece como «rectángulo 5x5».
2. **El bucle no pregunta tipos:** cada figura responde con su método.
3. **La misma salida con mecanismos distintos:** en Java, el compilador elige `escalar(int)` o `escalar(String)`; en Python, `singledispatchmethod` elige al ejecutar.

## Ejercicios

1. Añade un `Rombo(diagonalMayor, diagonalMenor)` con área `D × d / 2` y mételo en la lista. Comprueba que el bucle no cambia.
2. Sobrescribe `nombre()` en `Cuadrado` para que diga «cuadrado 5». ¿Qué otra clase has tenido que tocar? Ninguna.
3. En Python, añade a la lista un objeto `Parcela` que no herede de `Figura` pero tenga `nombre()` y `area()`. Funciona por duck typing. Intenta lo mismo en Java y lee el error.

### Preguntas de reflexión

- **¿Qué ventaja tiene que el bucle no conozca las figuras concretas?** Que añadir figuras no obliga a tocarlo, y no hay riesgo de olvidar un caso en una cadena de `if`.
- **¿Por qué en Java `escalar(2)` llama a `escalar(int)` y no a `escalar(String)`?** Porque el compilador elige la sobrecarga por el tipo del argumento.
