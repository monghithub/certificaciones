# Límites de tipo y borrado de tipos

## Objetivos de aprendizaje

- **3.5.3** Usar límites de tipo y entender el borrado de tipos.

## Límites: «cualquier tipo que sepa…»

Para encontrar el mayor de una lista, los elementos tienen que poder compararse. Un **límite** restringe el parámetro de tipo:

```java pestaña
static <T extends Comparable<T>> T mayor(List<T> valores) {
    T resultado = valores.get(0);
    for (T v : valores) {
        if (v.compareTo(resultado) > 0) {      // permitido: T es Comparable
            resultado = v;
        }
    }
    return resultado;
}

mayor(List.of(3, 9, 4));                       // 9
mayor(List.of("pera", "uva", "kiwi"));         // uva
```

```python pestaña
class Comparable(Protocol):
    def __lt__(self, otro: Self, /) -> bool: ...


def mayor[T: Comparable](valores: list[T]) -> T:
    resultado = valores[0]
    for v in valores:
        if resultado < v:                      # permitido: T es Comparable
            resultado = v
    return resultado
```

En Java, `extends` en un límite vale también para interfaces. En Python, el límite suele ser un protocolo (`Comparable` no viene en la biblioteca estándar; se declara como en la práctica).

## Borrado de tipos en Java

El compilador de Java comprueba los parámetros de tipo y después los **borra**: en el código compilado, `Pila<String>` y `Pila<Integer>` son la misma clase `Pila`. Se diseñó así para que el código genérico (Java 5) funcionara con el anterior.

```java
new Pila<String>().getClass() == new Pila<Integer>().getClass()   // true
```

Consecuencias:

| No se puede | Por qué | Alternativa |
|---|---|---|
| `new T()` | En ejecución no se sabe qué es `T` | Recibir una fábrica (`Supplier<T>`) o un `Class<T>` |
| Saber en ejecución si una lista es `List<String>` | La información de tipo ya no está | Comprobar los elementos, o diseñar para no necesitarlo |
| Sobrecargar `f(List<String>)` y `f(List<Integer>)` | Tras borrar, las dos son `f(List)` | Nombres distintos |

## Y en Python

Python no borra nada porque **nunca comprueba** los parámetros de tipo al ejecutar: `type(Pila[str]())` y `type(Pila[int]())` son la misma clase. El resultado práctico es parecido: en ejecución no hay información de tipo de los elementos.

## Puntos clave

- Un límite restringe el parámetro de tipo: `<T extends Comparable<T>>` en Java, `[T: Comparable]` en Python.
- Con el límite, el código genérico puede usar los métodos del tipo límite (`compareTo`, `<`).
- Java borra los parámetros de tipo al compilar: `Pila<String>` y `Pila<Integer>` son la misma clase al ejecutar.
- Por el borrado no se puede hacer `new T()`, ni saber en ejecución el tipo de los elementos, ni sobrecargar por parámetro de tipo.
- Python no comprueba los parámetros de tipo al ejecutar: el efecto práctico es similar.

## Referencias

- Oracle, [Type Erasure](https://docs.oracle.com/javase/tutorial/java/generics/erasure.html) y [Bounded Type Parameters](https://docs.oracle.com/javase/tutorial/java/generics/bounded.html).
- PEP 695, [Type Parameter Syntax](https://peps.python.org/pep-0695/).
