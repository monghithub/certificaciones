# Práctica: ventas con funciones

## Objetivos de aprendizaje

- **4.6.1** Usar lambdas, referencias a métodos y cierres.
- **4.6.2** Combinar objetos de valor inmutables con una tubería funcional.

## Qué vas a hacer

Una lista de ventas inmutables (`record`, `dataclass(frozen=True)`) que se filtra por región, se le aplica el IVA con una función creada por un cierre y se suma. Después, composición de funciones.

## El código

[//]: # (practica:46-objetos-y-funciones)

```java pestaña
import java.util.List;
import java.util.function.Function;
import java.util.function.IntUnaryOperator;
import java.util.function.Predicate;

record Venta(String producto, int importe, String region) {
}

public class Main {
    // Una lambda captura variables de su entorno (deben ser efectivamente finales): es un cierre
    static IntUnaryOperator conIva(int porcentaje) {
        return importe -> importe + importe * porcentaje / 100;
    }

    public static void main(String[] args) {
        List<Venta> ventas = List.of(
                new Venta("taza", 900, "norte"), new Venta("tetera", 2000, "sur"),
                new Venta("té", 300, "norte"), new Venta("cafetera", 4500, "norte"));

        // Estilo funcional: datos inmutables y una tubería de transformaciones sin estado
        Predicate<Venta> delNorte = v -> v.region().equals("norte");
        IntUnaryOperator iva21 = conIva(21);
        int total = ventas.stream()
                .filter(delNorte)
                .mapToInt(Venta::importe)
                .map(iva21)
                .sum();
        System.out.println("Total norte con IVA: " + total);

        // Las funciones son valores: se guardan, se pasan y se componen
        Function<String, String> mayusculas = String::toUpperCase;
        Function<String, String> conMarca = s -> "*" + s + "*";
        System.out.println(mayusculas.andThen(conMarca).apply("oferta"));

        // Una interfaz funcional es una interfaz con un único método abstracto
        Runnable saludo = () -> System.out.println("Runnable es una interfaz funcional");
        saludo.run();
    }
}
```

```python pestaña
from collections.abc import Callable
from dataclasses import dataclass
from functools import reduce


@dataclass(frozen=True)
class Venta:
    producto: str
    importe: int
    region: str


# Una función que devuelve otra captura las variables de su entorno: es un cierre
def con_iva(porcentaje: int) -> Callable[[int], int]:
    return lambda importe: importe + importe * porcentaje // 100


ventas = [Venta("taza", 900, "norte"), Venta("tetera", 2000, "sur"),
          Venta("té", 300, "norte"), Venta("cafetera", 4500, "norte")]

# Estilo funcional: datos inmutables y una tubería de transformaciones sin estado
iva21 = con_iva(21)
total = sum(iva21(v.importe) for v in ventas if v.region == "norte")
print("Total norte con IVA:", total)


# Las funciones son objetos: se guardan, se pasan y se componen
def componer(*fs: Callable[[str], str]) -> Callable[[str], str]:
    return lambda x: reduce(lambda acc, f: f(acc), fs, x)


print(componer(str.upper, lambda s: f"*{s}*")("oferta"))
print("Una función también es un objeto con atributos:", con_iva.__name__)
```

Salida:

```java pestaña
Total norte con IVA: 6897
*OFERTA*
Runnable es una interfaz funcional
```

```python pestaña
Total norte con IVA: 6897
*OFERTA*
Una función también es un objeto con atributos: con_iva
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **6897 = 1089 + 363 + 5445:** el IVA se aplica a cada venta del norte antes de sumar, con división entera.
2. **`conIva(21)` devuelve una función** que recuerda el 21.
3. **`andThen` en Java y `componer` en Python** encadenan funciones: primero mayúsculas, después la marca.

## Ejercicios

1. Calcula el total por región (`Collectors.groupingBy` en Java; un diccionario o `itertools.groupby` en Python).
2. Escribe la misma suma con un bucle y una variable acumuladora. ¿Cuál se lee mejor?
3. En Python, crea una lista de funciones con `[lambda: i for i in range(3)]` y llámalas. Corrige el resultado.

### Preguntas de reflexión

- **¿Por qué las ventas son inmutables?** Porque la tubería no debe cambiar los datos de entrada: cada paso produce valores nuevos.
- **¿Tendría sentido una jerarquía de clases `CalculadoraDeIva`?** Para un porcentaje, no: una función basta. Si el cálculo tuviera estado o muchas variantes con reglas, quizá.
