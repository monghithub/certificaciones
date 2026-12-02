# Varianza

## Objetivos de aprendizaje

- **4.1.2** Explicar la varianza (covarianza, contravarianza e invarianza) en Java y Python.

## La pregunta

Si `Perro` es subtipo de `Animal`, ¿es una lista de perros una lista de animales? Depende de qué se haga con ella:

- **Para leer**, sí: todo lo que saques será un animal.
- **Para escribir**, no: alguien podría meter un gato en tu lista de perros.

| Varianza | Relación | Seguro para |
|---|---|---|
| **Covariante** | `G<Perro>` es subtipo de `G<Animal>` | Leer (productores) |
| **Contravariante** | `G<Animal>` es subtipo de `G<Perro>` | Escribir (consumidores) |
| **Invariante** | Ninguna de las dos | Leer y escribir |

## Java: invariante con comodines

Los genéricos de Java son **invariantes**: `List<Perro>` no es `List<Animal>`. El compilador lo rechaza:

```text
error: incompatible types: List<Perro> cannot be converted to List<Animal>
```

Los **comodines** dan la varianza donde se necesita:

```java
static double sumar(List<? extends Number> numeros) { ... }   // covariante: solo lee
static void anadirUnoDosTres(List<? super Integer> destino) { ... }   // contravariante: escribe Integer

sumar(List.of(1, 2, 3));         // List<Integer> vale como List<? extends Number>
anadirUnoDosTres(new ArrayList<Number>());   // List<Number> vale como List<? super Integer>
```

Regla mnemotécnica (de la guía de comodines de Oracle): **«extends» para lo que produce datos, «super» para lo que los consume**.

Los **arrays** de Java, en cambio, son covariantes, y por eso fallan al ejecutar: `Animal[] a = new Perro[1]; a[0] = new Gato();` compila y lanza `ArrayStoreException: Gato`. Comprobado en Java 25.

## Python: depende del tipo

Python no comprueba nada al ejecutar, pero los verificadores sí. Los tipos de la biblioteca declaran su varianza:

| Tipo | Varianza | Por qué |
|---|---|---|
| `list[T]` | Invariante | Se puede leer y escribir |
| `Sequence[T]`, `tuple[T, ...]`, `frozenset[T]` | Covariante | Solo lectura |
| `Callable[[T], R]` | Contravariante en `T`, covariante en `R` | Recibe `T`, devuelve `R` |

`mypy` 2.4.1 lo explica al pasar una `list[Perro]` donde se pide `list[Animal]`:

```text
error: Argument 1 to "modificar" has incompatible type "list[Perro]"; expected "list[Animal]"  [arg-type]
note: "list" is invariant -- see https://mypy.readthedocs.io/en/stable/common_issues.html#variance
note: Consider using "Sequence" instead, which is covariant
```

Con la sintaxis de Python 3.12 (`class Caja[T]`), el verificador **deduce** la varianza de cómo se usa `T`; con `TypeVar` se declara (`covariant=True`, `contravariant=True`).

## Puntos clave

- Covariante: sirve para leer; contravariante: para escribir; invariante: para las dos cosas.
- Los genéricos de Java son invariantes; `? extends T` da covarianza y `? super T` contravarianza.
- Productor, `extends`; consumidor, `super`.
- Los arrays de Java son covariantes y por eso pueden lanzar `ArrayStoreException`.
- En Python, `list` es invariante, `Sequence` covariante y `Callable` contravariante en sus argumentos.

## Referencias

- Oracle, [Generics, Inheritance, and Subtypes](https://docs.oracle.com/javase/tutorial/java/generics/inheritance.html), [Wildcards](https://docs.oracle.com/javase/tutorial/java/generics/wildcards.html) y [Guidelines for Wildcard Use](https://docs.oracle.com/javase/tutorial/java/generics/wildcardGuidelines.html).
- Documentación de Python, [`typing.TypeVar`](https://docs.python.org/3/library/typing.html#typing.TypeVar) (varianza) y PEP 695.
