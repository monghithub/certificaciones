# Práctica: un cuadrado que no sustituye y listas con varianza

## Objetivos de aprendizaje

- **4.1.1** Detectar una violación del principio de Liskov.
- **4.1.2** Usar comodines en Java y tipos covariantes y contravariantes en Python.

## Qué vas a hacer

Una función que duplica el ancho de un rectángulo y comprueba que el área se duplica: funciona con un `Rectangulo` y falla con un `Cuadrado` que hereda de él. Después, funciones que leen y escriben en colecciones de tipos relacionados.

## El código

[//]: # (practica:41-subtipado)

```java pestaña
import java.util.ArrayList;
import java.util.List;

class Rectangulo {
    protected int ancho, alto;

    Rectangulo(int ancho, int alto) {
        this.ancho = ancho;
        this.alto = alto;
    }

    void setAncho(int ancho) {
        this.ancho = ancho;
    }

    int area() {
        return ancho * alto;
    }
}

// Viola Liskov: cambia lo que promete setAncho (que el alto no cambia)
class Cuadrado extends Rectangulo {
    Cuadrado(int lado) {
        super(lado, lado);
    }

    @Override
    void setAncho(int ancho) {
        this.ancho = ancho;
        this.alto = ancho;
    }
}

public class Main {
    // Quien usa un Rectangulo confía en que cambiar el ancho no toca el alto
    static String duplicarAncho(Rectangulo r) {
        int antes = r.area();
        r.setAncho(r.ancho * 2);
        return antes + " -> " + r.area() + (r.area() == antes * 2 ? " (lo esperado)" : " (¡sorpresa!)");
    }

    // Covarianza: se puede leer de una lista de cualquier subtipo de Number
    static double sumar(List<? extends Number> numeros) {
        double total = 0;
        for (Number n : numeros) {
            total += n.doubleValue();
        }
        return total;
    }

    // Contravarianza: se puede escribir Integer en una lista de Integer o de cualquier supertipo
    static void anadirUnoDosTres(List<? super Integer> destino) {
        destino.add(1);
        destino.add(2);
        destino.add(3);
    }

    public static void main(String[] args) {
        System.out.println("Rectángulo: " + duplicarAncho(new Rectangulo(2, 3)));
        System.out.println("Cuadrado: " + duplicarAncho(new Cuadrado(3)));

        System.out.println("Suma de enteros: " + sumar(List.of(1, 2, 3)));
        System.out.println("Suma de decimales: " + sumar(List.of(1.5, 2.5)));

        List<Number> numeros = new ArrayList<>();
        anadirUnoDosTres(numeros);
        List<Object> objetos = new ArrayList<>();
        anadirUnoDosTres(objetos);
        System.out.println("Números: " + numeros + ", objetos: " + objetos);
    }
}
```

```python pestaña
from collections.abc import Callable, Sequence


class Rectangulo:
    def __init__(self, ancho: int, alto: int) -> None:
        self.ancho = ancho
        self.alto = alto

    def set_ancho(self, ancho: int) -> None:
        self.ancho = ancho

    def area(self) -> int:
        return self.ancho * self.alto


# Viola Liskov: cambia lo que promete set_ancho (que el alto no cambia)
class Cuadrado(Rectangulo):
    def __init__(self, lado: int) -> None:
        super().__init__(lado, lado)

    def set_ancho(self, ancho: int) -> None:
        self.ancho = ancho
        self.alto = ancho


# Quien usa un Rectangulo confía en que cambiar el ancho no toca el alto
def duplicar_ancho(r: Rectangulo) -> str:
    antes = r.area()
    r.set_ancho(r.ancho * 2)
    return f"{antes} -> {r.area()}" + (" (lo esperado)" if r.area() == antes * 2 else " (¡sorpresa!)")


# Covarianza: Sequence es de solo lectura, así que Sequence[int] sirve donde se pide Sequence[float]
def sumar(numeros: Sequence[float]) -> float:
    return float(sum(numeros))


# Contravarianza: una función que acepta object sirve donde se pide una que acepte int
def aplicar(f: Callable[[int], None], valores: list[int]) -> None:
    for v in valores:
        f(v)


print("Rectángulo:", duplicar_ancho(Rectangulo(2, 3)))
print("Cuadrado:", duplicar_ancho(Cuadrado(3)))
print("Suma de enteros:", sumar([1, 2, 3]))
print("Suma de decimales:", sumar([1.5, 2.5]))
recogidos: list[object] = []
aplicar(recogidos.append, [1, 2, 3])
print("Recogidos:", recogidos)
```

Salida:

```java pestaña
Rectángulo: 6 -> 12 (lo esperado)
Cuadrado: 9 -> 36 (¡sorpresa!)
Suma de enteros: 6.0
Suma de decimales: 4.0
Números: [1, 2, 3], objetos: [1, 2, 3]
```

```python pestaña
Rectángulo: 6 -> 12 (lo esperado)
Cuadrado: 9 -> 36 (¡sorpresa!)
Suma de enteros: 6.0
Suma de decimales: 4.0
Recogidos: [1, 2, 3]
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim sh -c "pip install -q mypy && mypy main.py"
```

## Qué observar

1. **«¡sorpresa!» con el cuadrado:** el código correcto para rectángulos falla con un subtipo que no respeta el contrato.
2. **`sumar` acepta enteros y decimales:** `List<? extends Number>` en Java y `Sequence[float]` en Python son covariantes.
3. **Escribir en listas de supertipos:** `List<? super Integer>` acepta `List<Number>` y `List<Object>`. En Python, `recogidos.append` (que acepta `object`) sirve donde se pide una función que acepte `int`: `Callable` es contravariante en sus argumentos.

## Ejercicios

1. En Java, cambia `sumar(List<? extends Number>)` por `sumar(List<Number>)` y llama con `List.of(1, 2, 3)`. Lee el error.
2. En Python, cambia `Sequence[float]` por `list[float]` y pasa una variable anotada como `list[int]`. Ejecuta `mypy`.
3. Rediseña `Cuadrado` y `Rectangulo` como `record`/`dataclass(frozen=True)` sin `setAncho`, con un método `conAncho` que devuelva un objeto nuevo. ¿Sigue habiendo sorpresa?

### Preguntas de reflexión

- **¿Por qué el cuadrado inmutable sí es un rectángulo válido?** Porque sin métodos que cambien el estado no hay postcondiciones que romper.
- **¿Por qué `List<? extends Number>` no deja añadir elementos?** Porque podría ser una lista de `Double` y añadir un `Integer` la rompería.
