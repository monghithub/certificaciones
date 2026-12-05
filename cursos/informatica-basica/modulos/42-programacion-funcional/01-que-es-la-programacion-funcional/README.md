# Qué es la programación funcional

## Objetivos de aprendizaje

- **1.1** Distinguir una función pura de una función con efectos secundarios.
- **1.2** Usar la transparencia referencial para razonar sobre el código.
- **1.3** Tratar las funciones como valores en Java, TypeScript y Python.
- **1.4** Diferenciar la programación funcional como paradigma y como estilo, y explicar por qué interesa hoy.

## La idea en una frase

La **programación funcional** construye los programas combinando **funciones que reciben datos y devuelven datos nuevos**, sin cambiar nada fuera de ellas. La guía oficial de Python lo resume así: el problema se descompone en funciones que, idealmente, solo toman entradas y producen salidas, sin estado interno que altere el resultado para una misma entrada.

La programación imperativa, la que se aprende primero, describe **pasos que cambian el estado**: asignar una variable, añadir a una lista, escribir en un fichero. La funcional describe **transformaciones**: este dato entra, este otro sale. Las dos cosas acaban siendo necesarias en un programa real; la gracia está en separarlas (lección 6).

Este tema usa Java, TypeScript y Python, los lenguajes de la biblioteca. Los tres son **multiparadigma**: no obligan a programar de forma funcional, pero lo permiten.

## Funciones puras y efectos secundarios

Una **función pura** cumple dos condiciones:

1. Con los mismos argumentos devuelve **siempre el mismo resultado**: no depende de nada más que de ellos.
2. **No tiene efectos secundarios**: no cambia nada que se vea desde fuera (variables globales, argumentos, ficheros, red, consola).

Un **efecto secundario** es cualquier cambio observable fuera de la función, o cualquier lectura de algo que puede cambiar sin que la función lo sepa.

### Ejemplo: la misma suma, pura e impura

Java:

```java
static int total = 0;

static int anadir(int precio) {                  // impura: lee y cambia un estado de fuera
    total += precio;
    return total;
}

static int sumar(int acumulado, int precio) {    // pura: solo depende de sus argumentos
    return acumulado + precio;
}
```

```text
anadir(10) + " " + anadir(10)   →  10 20
sumar(0, 10) + " " + sumar(0, 10)  →  10 10
```

TypeScript:

```typescript
let total = 0;

function anadir(precio: number): number {   // impura
  total += precio;
  return total;
}

const sumar = (acumulado: number, precio: number): number => acumulado + precio; // pura
```

Python:

```python
total = 0


def anadir(precio: int) -> int:                  # impura: cambia un estado global
    global total
    total += precio
    return total


def sumar(acumulado: int, precio: int) -> int:   # pura
    return acumulado + precio
```

En los tres lenguajes, `anadir(10)` da 10 la primera vez y 20 la segunda: el resultado depende de **cuántas veces** se haya llamado antes. `sumar(0, 10)` da 10 siempre.

### Efectos que no se ven a primera vista

| Efecto | Ejemplo | Por qué rompe la pureza |
|---|---|---|
| Leer el reloj | `LocalDate.now()`, `Date.now()`, `date.today()` | Mañana la misma llamada da otra cosa |
| Números aleatorios | `Math.random()`, `random.random()` | Cada llamada da otra cosa |
| Entrada y salida | Leer un fichero, consultar una base de datos, `print` | Depende del mundo exterior o lo cambia |
| Mutar un argumento | `Collections.sort(lista)`, `array.sort()`, `lista.append(x)` | Quien llamó ve su lista cambiada |
| Lanzar una excepción | `throw`, `raise` | El resultado no es un valor; quien llama tiene que saberlo (lección 4) |

El caso de mutar un argumento es el más traicionero, porque la función parece inocente. En TypeScript, `sort` ordena **el propio array** y además lo devuelve; `toSorted` (ES2023) devuelve una copia ordenada y deja el original intacto:

```typescript
const precios = [30, 10, 20];
const ordenados = precios.toSorted((a, b) => a - b);
console.log(precios, ordenados);   // [ 30, 10, 20 ] [ 10, 20, 30 ]
precios.sort((a, b) => a - b);
console.log(precios);              // [ 10, 20, 30 ]: el original ha cambiado
```

En Java ocurre lo mismo con `Collections.sort(lista)` frente a `lista.stream().sorted().toList()`, y en Python con `lista.sort()` frente a `sorted(lista)`.

```mermaid
flowchart LR
    E["<b>Argumentos</b><br/>lo único que lee"]
    F["<b>Función pura</b><br/>mismo argumento, mismo resultado"]
    R["<b>Resultado</b><br/>un valor nuevo"]
    X["<b>Efectos</b><br/>reloj, E/S, globales, mutar"]
    E --> F --> R
    X -.->|no entran| F
    class E,R dato
    class F proceso
    class X aviso
    class F foco
```

```nodos
E:
  titulo: Argumentos
  texto: Todo lo que la función necesita llega como argumento. Si necesita la fecha de hoy, se la pasan; no la lee del reloj.
F:
  concepto: funcion-pura
R:
  titulo: Resultado
  texto: La función devuelve un valor nuevo en lugar de modificar algo que ya existía.
  seccion: 42-programacion-funcional/02-inmutabilidad-y-datos
X:
  concepto: efecto-secundario
  seccion: 42-programacion-funcional/06-en-la-practica#núcleo-funcional-cáscara-imperativa
```

### Cuándo buscar la pureza y cuándo no

| Situación | Opción |
|---|---|
| Cálculos, reglas de negocio, validaciones, transformaciones de datos | Función pura: se prueba con un `assert` y se reutiliza sin sorpresas |
| La lógica necesita la fecha, un número aleatorio o un dato de la base de datos | Pasarlo como argumento: la función sigue siendo pura y quien llama se encarga del efecto |
| Leer ficheros, guardar en la base de datos, enviar correos | Código con efectos, y aceptarlo: un programa sin efectos no hace nada útil. Se concentra en un borde del programa (lección 6) |
| Un algoritmo local muy eficiente que muta un array propio que nadie más ve | Mutación local: desde fuera la función sigue pareciendo pura |

## Transparencia referencial

Una expresión es **referencialmente transparente** si se puede **sustituir por su valor** sin que cambie el comportamiento del programa. Es la consecuencia práctica de la pureza: si `sumar(0, 10)` es pura, escribir `sumar(0, 10)` o escribir `10` es lo mismo.

Con la versión impura, la sustitución falla:

```python
print(anadir(10) + anadir(10))   # 30: la primera llamada da 10 y la segunda 20

total = 0
a = anadir(10)
print(a + a)                     # 20: se ha llamado una sola vez

print(sumar(0, 10) + sumar(0, 10))   # 20
s = sumar(0, 10)
print(s + s)                         # 20: con la pura, da igual
```

Extraer `anadir(10)` a una variable ha cambiado el resultado de 30 a 20. Con `sumar`, la refactorización es segura.

**Por qué importa:**

- **Razonar** sobre el código como en matemáticas: para entender `f(g(x))` basta con saber qué devuelve `g(x)`, sin rastrear quién más ha tocado qué.
- **Refactorizar** con confianza: extraer una variable, reordenar llamadas o eliminar una llamada repetida no cambia el resultado.
- **Cachear** (memoizar) el resultado: si la llamada siempre da lo mismo, se puede guardar. El tema **Algoritmos y estructuras de datos** lo aplica con `functools.cache` en la lección «Búsqueda, ordenación, recursión y grafos».

## Funciones como valores

En los tres lenguajes, una función se puede **guardar en una variable, pasar como argumento y devolver como resultado**, como un número o una cadena. Se dice que son **funciones de primera clase**. Una función que recibe o devuelve otras funciones es una **función de orden superior** (lección 3).

Java (desde Java 8, con *lambdas* e interfaces funcionales de `java.util.function`):

```java
static int aplicarDosVeces(Function<Integer, Integer> f, int x) {
    return f.apply(f.apply(x));
}

Function<Integer, Integer> doble = x -> x * 2;
aplicarDosVeces(doble, 3);   // 12
```

TypeScript:

```typescript
const aplicarDosVeces = (f: (x: number) => number, x: number): number => f(f(x));
const doble = (x: number) => x * 2;
aplicarDosVeces(doble, 3);   // 12
```

Python:

```python
def aplicar_dos_veces(f, x):
    return f(f(x))


doble = lambda x: x * 2
aplicar_dos_veces(doble, 3)             # 12
list(map(str.upper, ["ana", "luis"]))   # ['ANA', 'LUIS']: un método como argumento
```

La diferencia está en el tipo. TypeScript escribe el tipo de la función tal cual: `(x: number) => number`. Java no tiene tipos función: usa **interfaces funcionales** (interfaces con un solo método abstracto), como `Function<T, R>`, `Predicate<T>`, `Supplier<T>` o `BiFunction<T, U, R>`, y la *lambda* se convierte en una instancia de la interfaz. Por eso en Java se llama `f.apply(x)` y no `f(x)`. Python no exige tipos; si se anotan, se usa `Callable[[int], int]`.

## Paradigma o estilo

| | Lenguaje funcional | Estilo funcional en un lenguaje multiparadigma |
|---|---|---|
| Ejemplos | Haskell, Clojure, Erlang, Elixir, F#, OCaml | Java, TypeScript, Python, C#, Kotlin |
| Inmutabilidad | Por defecto | Hay que pedirla (`record`, `readonly`, `frozen=True`) |
| Efectos | Haskell los separa en el sistema de tipos | Se separan por disciplina y diseño |
| Recursión | Es la forma normal de iterar | Tiene límites: sin optimizar las llamadas de cola (lección 5) |

Como **paradigma**, la programación funcional es una forma completa de pensar el programa. Como **estilo**, es un conjunto de técnicas que se aplican donde compensa: funciones puras para la lógica, datos inmutables, composición de transformaciones. Este tema enseña el estilo; los lenguajes funcionales aparecen como contexto.

### De dónde viene y por qué interesa hoy

La idea es antigua. Su base teórica es el cálculo lambda de Alonzo Church, y Lisp ya la llevó a la práctica. Dos textos marcaron su defensa:

- John Backus, que dirigió el equipo que creó Fortran, dedicó su conferencia del Premio Turing de 1977 a criticar el estilo «de von Neumann» (asignar una palabra de memoria tras otra) y a proponer un estilo funcional con un álgebra de programas. Se publicó en *Communications of the ACM* en 1978 con el título *Can Programming Be Liberated from the von Neumann Style?*.
- John Hughes, en *Why Functional Programming Matters* (memorando de Chalmers de 1984, revisado en *The Computer Journal* en 1989), sostiene que la ventaja no está en lo que se prohíbe (asignaciones, efectos), sino en lo que se gana: las **funciones de orden superior** y la **evaluación perezosa** son un «pegamento» que permite dividir los programas en piezas pequeñas y combinarlas.

Hoy interesa por tres motivos prácticos:

1. **Concurrencia.** Los datos que no cambian se comparten entre hilos sin cerrojos: no hay condiciones de carrera sobre algo que nadie modifica. La documentación de los *streams* de Java advierte que los efectos secundarios en sus operaciones pueden romper los resultados en paralelo (lección 6 lo demuestra).
2. **Pruebas.** Una función pura se prueba llamándola y comparando el resultado: sin preparar una base de datos ni simular el reloj.
3. **Razonamiento.** Con transparencia referencial, cada trozo se entiende por separado. Es lo que permite refactorizar sin miedo.

## Puntos clave

- Una función pura devuelve lo mismo con los mismos argumentos y no tiene efectos secundarios.
- Leer el reloj, generar aleatorios, hacer E/S o mutar un argumento son efectos, aunque no lo parezcan.
- En lugar de leer la fecha o la base de datos, la lógica pura recibe esos datos como argumento.
- Transparencia referencial: una llamada se puede sustituir por su resultado; extraer una variable no cambia nada.
- Las funciones son valores: se guardan, se pasan y se devuelven. Java lo hace con interfaces funcionales.
- `toSorted`, `sorted()` y `stream().sorted()` ordenan sin mutar; `sort` muta el original.
- Java, TypeScript y Python son multiparadigma: el estilo funcional se aplica donde compensa, no en todo.
- Interesa por la concurrencia, las pruebas y el razonamiento sobre el código.

## Referencias

- Python, [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html) (consultado el 2026-12-05).
- Oracle, [java.util.function](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/package-summary.html) y [Lambda Expressions](https://docs.oracle.com/javase/tutorial/java/javaOO/lambdaexpressions.html).
- TypeScript, [More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html).
- MDN, [Array.prototype.toSorted()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted).
- John Backus, [Can Programming Be Liberated from the von Neumann Style?](https://softwarepreservation.computerhistory.org/FP/doc/Backus-Von_Neumann_Style-RJ2234-1978.pdf), informe de IBM de 1978 conservado por el Computer History Museum; versión final en *Communications of the ACM* 21(8), 1978.
- John Hughes, [Why Functional Programming Matters](https://www.cse.chalmers.se/~rjmh/Papers/whyfp.html).
- Oracle, [java.util.stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html), apartado *Side-effects*.
