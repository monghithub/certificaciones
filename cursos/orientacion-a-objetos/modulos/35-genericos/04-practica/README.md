# Práctica: una pila genérica y el mayor de una lista

## Objetivos de aprendizaje

- **3.5.1** Escribir una clase y un método genéricos en Java.
- **3.5.2** Escribir lo mismo con la sintaxis de Python 3.12+.
- **3.5.3** Usar un límite y comprobar el borrado de tipos.

## Qué vas a hacer

Una `Pila<T>`/`Pila[T]` y una función `mayor` con límite que funciona con números y con textos. Al final se comprueba que, en ejecución, una pila de textos y una de números son la misma clase.

## El código

[//]: # (practica:35-genericos)

```java pestaña
import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;

// Clase genérica: una pila de cualquier tipo T, comprobada por el compilador
class Pila<T> {
    private final List<T> elementos = new ArrayList<>();

    void apilar(T elemento) {
        elementos.add(elemento);
    }

    T desapilar() {
        if (elementos.isEmpty()) {
            throw new NoSuchElementException("pila vacía");
        }
        return elementos.remove(elementos.size() - 1);
    }

    int tamano() {
        return elementos.size();
    }
}

public class Main {
    // Método genérico con límite: T debe poder compararse consigo mismo
    static <T extends Comparable<T>> T mayor(List<T> valores) {
        T resultado = valores.get(0);
        for (T v : valores) {
            if (v.compareTo(resultado) > 0) {
                resultado = v;
            }
        }
        return resultado;
    }

    public static void main(String[] args) {
        Pila<String> pila = new Pila<>();
        pila.apilar("a");
        pila.apilar("b");
        String cima = pila.desapilar(); // sin conversiones: el compilador sabe que es String
        System.out.println("Cima: " + cima + ", quedan " + pila.tamano());
        System.out.println("Mayor número: " + mayor(List.of(3, 9, 4)));
        System.out.println("Mayor texto: " + mayor(List.of("pera", "uva", "kiwi")));

        // Borrado de tipos: en ejecución, Pila<String> y Pila<Integer> son la misma clase
        System.out.println("¿Misma clase? " + (new Pila<String>().getClass() == new Pila<Integer>().getClass()));
    }
}
```

```python pestaña
from typing import Protocol, Self


class Comparable(Protocol):
    def __lt__(self, otro: Self, /) -> bool: ...


# Clase genérica con la sintaxis de Python 3.12+ (PEP 695): la comprueba un verificador de tipos
class Pila[T]:
    def __init__(self) -> None:
        self._elementos: list[T] = []

    def apilar(self, elemento: T) -> None:
        self._elementos.append(elemento)

    def desapilar(self) -> T:
        if not self._elementos:
            raise IndexError("pila vacía")
        return self._elementos.pop()

    def tamano(self) -> int:
        return len(self._elementos)


# Función genérica con límite: T debe poder compararse
def mayor[T: Comparable](valores: list[T]) -> T:
    resultado = valores[0]
    for v in valores:
        if resultado < v:
            resultado = v
    return resultado


pila: Pila[str] = Pila()
pila.apilar("a")
pila.apilar("b")
cima = pila.desapilar()
print(f"Cima: {cima}, quedan {pila.tamano()}")
print("Mayor número:", mayor([3, 9, 4]))
print("Mayor texto:", mayor(["pera", "uva", "kiwi"]))

# En ejecución los parámetros de tipo no se comprueban: esto funciona aunque la anotación diga str
pila.apilar(42)  # type: ignore[arg-type]
print("¿Misma clase?", type(Pila[str]()) is type(Pila[int]()))
```

Salida:

```java pestaña
Cima: b, quedan 1
Mayor número: 9
Mayor texto: uva
¿Misma clase? true
```

```python pestaña
Cima: b, quedan 1
Mayor número: 9
Mayor texto: uva
¿Misma clase? True
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py

# Verificar los tipos de Python (necesita red para instalar mypy)
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim sh -c "pip install -q mypy && mypy main.py"
```

## Qué observar

1. **Sin conversiones:** `desapilar()` devuelve `String`/`str` directamente.
2. **`mayor` sirve para números y textos** porque los dos cumplen el límite.
3. **Misma clase en ejecución** en los dos lenguajes, por motivos distintos: borrado en Java, ausencia de comprobación en Python.
4. **`pila.apilar(42)` funciona en Python** al ejecutar. El comentario `# type: ignore[arg-type]` le dice a `mypy` que se calle; quítalo y verás el error.

## Ejercicios

1. En Java, intenta `pila.apilar(3)` en la `Pila<String>` y lee el error del compilador.
2. Añade a `Pila` un método `mirar()` que devuelva la cima sin quitarla, con su caso de pila vacía.
3. Escribe un método genérico `intercambiar` que reciba un par y devuelva otro con los elementos al revés (`record Par<A, B>` en Java; `tuple[A, B]` en Python).

### Preguntas de reflexión

- **¿Qué gana la versión genérica frente a una pila de `Object`?** Errores al compilar (o al verificar) en lugar de al ejecutar, y sin conversiones.
- **Si Python no comprueba los tipos al ejecutar, ¿para qué sirven sus genéricos?** Para que el verificador y el editor detecten errores y autocompleten.
