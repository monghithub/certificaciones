# Funciones como objetos

## Objetivos de aprendizaje

- **4.6.1** Usar funciones como objetos: lambdas, interfaces funcionales y cierres.

## Funciones que se guardan y se pasan

En los dos lenguajes una función puede ser un **valor**: guardarse en una variable, pasarse a otra función o devolverse.

| | Java | Python |
|---|---|---|
| Función anónima | Lambda: `v -> v.region().equals("norte")` | `lambda v: v.region == "norte"` |
| Referencia a una existente | `Venta::importe`, `String::toUpperCase` | El nombre: `str.upper` |
| Qué es por dentro | Un objeto que implementa una **interfaz funcional** (una interfaz con un solo método abstracto: `Predicate`, `Function`, `Runnable`…) | Un objeto de tipo `function`, con atributos como `__name__` |
| Tipo para anotarla | `Function<String, String>`, `Predicate<Venta>` | `Callable[[str], str]` |

```java pestaña
Predicate<Venta> delNorte = v -> v.region().equals("norte");
Function<String, String> mayusculas = String::toUpperCase;
Function<String, String> conMarca = s -> "*" + s + "*";
mayusculas.andThen(conMarca).apply("oferta");   // "*OFERTA*"
```

```python pestaña
del_norte = lambda v: v.region == "norte"
def componer(*fs):
    return lambda x: reduce(lambda acc, f: f(acc), fs, x)
componer(str.upper, lambda s: f"*{s}*")("oferta")   # "*OFERTA*"
```

## Cierres

Una función creada dentro de otra **recuerda las variables** del entorno en que nació. Es un **cierre léxico** (*closure*):

```java pestaña
static IntUnaryOperator conIva(int porcentaje) {
    return importe -> importe + importe * porcentaje / 100;   // recuerda porcentaje
}
IntUnaryOperator iva21 = conIva(21);
```

```python pestaña
def con_iva(porcentaje: int) -> Callable[[int], int]:
    return lambda importe: importe + importe * porcentaje // 100   # recuerda porcentaje

iva21 = con_iva(21)
```

Dos trampas, comprobadas con Java 25 y Python 3.15:

- **Java solo captura variables efectivamente finales.** `int contador = 0; Runnable r = () -> contador++;` no compila: `local variables referenced from a lambda expression must be final or effectively final`.
- **Python captura la variable, no su valor.** `[lambda: i for i in range(3)]` da `[2, 2, 2]` al llamarlas: las tres ven la misma `i`, que acabó en 2. Se arregla fijando el valor como argumento por defecto: `lambda i=i: i` da `[0, 1, 2]`.

## La estrategia, otra vez

Una interfaz con un solo método (`Descuento`, `Suscriptor`) se puede sustituir por una función. Es la razón por la que, en Java y Python modernos, muchos patrones de comportamiento (estrategia, observador, fábrica sencilla) se escriben con lambdas en lugar de clases.

## Puntos clave

- Las funciones son valores: se guardan, se pasan, se devuelven y se componen.
- En Java, una lambda implementa una interfaz funcional; en Python, una función es un objeto con atributos.
- Un cierre recuerda las variables de su entorno.
- Java solo captura variables efectivamente finales; Python captura la variable, no su valor (`lambda i=i: i` para fijarlo).
- Las interfaces de un solo método se pueden sustituir por funciones.

## Referencias

- dev.java, [Lambda Expressions](https://dev.java/learn/language/fp/lambdas/).
- Oracle, [`java.util.function`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/package-summary.html) (Java 25).
- Documentación de Python, [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html).
