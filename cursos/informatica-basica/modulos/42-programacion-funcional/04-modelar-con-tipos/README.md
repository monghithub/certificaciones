# Modelar con tipos

## Objetivos de aprendizaje

- **4.1** Explicar los tipos de datos algebraicos: tipos producto y tipos suma.
- **4.2** Modelar un conjunto cerrado de casos y comprobar la exhaustividad en Java, TypeScript y Python.
- **4.3** Representar la ausencia de un valor con `Optional` o con uniones con `null`, `undefined` o `None`.
- **4.4** Tratar los errores como valores con un tipo `Result` y encadenar pasos que pueden fallar.

## Productos y sumas

En programación funcional, los datos se modelan con **tipos de datos algebraicos**, que se construyen con dos operaciones:

| | Tipo producto | Tipo suma |
|---|---|---|
| Significa | «A **y** B a la vez» | «A **o** B, uno de los dos» |
| Java | `record` | `sealed interface` con varios `record` |
| TypeScript | Objeto o tupla | Unión discriminada |
| Python | `dataclass`, tupla | Unión de clases: `Circulo \| Rectangulo` |
| Valores posibles | Se **multiplican**: dos `boolean` dan 2 × 2 = 4 | Se **suman**: los de cada caso |

La sintaxis ya está explicada en otros temas: records y clases selladas en **Java moderno** (lecciones «Records y clases selladas» y «Coincidencia de patrones»), uniones discriminadas en **TypeScript** («Uniones y estrechamiento») y dataclasses con `match` en **Python para backend** («Lenguaje y tipos»). Aquí interesa **para qué** sirven.

### Hacer imposibles los estados inválidos

Un pedido modelado solo con un producto:

```java
record Pedido(boolean pagado, LocalDate enviadoEl, String motivoCancelacion) {}
```

admite combinaciones sin sentido: enviado sin pagar, cancelado y enviado a la vez. Cada función que lo use tiene que comprobarlas. Con un tipo suma, **cada estado lleva solo sus datos**:

```java
sealed interface Pedido permits Pendiente, Pagado, Enviado, Cancelado {}
record Pendiente() implements Pedido {}
record Pagado(LocalDate el) implements Pedido {}
record Enviado(LocalDate pagadoEl, LocalDate enviadoEl) implements Pedido {}
record Cancelado(String motivo) implements Pedido {}
```

Un pedido cancelado no tiene fecha de envío porque **el tipo no tiene dónde ponerla**. La idea se suele resumir como «hacer irrepresentables los estados ilegales»: lo que el tipo no permite, no hay que validarlo.

### Exhaustividad: el compilador como lista de comprobación

Como el tipo suma es **cerrado**, el compilador sabe cuáles son todos los casos y puede avisar si un `switch` o un `match` se olvida de alguno. La misma función en los tres lenguajes:

```java
sealed interface Forma permits Circulo, Rectangulo {}
record Circulo(double radio) implements Forma {}
record Rectangulo(double ancho, double alto) implements Forma {}

static double area(Forma f) {
    return switch (f) {
        case Circulo(var r) -> Math.PI * r * r;
        case Rectangulo(var an, var al) -> an * al;
    };   // sin default: si se añade Triangulo, no compila
}
```

```typescript
type Forma =
  | { tipo: "circulo"; radio: number }
  | { tipo: "rectangulo"; ancho: number; alto: number };

function area(f: Forma): number {
  switch (f.tipo) {
    case "circulo": return Math.PI * f.radio ** 2;
    case "rectangulo": return f.ancho * f.alto;
    default: { const imposible: never = f; return imposible; }   // falla al compilar si falta un caso
  }
}
```

```python
type Forma = Circulo | Rectangulo


def area(f: Forma) -> float:
    match f:
        case Circulo(radio=r):
            return math.pi * r * r
        case Rectangulo(ancho=an, alto=al):
            return an * al
        case _:
            assert_never(f)   # typing, Python 3.11+
```

Python no comprueba nada al ejecutar: la comprobación la hace un **verificador de tipos** como mypy. Al añadir `Triangulo` a la unión sin tratarlo, mypy 2.4 responde:

```text
error: Argument 1 to "assert_never" has incompatible type "Triangulo"; expected "Never"  [arg-type]
```

| Situación | Opción |
|---|---|
| Casos fijos que conoce el equipo (estados de un pedido, tipos de pago) y operaciones que se añaden a menudo | Tipo suma con `switch` exhaustivo |
| Casos que añaden otros equipos o *plugins* sin tocar el código central | Interfaz abierta con polimorfismo (cada caso implementa sus métodos), el enfoque orientado a objetos |
| Un `switch` sobre un tipo suma con `default` | Quitar el `default`: con él, un caso nuevo cae ahí sin avisar |

## Ausencia de valor: Optional y uniones con null

Devolver `null` cuando no hay resultado obliga a quien llama a acordarse de comprobarlo, y el tipo no lo avisa. La alternativa funcional es un tipo que **dice en la firma** que el valor puede faltar.

**Java**: `Optional<T>`, desde Java 8. Sus métodos de orden superior permiten encadenar pasos sin un solo `if`:

```java
record Direccion(String ciudad) {}
record Cliente(String nombre, Direccion direccion) {}   // direccion puede ser null

static Optional<Cliente> buscar(String id) { return Optional.ofNullable(CLIENTES.get(id)); }

String ciudad = buscar(id)
        .map(Cliente::direccion)          // si da null, queda vacío
        .map(Direccion::ciudad)
        .orElse("desconocida");
// ana → Toledo, luis (sin dirección) → desconocida, eva (no existe) → desconocida
```

`map` aplica la función si hay valor y, si la función devuelve `null`, el resultado es un `Optional` vacío. `flatMap` se usa cuando la función **ya devuelve** un `Optional`, para no acabar con un `Optional<Optional<T>>`.

La documentación de Java dice para qué está pensado: **sobre todo como tipo de retorno**, cuando hay que representar «sin resultado» y `null` probablemente causaría errores; y una variable de tipo `Optional` no debe ser nunca `null`. Como campo, parámetro o elemento de una colección, complica sin aportar.

**TypeScript y Python** no necesitan un contenedor: la ausencia se escribe en el tipo con una unión, y el compilador o el verificador obliga a tratarla.

```typescript
type Cliente = { nombre: string; direccion?: { ciudad: string } };
clientes.get(id)?.direccion?.ciudad ?? "desconocida";
```

```python
ciudad: str | None = CIUDADES.get("luis")
ciudad or "desconocida"
```

Con `strict` en TypeScript, o con mypy en Python, usar `ciudad.upper()` sin comprobar antes que no es `None` da error al compilar o al verificar.

## Errores como valores: Result

Una excepción no aparece en la firma de la función (salvo las comprobadas de Java) y salta por encima del código que la llama. Para los **errores esperados**, como una entrada mal escrita, la alternativa es devolverlos: un tipo suma con un caso de éxito y uno de fallo. Se suele llamar `Result` o `Either`; aquí, `Resultado`.

El tema **Código limpio y refactorización** explica cuándo elegir `Result` o excepciones. Esta lección se centra en **encadenar** pasos que pueden fallar sin anidar comprobaciones.

```java
sealed interface Resultado<T> permits Ok, Fallo {
    default <R> Resultado<R> map(Function<T, R> f) {
        return switch (this) {
            case Ok<T>(var valor) -> new Ok<>(f.apply(valor));
            case Fallo<T>(var motivo) -> new Fallo<>(motivo);
        };
    }
    default <R> Resultado<R> flatMap(Function<T, Resultado<R>> f) {
        return switch (this) {
            case Ok<T>(var valor) -> f.apply(valor);
            case Fallo<T>(var motivo) -> new Fallo<>(motivo);
        };
    }
}
record Ok<T>(T valor) implements Resultado<T> {}
record Fallo<T>(String motivo) implements Resultado<T> {}

static Resultado<Integer> leerEntero(String texto) {
    try {
        return new Ok<>(Integer.parseInt(texto.strip()));
    } catch (NumberFormatException e) {
        return new Fallo<>("«" + texto + "» no es un número");
    }
}

static Resultado<Integer> validarEdad(int edad) {
    return edad >= 0 && edad < 150 ? new Ok<>(edad) : new Fallo<>("edad fuera de rango: " + edad);
}

leerEntero(entrada).flatMap(L4::validarEdad)
```

```text
"42"   →  edad válida: 42
" 7 "  →  edad válida: 7
"abc"  →  error: «abc» no es un número
"200"  →  error: edad fuera de rango: 200
leerEntero("20").map(e -> e + 1)  →  Ok[valor=21]
```

```mermaid
flowchart LR
    T["<b>Texto</b><br/>la entrada"]
    P1["<b>leerEntero</b><br/>Ok o Fallo"]
    P2["<b>validarEdad</b><br/>solo si hay Ok"]
    OK["<b>Ok</b><br/>edad válida"]
    F["<b>Fallo</b><br/>el primer motivo"]
    T --> P1
    P1 -->|Ok| P2
    P2 -->|Ok| OK
    P1 -.->|Fallo| F
    P2 -.->|Fallo| F
    class T dato
    class P1,P2 proceso
    class OK dato
    class F aviso
    class P2 foco
```

```nodos
T:
  titulo: Entrada
  texto: Un texto que puede no ser un número o estar fuera de rango. Los dos casos son errores esperados, no excepcionales.
P1:
  titulo: leerEntero
  texto: Convierte el texto. La excepción de parseInt se captura dentro y se transforma en un Fallo con un motivo legible.
P2:
  concepto: flatmap
OK:
  concepto: result
F:
  titulo: Fallo
  texto: Al primer fallo, flatMap deja de llamar a los pasos siguientes y el Fallo llega tal cual al final. Es un cortocircuito, como el de una excepción, pero visible en el tipo.
```

Lo mismo en TypeScript, con una unión discriminada por la propiedad `ok`:

```typescript
type Resultado<T> =
  | { ok: true; valor: T }
  | { ok: false; motivo: string };

function encadenar<T, R>(r: Resultado<T>, f: (valor: T) => Resultado<R>): Resultado<R> {
  return r.ok ? f(r.valor) : r;
}

const r = encadenar(leerEntero(entrada), validarEdad);
console.log(r.ok ? `edad válida: ${r.valor}` : `error: ${r.motivo}`);
```

Y en Python, con dos dataclasses, un alias genérico (sintaxis de Python 3.12, PEP 695) y `match`:

```python
@dataclass(frozen=True)
class Ok[T]:
    valor: T


@dataclass(frozen=True)
class Fallo:
    motivo: str


type Resultado[T] = Ok[T] | Fallo


def leer_edad(texto: str) -> Resultado[int]:
    match leer_entero(texto):
        case Ok(valor=edad):
            return validar_edad(edad)
        case Fallo() as fallo:
            return fallo
```

Las tres versiones dan la misma salida que la de Java. Ninguno de los tres lenguajes trae un `Result` en su biblioteca estándar; existen bibliotecas, pero escribirlo a mano, como aquí, son veinte líneas y no añade dependencias.

### Result, Optional o excepción

| Situación | Opción |
|---|---|
| Puede no haber resultado y no importa por qué (búsqueda) | `Optional` en Java; `T \| undefined` o `T \| None` |
| El fallo es esperado y quien llama necesita el motivo (validar, convertir) | `Result` |
| Hay que mostrar **todos** los errores de un formulario, no solo el primero | Acumular los fallos en una lista; `flatMap` se detiene en el primero |
| Fallo inesperado o que se trata lejos (base de datos caída, error de programación) | Excepción |
| Un código base que ya usa excepciones en toda una capa | Excepciones en esa capa; mezclar los dos estilos en la misma capa confunde |

## Puntos clave

- Un tipo producto agrupa campos («y»); un tipo suma elige entre casos («o»).
- Con tipos suma, cada estado lleva solo sus datos y los estados inválidos no se pueden construir.
- Un `switch` o `match` sin `default` sobre un tipo cerrado permite que el compilador avise de los casos olvidados: `sealed` en Java, `never` en TypeScript, `assert_never` con mypy en Python.
- `Optional` es para tipos de retorno; en TypeScript y Python, la ausencia se escribe con una unión con `undefined` o `None`.
- `map` transforma el valor si existe; `flatMap` encadena una función que ya devuelve un `Optional` o un `Result`.
- `Result` hace visible el error en la firma, y `flatMap` encadena pasos que se detienen en el primer fallo.
- Excepciones para lo inesperado; `Result` para lo esperado.

## Referencias

- OpenJDK, [JEP 409: Sealed Classes](https://openjdk.org/jeps/409), [JEP 440: Record Patterns](https://openjdk.org/jeps/440) y [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441) (consultados el 2026-12-05).
- Oracle, [Optional](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html), nota de la API sobre su uso como tipo de retorno.
- TypeScript, [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), apartados *Discriminated unions* y *Exhaustiveness checking*.
- Python, [typing.assert_never](https://docs.python.org/3/library/typing.html), [PEP 634: Structural Pattern Matching](https://peps.python.org/pep-0634/) y [PEP 695: Type Parameter Syntax](https://peps.python.org/pep-0695/).
- mypy, [Exhaustiveness checking](https://mypy.readthedocs.io/en/stable/literal_types.html#exhaustiveness-checking).
