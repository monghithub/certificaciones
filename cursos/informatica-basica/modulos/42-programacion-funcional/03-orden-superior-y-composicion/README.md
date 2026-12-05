# Funciones de orden superior y composición

## Objetivos de aprendizaje

- **3.1** Transformar colecciones con `map`, `filter` y `reduce` en Java, TypeScript y Python.
- **3.2** Explicar qué es un *closure* y evitar sus trampas en cada lenguaje.
- **3.3** Aplicar parcialmente y currificar funciones.
- **3.4** Componer funciones y construir *pipelines* legibles.

> | Herramienta | Qué hace | Idea en una línea |
> |---|---|---|
> | [`map`, `filter`, `reduce`](#map-filter-y-reduce) | Transforman colecciones | Se dice qué hacer con cada elemento; el recorrido lo pone la función |
> | [*Closure*](#closures) | Recuerda variables de donde se creó | Fabrica funciones configuradas |
> | [Aplicación parcial y *currying*](#aplicación-parcial-y-currying) | Fija argumentos | De una función general, otra concreta |
> | [Composición](#composición) | Encadena funciones | La salida de una es la entrada de la siguiente |

## map, filter y reduce

Una **función de orden superior** recibe o devuelve funciones. Las tres más usadas separan **el recorrido**, que es siempre igual, de **lo que se hace con cada elemento**, que cambia en cada caso:

| Operación | Recibe | Devuelve |
|---|---|---|
| `map(f)` | Una función de elemento a valor | Una secuencia del mismo tamaño con `f` aplicada a cada elemento |
| `filter(p)` | Un predicado (devuelve verdadero o falso) | Los elementos que cumplen `p` |
| `reduce(f, inicial)` | Una función de (acumulado, elemento) a acumulado | Un único valor |

El ejemplo de toda la lección: el total en céntimos de las líneas de un pedido que son libros.

```mermaid
flowchart LR
    L["<b>Líneas</b><br/>3 líneas del pedido"]
    F["<b>filter</b><br/>categoría = libros"]
    M["<b>map</b><br/>precio × cantidad"]
    R["<b>reduce</b><br/>suma desde 0"]
    T["<b>6490</b><br/>céntimos"]
    L --> F --> M --> R --> T
    class L,T dato
    class F,M,R proceso
    class R foco
```

```nodos
L:
  titulo: Líneas del pedido
  texto: Dune (19,90 € × 1), Lápiz (1,20 € × 10) y Hyperion (22,50 € × 2), en céntimos.
F:
  concepto: filter
M:
  concepto: map
R:
  concepto: reduce
T:
  titulo: Resultado
  texto: 1990 + 2 × 2250 = 6490 céntimos. Ninguna lista intermedia se ha modificado.
```

Java, con *Streams*:

```java
record Linea(String producto, String categoria, int centimos, int cantidad) {
    int subtotal() { return centimos * cantidad; }
}

static final List<Linea> LINEAS = List.of(
        new Linea("Dune", "libros", 1_990, 1),
        new Linea("Lápiz", "papeleria", 120, 10),
        new Linea("Hyperion", "libros", 2_250, 2));

int totalLibros = LINEAS.stream()
        .filter(l -> l.categoria().equals("libros"))
        .map(Linea::subtotal)
        .reduce(0, Integer::sum);           // 6490
```

TypeScript, con los métodos de los arrays:

```typescript
const totalLibros = LINEAS
  .filter((l) => l.categoria === "libros")
  .map((l) => l.centimos * l.cantidad)
  .reduce((acc, c) => acc + c, 0);         // 6490
```

Python, con una expresión generadora (la forma idiomática) o con las funciones:

```python
sum(l.subtotal for l in LINEAS if l.categoria == "libros")    # 6490

from functools import reduce
from operator import add

reduce(add, map(lambda l: l.subtotal, filter(lambda l: l.categoria == "libros", LINEAS)), 0)  # 6490
```

Las dos versiones de Python dan lo mismo. La guía oficial de Python muestra que `map` y `filter` se pueden escribir como comprensiones, y advierte de que muchos usos de `reduce` se leen mejor como un bucle `for` o con `sum` y una expresión generadora. En Python, el estilo funcional se escribe sobre todo con comprensiones.

**Detalles que importan:**

- **El valor inicial de `reduce`.** Con una lista vacía, `reduce` sin valor inicial falla: `TypeError: Reduce of empty array with no initial value` en JavaScript y `TypeError: reduce() of empty iterable with no initial value` en Python. En Java, `reduce(BinaryOperator)` sin identidad devuelve un `Optional` vacío. Con valor inicial, devuelve ese valor.
- **La identidad y la asociatividad.** La documentación de Java exige que el valor inicial sea un **elemento neutro** de la operación (0 para la suma, 1 para el producto) y que la operación sea **asociativa**: así el *stream* puede repartir el trabajo en paralelo y juntar los trozos. Restar no es asociativa: con los números del 1 al 4, `reduce(0, (a, b) -> a - b)` da −10 en un *stream* secuencial y, en una prueba con JDK 25, 0 en uno paralelo.
- **Antes de `reduce`, mira si ya existe.** `sum`, `max`, `count`, `Collectors.groupingBy`, `Object.groupBy` o `itertools` resuelven los casos frecuentes con un nombre que dice lo que hacen.

### Cuándo usarlos y cuándo no

| Situación | Opción |
|---|---|
| Transformar o filtrar una colección y obtener otra | `map` y `filter`, o una comprensión en Python |
| Sumar, contar, agrupar | La función específica (`sum`, `Collectors.groupingBy`), y `reduce` si no existe |
| Recorrido con varias salidas, `break` temprano complejo o estado entre iteraciones | Un bucle `for` con buenos nombres: se lee mejor que un `reduce` con un acumulador de cinco campos |
| Efectos por elemento (guardar, enviar) | Un bucle `for` o `forEach` al final, no dentro de `map` (lección 6) |

## Closures

Un ***closure*** es una función que **recuerda las variables del ámbito donde se creó**, y puede usarlas cuando ese ámbito ya ha terminado. Sirve para **fabricar funciones**:

```java
static Function<Integer, Integer> conDescuento(int porcentaje) {
    return c -> c * (100 - porcentaje) / 100;     // recuerda porcentaje
}

Function<Integer, Integer> rebajas = conDescuento(20);
rebajas.apply(1_000);   // 800
```

```python
def con_descuento(porcentaje: int):
    def aplicar(centimos: int) -> int:
        return centimos * (100 - porcentaje) // 100
    return aplicar


rebajas = con_descuento(20)
rebajas(1_000)   # 800
```

En TypeScript, el *closure* también puede guardar **estado privado**:

```typescript
function contador() {
  let n = 0;
  return () => ++n;      // cada llamada ve el mismo n
}
const siguiente = contador();
console.log(siguiente(), siguiente(), contador()());   // 1 2 1
```

Cada llamada a `contador()` crea un `n` nuevo; `siguiente` comparte el suyo entre llamadas. Ojo: ese *closure* **no es puro**, porque su resultado depende de cuántas veces se haya llamado. Los *closures* que solo **leen** valores que no cambian (como `porcentaje`) sí lo son.

### Una trampa por lenguaje

| Lenguaje | Trampa | Qué pasa |
|---|---|---|
| Java | Usar en una *lambda* una variable local que se reasigna | No compila: `local variables referenced from a lambda expression must be final or effectively final` |
| Python | Crear *lambdas* en un bucle que usan la variable del bucle | Todas ven el **último** valor, porque Python busca la variable al llamar, no al crear (enlace tardío) |
| JavaScript | Crear funciones en un bucle con `var` | Todas ven el último valor, porque `var` crea una sola variable para todo el bucle; `let` crea una por vuelta |

```python
funciones = [lambda x: x * i for i in range(3)]
print([f(10) for f in funciones])          # [20, 20, 20]
funciones = [lambda x, i=i: x * i for i in range(3)]
print([f(10) for f in funciones])          # [0, 10, 20]: el valor por defecto se fija al crear la lambda
```

```typescript
const fs: Array<() => number> = [];
for (var i = 0; i < 3; i++) fs.push(() => i);
const gs: Array<() => number> = [];
for (let j = 0; j < 3; j++) gs.push(() => j);
console.log(fs.map((f) => f()), gs.map((g) => g()));   // [ 3, 3, 3 ] [ 0, 1, 2 ]
```

La regla de Java, que parece una molestia, evita justo esta clase de errores: una *lambda* solo puede capturar variables que no cambian.

## Aplicación parcial y currying

La **aplicación parcial** fija algunos argumentos de una función y devuelve otra que espera el resto. En Python, `functools.partial`:

```python
from functools import partial


def precio_final(centimos: int, iva: int) -> int:
    return centimos * (100 + iva) // 100


con_iva_general = partial(precio_final, iva=21)
con_iva_general(1_000)   # 1210
```

El ***currying*** transforma una función de varios argumentos en una **cadena de funciones de un argumento**: `f(a, b)` pasa a ser `f(a)(b)`. Toma el nombre del lógico Haskell Curry. En TypeScript se escribe con flechas encadenadas, y aplicar parcialmente es llamar con el primer argumento:

```typescript
const conIva = (iva: number) => (centimos: number) => Math.round(centimos * (100 + iva) / 100);
const conIvaGeneral = conIva(21);
conIvaGeneral(1000);   // 1210
```

En Java se puede, pero el tipo se vuelve difícil de leer:

```java
Function<Integer, Function<Integer, Integer>> sumar = a -> b -> a + b;
Function<Integer, Integer> sumar5 = sumar.apply(5);
sumar5.apply(3);   // 8
```

| Situación | Opción |
|---|---|
| Pasar a `map` o `sorted` una función general con un argumento fijo | Aplicación parcial (`partial`, una *lambda* o un *closure*) |
| Fabricar familias de funciones en TypeScript | *Currying* con flechas |
| Java con dos o más argumentos | `BiFunction` o un método normal; el *currying* con `Function<A, Function<B, C>>` complica la lectura |
| La función parcial tiene un significado propio en el negocio | Una función con nombre (`def precio_con_iva_general`): se lee y se busca mejor |

## Composición

**Componer** es crear una función nueva encadenando otras: la salida de una es la entrada de la siguiente. El **orden importa** cuando las operaciones no conmutan. Con un descuento fijo de 100 céntimos y el IVA del 21 %:

```java
Function<Integer, Integer> masIva = c -> c * 121 / 100;
Function<Integer, Integer> menos100 = c -> c - 100;

menos100.andThen(masIva).apply(1_000);    // 1089: primero resta, luego IVA
menos100.compose(masIva).apply(1_000);    // 1110: primero IVA, luego resta
```

`f.andThen(g)` aplica `f` y **después** `g`; `f.compose(g)` aplica `g` **antes** que `f`, como la notación matemática f ∘ g. Ninguno de los otros dos lenguajes trae una función de composición; se escribe en una línea con `reduce`:

```typescript
const pipe = <T>(...fs: Array<(x: T) => T>) => (x: T): T => fs.reduce((acc, f) => f(acc), x);
pipe(menos100, conIvaGeneral)(1000);   // 1089
pipe(conIvaGeneral, menos100)(1000);   // 1110
```

```python
def componer(*funciones):
    """componer(f, g, h)(x) == h(g(f(x))): se aplican de izquierda a derecha."""
    return lambda x: reduce(lambda acc, f: f(acc), funciones, x)


componer(menos100, con_iva_general)(1_000)   # 1089
```

Un ***pipeline*** es una composición aplicada a datos: `filter`, luego `map`, luego `reduce`. Se lee de arriba abajo, en el orden en que ocurre, y cada paso se puede probar por separado. Para que siga siendo legible:

- **Un paso por línea**, con funciones de nombre claro: `.map(Linea::subtotal)` se lee mejor que `.map(l -> l.centimos() * l.cantidad())`.
- **Extraer** a una función con nombre la *lambda* que no cabe en una línea.
- **No esconder efectos** en medio (un `peek` que guarda, un `map` que envía): el *pipeline* debe ser una transformación.

## Puntos clave

- `map` transforma cada elemento, `filter` se queda con los que cumplen un predicado y `reduce` los combina en un valor.
- `reduce` necesita un valor inicial para las colecciones vacías; en paralelo, además, una operación asociativa y un elemento neutro.
- En Python, las comprensiones y `sum` son la forma idiomática; `map` y `filter` con `lambda`, menos.
- Un *closure* recuerda las variables de donde se creó: fabrica funciones configuradas.
- Trampas: en Java solo se capturan variables efectivamente finales; en Python, el enlace tardío; en JavaScript, `var` en los bucles.
- La aplicación parcial fija argumentos; el *currying* convierte `f(a, b)` en `f(a)(b)`.
- `f.andThen(g)` aplica `f` y luego `g`; `f.compose(g)`, al revés.
- Un *pipeline* legible tiene un paso por línea, funciones con nombre y ningún efecto escondido.

## Referencias

- Oracle, [java.util.stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html), apartados *Reduction operations* y *Side-effects* (consultado el 2026-12-05).
- Oracle, [Function](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Function.html): `andThen` y `compose`.
- Oracle, [Lambda Expressions](https://docs.oracle.com/javase/tutorial/java/javaOO/lambdaexpressions.html), apartado *Accessing Local Variables of the Enclosing Scope*.
- MDN, [Array.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce) y [Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures).
- Python, [functools](https://docs.python.org/3/library/functools.html) y [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html).
- TypeScript, [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html).
