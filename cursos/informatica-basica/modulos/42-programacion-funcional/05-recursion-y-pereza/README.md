# Recursión y evaluación perezosa

## Objetivos de aprendizaje

- **5.1** Escribir funciones recursivas sobre datos y explicar su coste en la pila.
- **5.2** Explicar la recursión de cola, por qué la JVM, CPython y V8 no la optimizan y qué usar en su lugar.
- **5.3** Expresar recorridos como plegados y distinguir el plegado por la izquierda del plegado por la derecha.
- **5.4** Usar la evaluación perezosa con *streams* de Java, generadores de Python e iteradores de JavaScript.

## Recursión

En los lenguajes funcionales, la forma normal de recorrer datos es la **recursión**: una función resuelve el caso más pequeño (el caso base) y, para el resto, se llama a sí misma con un problema menor. No necesita variables que cambien:

```python
def suma(xs: list[int]) -> int:
    return 0 if not xs else xs[0] + suma(xs[1:])


suma([1, 2, 3, 4])   # 10
```

La definición se parece a la de los datos: una lista es vacía, o un primer elemento seguido de otra lista. El tema **Algoritmos y estructuras de datos** explica la recursión desde cero y la memoización en la lección «Búsqueda, ordenación, recursión y grafos»; aquí interesa su **coste**.

Cada llamada que aún no ha terminado ocupa un **marco en la pila** de llamadas: sus variables y el punto al que debe volver. `suma` de una lista de un millón de elementos necesita un millón de marcos a la vez, porque cada llamada espera a la siguiente para hacer su suma. La pila tiene un tamaño limitado y, al superarlo, el programa falla con un **desbordamiento de pila**.

## Recursión de cola

Una llamada es **de cola** si es **lo último** que hace la función: cuando vuelve, no queda nada pendiente. Para conseguirlo se pasa un **acumulador**:

```java
static long sumarHasta(long n, long acumulado) {      // recursión de cola
    if (n == 0) return acumulado;
    return sumarHasta(n - 1, acumulado + n);
}
```

Como no queda trabajo pendiente, un compilador podría **reutilizar el marco** en lugar de apilar otro, y la recursión gastaría tan poca memoria como un bucle. Kotlin lo hace si se marca la función con `tailrec`, y la especificación de ECMAScript 2015 lo exige (*proper tail calls*). Pero **ni la JVM, ni CPython, ni V8 lo hacen**:

| Entorno | Qué pasa con `sumarHasta(1_000_000, 0)` | Por qué |
|---|---|---|
| Java (JDK 25) | `StackOverflowError` | HotSpot no elimina las llamadas de cola. En dos ejecuciones con la pila por defecto, una recursión simple llegó a 22 112 y a 27 734 niveles: depende de la pila y del compilador JIT |
| Python (3.14 y 3.15) | `RecursionError: maximum recursion depth exceeded` | El límite por defecto es 1000 niveles (`sys.getrecursionlimit()`). Guido van Rossum explicó en 2009 por qué no la añade: borraría marcos de las trazas de error y la gente escribiría código que solo funcionaría en algunos intérpretes |
| Node (22 y 26, motor V8) | `RangeError: Maximum call stack size exceeded` | V8 llegó a implementarla y la retiró; el equipo explicó que perder los marcos dificulta la depuración. Safari (JavaScriptCore) sí la implementa |

Con 10 000, la versión de Java funciona (`50005000`); con un millón, no. En Python, `sumar_hasta(900)` funciona y `sumar_hasta(5_000)` falla.

**Qué hacer en su lugar** en estos lenguajes:

| Situación | Opción |
|---|---|
| Recorrer una secuencia (sumar, contar, buscar) | Un bucle, `reduce`, `sum` o un *stream*: la recursión no aporta nada |
| Estructuras recursivas de profundidad pequeña y conocida (un árbol de categorías, un JSON, un AST) | Recursión: el código es más claro que con una pila explícita |
| Estructuras que pueden ser muy profundas (una lista enlazada larga, un grafo) | Bucle con una pila o una cola explícita (el recorrido en anchura del tema **Algoritmos y estructuras de datos**) |
| Subir el límite (`sys.setrecursionlimit`, `-Xss`) | Último recurso: la documentación de Python avisa de que un límite demasiado alto puede hacer que el intérprete se cierre |

La versión de Java con bucle es la misma idea que la recursión de cola, con el acumulador como variable local:

```java
static long sumarHastaBucle(long n) {
    long acumulado = 0;
    while (n > 0) { acumulado += n; n--; }
    return acumulado;                       // 500000500000 con n = 1_000_000
}
```

La función sigue siendo **pura**: las variables que cambian son locales y nadie las ve desde fuera.

## Plegados

`reduce` es un caso de **plegado** (*fold*): recorrer una secuencia combinando cada elemento con un acumulador. Casi todos los recorridos son plegados: `sum` es un plegado con `+` y 0, `max` uno con `max`, e incluso `map` y `filter` se pueden escribir como plegados que van construyendo una lista.

El orden de agrupación importa si la operación **no es asociativa**:

| Plegado | Agrupa | `[1, 2, 3, 4]` con resta y 0 | En cada lenguaje |
|---|---|---|---|
| Por la izquierda | ((((0 − 1) − 2) − 3) − 4) | −10 | `reduce` en Java, TypeScript y Python |
| Por la derecha | 1 − (2 − (3 − (4 − 0))) | −2 | `reduceRight` en TypeScript; en Python, `reduce` sobre `reversed` con los argumentos al revés |

```python
reduce(lambda acc, x: acc - x, [1, 2, 3, 4], 0)            # -10
reduce(lambda acc, x: x - acc, reversed([1, 2, 3, 4]), 0)  # -2
```

```typescript
[1, 2, 3, 4].reduceRight((acc, x) => x - acc, 0);   // -2
```

Con una operación asociativa, como la suma, los dos dan lo mismo, y por eso Java puede repartir un `reduce` en paralelo (lección 3).

## Evaluación perezosa

La **evaluación perezosa** calcula un valor **solo cuando se necesita** y **solo hasta donde se necesita**. John Hughes la señala, junto con las funciones de orden superior, como el pegamento que permite separar un programa en piezas: una pieza **genera** posibles valores, quizá infinitos, y otra **elige** cuántos usar.

### Streams de Java

La documentación de Java lo dice explícitamente: las operaciones intermedias (`filter`, `map`) son **siempre perezosas**. No hacen nada hasta que una operación terminal (`toList`, `reduce`, `findFirst`) pide los elementos, y entonces los procesan **de uno en uno**, pasando cada elemento por todo el *pipeline*:

```java
Optional<Integer> primero = Stream.of(1, 2, 3, 4, 5)
        .peek(n -> System.out.println("filtro " + n))
        .filter(n -> n % 2 == 0)
        .peek(n -> System.out.println("map " + n))
        .map(n -> n * 10)
        .findFirst();
System.out.println(primero.get());
```

```text
filtro 1
filtro 2
map 2
20
```

```mermaid
sequenceDiagram
    participant T as findFirst
    participant M as map
    participant F as filter
    participant S as Fuente
    T->>M: pide un elemento
    M->>F: pide un elemento
    F->>S: pide
    S-->>F: 1
    Note over F: impar, lo descarta
    F->>S: pide
    S-->>F: 2
    F-->>M: 2
    M-->>T: 20
    Note over T,S: findFirst ya tiene su resultado, así que 3, 4 y 5 no se procesan
```

```nodos
T:
  titulo: Operación terminal
  texto: findFirst dispara el cálculo y pide elementos hasta tener uno. Sin operación terminal no se ejecuta nada.
M:
  concepto: map
F:
  concepto: filter
S:
  concepto: stream
```

Consecuencias prácticas:

- **Sin operación terminal no pasa nada**: `Stream.of(1, 2, 3).peek(System.out::println)` no imprime.
- **Secuencias infinitas**: `Stream.iterate(1, n -> n * 2).limit(8).toList()` da `[1, 2, 4, 8, 16, 32, 64, 128]`; sin el `limit`, `toList` no acabaría nunca.
- **Un *stream* se consume una vez**: usarlo de nuevo lanza `IllegalStateException: stream has already been operated upon or closed`.

### Generadores de Python

Una función con `yield` es un **generador** (PEP 255, Python 2.2): al llamarla no ejecuta nada, devuelve un iterador que avanza hasta el siguiente `yield` cada vez que se le pide un valor. Las **expresiones generadoras** (`(n * n for n in xs)`, PEP 289) hacen lo mismo en una línea, y `itertools` aporta piezas perezosas para combinarlos:

```python
from itertools import count, islice, takewhile


def pares():
    for n in count(0, 2):          # infinito
        print("genero", n)
        yield n


print(list(islice(pares(), 3)))
# genero 0
# genero 2
# genero 4
# [0, 2, 4]

print(list(takewhile(lambda n: n < 50, (2 ** k for k in count()))))   # [1, 2, 4, 8, 16, 32]
```

Igual que un *stream*, **un generador se agota**, pero sin avisar:

```python
cuadrados = (n * n for n in range(5))
print(sum(cuadrados), sum(cuadrados))   # 30 0
```

La segunda suma recorre un generador ya vacío y da 0. Si hace falta recorrer los datos varias veces, se materializan en una lista o una tupla.

### Generadores e iteradores en JavaScript y TypeScript

`function*` define un generador, y los **ayudantes de iteradores** (*Iterator helpers*, ECMAScript 2025: `map`, `filter`, `take`, `drop`, `flatMap`, `toArray`…) permiten encadenarlos de forma perezosa, como un *stream*:

```typescript
function* naturales() {
  let n = 0;
  while (true) {
    console.log("genero", n);
    yield n++;
  }
}

console.log(naturales().filter((n) => n % 2 === 0).map((n) => n * 10).take(2).toArray());
// genero 0, genero 1, genero 2, y luego [ 0, 20 ]
```

Comprobado con Node 22 y Node 26 y TypeScript 7.0 (con `lib` `esnext`). Los métodos de los **arrays** (`array.map`, `array.filter`) **no son perezosos**: cada uno crea un array completo antes de pasar al siguiente.

### Cuándo compensa

| Situación | Opción |
|---|---|
| Solo se necesita el principio (el primero que cumple, los diez primeros) | Perezoso: `findFirst`, `islice`, `take` |
| Datos que no caben en memoria (un fichero grande línea a línea) | Generador o `Files.lines`: se procesan de uno en uno |
| Secuencias infinitas o calculadas bajo demanda | `Stream.iterate`, `itertools.count`, `function*` |
| Hay que recorrer los datos varias veces o depurar paso a paso | Materializar en una lista: un *stream* o un generador se consume una vez |
| Efectos dentro del *pipeline* (imprimir, guardar) | Evitarlos: con pereza, cuándo y cuántas veces ocurren depende de la operación terminal |

## Puntos clave

- La recursión es la forma natural de recorrer datos recursivos, pero cada llamada pendiente ocupa un marco de pila.
- En la recursión de cola no queda trabajo después de la llamada; Kotlin (`tailrec`) la convierte en un bucle.
- La JVM, CPython y V8 no optimizan las llamadas de cola: con profundidades grandes dan `StackOverflowError`, `RecursionError` o `RangeError`.
- En estos lenguajes, para recorrer secuencias se usan bucles, `reduce` o *streams*; la recursión, para estructuras poco profundas.
- `reduce` es un plegado por la izquierda; con operaciones no asociativas, izquierda y derecha dan resultados distintos.
- Las operaciones intermedias de los *streams* son perezosas y procesan los elementos de uno en uno; sin operación terminal no se ejecutan.
- Los generadores de Python y JavaScript son perezosos y se agotan; los métodos de los arrays no son perezosos.

## Referencias

- Guido van Rossum, [Tail Recursion Elimination](https://gvanrossum.github.io/neopythonic/tail-recursion-elimination.html), 22 de abril de 2009 (consultado el 2026-12-05).
- Python, [sys.getrecursionlimit y sys.setrecursionlimit](https://docs.python.org/3/library/sys.html), [itertools](https://docs.python.org/3/library/itertools.html), [PEP 255: Simple Generators](https://peps.python.org/pep-0255/) y [PEP 289: Generator Expressions](https://peps.python.org/pep-0289/).
- Oracle, [java.util.stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html), apartado *Stream operations and pipelines*, y [StackOverflowError](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StackOverflowError.html).
- Kotlin, [Functions: tail recursive functions](https://kotlinlang.org/docs/functions.html).
- V8, [ES2015, ES2016, and beyond](https://v8.dev/blog/modern-javascript), apartado sobre *proper tail calls*; WebKit, [ECMAScript 6 Proper Tail Calls in WebKit](https://webkit.org/blog/6240/ecmascript-6-proper-tail-calls-in-webkit/).
- MDN, [Iterator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator) y [function*](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*).
- John Hughes, [Why Functional Programming Matters](https://www.cse.chalmers.se/~rjmh/Papers/whyfp.html), apartado sobre la evaluación perezosa.
