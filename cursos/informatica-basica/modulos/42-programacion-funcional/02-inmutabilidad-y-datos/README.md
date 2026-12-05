# Inmutabilidad y datos

## Objetivos de aprendizaje

- **2.1** Explicar el problema de compartir objetos mutables y qué cambia al trabajar con valores.
- **2.2** Crear datos inmutables en Java, TypeScript y Python, y reconocer cuándo la inmutabilidad es solo superficial.
- **2.3** Actualizar datos sin mutarlos, creando una copia con el cambio.
- **2.4** Explicar las estructuras persistentes y decidir cuándo compensa la inmutabilidad.

> | Lenguaje | Herramienta | Qué protege |
> |---|---|---|
> | Java | `record` + `List.copyOf` | Campos `final`; la lista copiada no admite cambios ([Java](#java-records-y-copias-defensivas)) |
> | TypeScript | `readonly`, `as const` | Solo en compilación; en ejecución el objeto sigue siendo modificable ([TypeScript](#typescript-readonly-as-const-y-objectfreeze)) |
> | TypeScript | `Object.freeze` | En ejecución, solo el primer nivel ([TypeScript](#typescript-readonly-as-const-y-objectfreeze)) |
> | Python | `@dataclass(frozen=True)`, tuplas, `frozendict` | En ejecución, solo el primer nivel ([Python](#python-frozen-tuplas-y-frozendict)) |

## Valores y objetos mutables

Un **valor** no cambia: el número 3 es siempre 3, y la cadena `"ana"` es siempre `"ana"`. Un **objeto mutable** (una lista, un diccionario, un objeto con *setters*) puede cambiar después de creado, y **todas las variables que apuntan a él ven el cambio**. Que dos variables apunten al mismo objeto se llama *aliasing*.

```python
def aplicar_promocion(lineas: list[str]) -> list[str]:
    lineas.append("regalo")
    return lineas


carrito = ["libro"]
confirmado = aplicar_promocion(carrito)
print(carrito, confirmado, carrito is confirmado)
# ['libro', 'regalo'] ['libro', 'regalo'] True
```

Quien llamó quería un pedido confirmado con regalo y, de paso, se encuentra el carrito cambiado. En un programa pequeño se ve; cuando la lista viaja por cinco funciones y dos hilos, el error aparece lejos de su causa.

La **inmutabilidad** elimina el problema de raíz: si nadie puede cambiar el dato, compartirlo es seguro. Para «modificar» se crea **otro valor**:

```python
def aplicar_promocion_pura(lineas: tuple[str, ...]) -> tuple[str, ...]:
    return lineas + ("regalo",)


carrito = ("libro",)
confirmado = aplicar_promocion_pura(carrito)
print(carrito, confirmado)   # ('libro',) ('libro', 'regalo')
```

Ventajas de trabajar con valores:

- Una función que recibe un valor **no puede estropearlo**, así que no hace falta leer su código para fiarse.
- Se comparten entre hilos **sin cerrojos**.
- Dos valores con el mismo contenido son **iguales** (`equals`, `==`) y, en Java y Python, sirven como clave de un mapa o elemento de un conjunto.

## Java: records y copias defensivas

Los *records* (Java 16) son clases de datos con campos `final`; el tema **Java moderno** explica su sintaxis en la lección «Records y clases selladas». Lo que importa aquí es **hasta dónde llega** su inmutabilidad:

```java
record Pedido(String cliente, List<String> lineas) {}

var lineas = new ArrayList<>(List.of("libro"));
var p = new Pedido("ana", lineas);
lineas.add("lápiz");
System.out.println(p.lineas());   // [libro, lápiz]: el record ha «cambiado»
```

El campo `lineas` es `final`, así que no se puede reasignar, pero **apunta a una lista mutable** que sigue en manos de quien la creó. Es **inmutabilidad superficial**. La solución es una **copia defensiva** en el constructor compacto:

```java
record PedidoSeguro(String cliente, List<String> lineas) {
    PedidoSeguro {
        lineas = List.copyOf(lineas);            // copia inmodificable
    }
    PedidoSeguro conLinea(String linea) {        // «modificar» = crear otro valor
        var nuevas = new ArrayList<>(lineas);
        nuevas.add(linea);
        return new PedidoSeguro(cliente, nuevas);
    }
}
```

```text
s.lineas() tras cambiar la lista original   →  [libro]
s.lineas() + " " + s.conLinea("goma").lineas()  →  [libro] [libro, goma]
s.lineas().add("x")                         →  UnsupportedOperationException
```

`List.of` y `List.copyOf` (Java 9 y 10) crean listas **inmodificables**: cualquier método que cambie la lista lanza `UnsupportedOperationException`, y no admiten `null`. `copyOf` hace una instantánea: si la colección original cambia después, la copia no. La documentación avisa de un límite: si los **elementos** son mutables, la lista puede parecer que cambia. Un `List<String>` es inmutable de verdad porque `String` lo es; un `List<StringBuilder>`, no.

Java no tiene una sintaxis para «copiar un record cambiando un campo». El JEP 468 (*Derived Record Creation*) la propone, pero sigue como candidato a 2026-12-05; mientras tanto se escriben métodos como `conLinea`, que en inglés suelen llamarse *withers* (`withCliente`).

## TypeScript: readonly, as const y Object.freeze

TypeScript tiene dos mecanismos distintos, y conviene no confundirlos:

```typescript
type Pedido = {
  readonly cliente: string;
  readonly lineas: readonly string[];
};

const p: Pedido = { cliente: "ana", lineas: ["libro"] };
p.cliente = "luis";      // error TS2540: Cannot assign to 'cliente' because it is a read-only property.
p.lineas.push("goma");   // error TS2339: Property 'push' does not exist on type 'readonly string[]'.
```

- `readonly` en una propiedad y `readonly string[]` (o `ReadonlyArray<string>`, ambos desde TypeScript 3.4) los comprueba **el compilador**. Al borrarse los tipos, en ejecución el objeto es un objeto normal.
- `as const` (también TypeScript 3.4) marca un literal como de solo lectura y con tipos literales; el tema **TypeScript** lo usa para derivar tipos en la lección «Genéricos y tipos utilitarios». La documentación avisa de que tampoco es profundo: si una propiedad apunta a un array que ya existía, ese array se puede seguir cambiando.
- `Object.freeze` actúa **en ejecución**, pero solo en el primer nivel:

```typescript
const congelado = Object.freeze({ cliente: "ana", lineas: ["libro"] });
congelado.lineas.push("lápiz");     // compila y funciona: freeze es superficial
console.log(congelado.lineas);      // [ 'libro', 'lápiz' ]
```

Asignar a una propiedad congelada lanza `TypeError` en modo estricto (los módulos ES lo son) y se ignora en silencio fuera de él.

La forma habitual de «modificar» es la **sintaxis de propagación** (*spread*) y los métodos de copia de ES2023 (`toSorted`, `toReversed`, `toSpliced`, `with`):

```typescript
const p2: Pedido = { ...p, lineas: [...p.lineas, "goma"] };
console.log(p.lineas, p2.lineas);   // [ 'libro' ] [ 'libro', 'goma' ]

const notas = [7, 5, 9];
console.log(notas.with(1, 6), notas);   // [ 7, 6, 9 ] [ 7, 5, 9 ]
```

La copia con *spread* también es superficial: `p2` y `p` comparten todo lo que no se ha reescrito. Es correcto **si** lo compartido no se muta.

## Python: frozen, tuplas y frozendict

Con `@dataclass(frozen=True)`, que el tema **Python para backend** presenta en la lección «Lenguaje y tipos», asignar a un campo lanza `FrozenInstanceError`. Para actualizar, `dataclasses.replace` o, desde Python 3.13, `copy.replace`:

```python
@dataclass(frozen=True)
class Pedido:
    cliente: str
    lineas: tuple[str, ...]


p = Pedido("ana", ("libro",))
p.cliente = "luis"     # FrozenInstanceError: cannot assign to field 'cliente'
p2 = replace(p, lineas=p.lineas + ("goma",))
# Pedido(cliente='ana', lineas=('libro',))  y  Pedido(cliente='ana', lineas=('libro', 'goma'))
```

Igual que en Java, **congelar no es suficiente si un campo es mutable**:

```python
@dataclass(frozen=True)
class PedidoConLista:
    cliente: str
    lineas: list[str]


q = PedidoConLista("ana", ["libro"])
q.lineas.append("lápiz")   # funciona: el campo no se reasigna, pero la lista cambia
hash(q)                    # TypeError: unhashable type: 'list'
```

El `hash` falla porque una lista no es *hashable*: Python avisa así de que ese objeto no es un valor de verdad. Por eso se usan **tuplas** en lugar de listas y `frozenset` en lugar de `set`. Para diccionarios:

| Necesidad | Opción |
|---|---|
| Vista de solo lectura de un diccionario que otro código sigue modificando | `types.MappingProxyType` (desde 3.3): refleja los cambios del original |
| Diccionario inmutable de verdad | `frozendict`, integrado desde Python 3.15 (PEP 814); en versiones anteriores, `MappingProxyType` sobre una copia que nadie más tiene |

```python
iva = frozendict(general=21, reducido=10)   # Python 3.15
iva["general"] = 0        # TypeError: 'frozendict' object does not support item assignment
iva | {"super": 4}        # frozendict({'general': 21, 'reducido': 10, 'super': 4}): uno nuevo
```

Una tupla también es superficial: `t = (1, [2, 3])` permite `t[1].append(4)`.

## Estructuras persistentes

Copiar para cambiar tiene un coste: añadir un elemento a una tupla o a un array copiando todo es **O(n)**, y hacerlo n veces seguidas es **O(n²)** (la lección 6 lo mide). Las **estructuras de datos persistentes** lo evitan con **compartición estructural**: la versión nueva reutiliza las partes de la anterior que no cambian, cosa que solo es segura porque esas partes son inmutables.

El caso más sencillo es una lista enlazada: añadir por delante crea un nodo que apunta a la lista anterior, sin copiarla.

```python
class Nodo(NamedTuple):
    cabeza: int
    cola: "Nodo | None"


comun = Nodo(2, Nodo(3, None))
a = Nodo(1, comun)
b = Nodo(9, comun)
print(a.cola is b.cola)   # True: a y b comparten la cola
```

```mermaid
flowchart LR
    A["<b>a</b><br/>nodo 1"]
    B["<b>b</b><br/>nodo 9"]
    subgraph COMUN["<b>Parte compartida</b>"]
        N2["<b>nodo 2</b>"]
        N3["<b>nodo 3</b>"]
    end
    A --> N2
    B --> N2
    N2 --> N3
    class A,B dato
    class N2,N3 componente
    class N2 foco
```

```nodos
A:
  titulo: Versión a
  texto: Lista 1, 2, 3. Se creó añadiendo un nodo por delante de la parte compartida, sin copiarla.
B:
  titulo: Versión b
  texto: Lista 9, 2, 3. Otra versión que reutiliza la misma cola.
COMUN:
  concepto: comparticion-estructural
N2:
  concepto: estructura-persistente
N3:
  titulo: Nodo final
  texto: Como nadie puede modificar los nodos, compartirlos entre versiones es seguro.
```

Las colecciones persistentes de verdad (vectores y mapas) usan árboles anchos en lugar de listas. pyrsistent, para Python, documenta acceso e inserción en log₃₂(n) en sus `PVector`, y comparte nodos copiando solo el camino que cambia. En TypeScript existe Immutable.js (versión 5). Ninguno de los tres lenguajes las trae en su biblioteca estándar.

### Cuándo compensa

| Situación | Opción |
|---|---|
| Objetos valor, mensajes, eventos, configuración | Inmutables: records, `readonly`, `frozen=True` |
| Datos compartidos entre hilos o entre módulos | Inmutables, con copias defensivas de las colecciones |
| Construir una colección grande elemento a elemento dentro de una función | Colección mutable **local** y devolverla al final (o como copia inmodificable): nadie de fuera ve la mutación |
| Muchas versiones de una colección grande que hay que conservar (deshacer, historial) | Estructura persistente (pyrsistent, Immutable.js) |
| Entidades JPA u objetos que un *framework* rellena con *setters* | Mutables, porque el *framework* lo exige; se protege con encapsulación y se exponen copias |

## Puntos clave

- Con objetos mutables compartidos, un cambio en un sitio aparece en otro: es el *aliasing*.
- Un valor no cambia; para «modificarlo» se crea otro con el cambio.
- Records, `readonly`, `as const`, `Object.freeze`, `frozen=True` y tuplas son superficiales: protegen el primer nivel.
- En Java, `List.copyOf` en el constructor compacto hace inmutable de verdad la lista de un record.
- `readonly` y `as const` solo existen en compilación; `Object.freeze` actúa en ejecución, pero tampoco es profundo.
- `dataclasses.replace`, `copy.replace`, el *spread* y `with` crean copias con cambios.
- `frozendict` es integrado desde Python 3.15; `MappingProxyType` es una vista que refleja los cambios del original.
- Las estructuras persistentes evitan copiar todo gracias a la compartición estructural.
- Una mutación local que nadie ve no rompe la pureza de la función.

## Referencias

- Oracle, [List](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html), apartado *Unmodifiable Lists* (consultado el 2026-12-05).
- OpenJDK, [JEP 395: Records](https://openjdk.org/jeps/395) y [JEP 468: Derived Record Creation (Preview)](https://openjdk.org/jeps/468), estado *Candidate* a 2026-12-05.
- TypeScript, [TypeScript 3.4](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-4.html): `readonly` en arrays y tuplas, y `as const`.
- MDN, [Object.freeze()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze) y [Array.prototype.with()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/with).
- Python, [dataclasses](https://docs.python.org/3/library/dataclasses.html), [copy.replace](https://docs.python.org/3/library/copy.html) y [types.MappingProxyType](https://docs.python.org/3/library/types.html).
- Python, [PEP 814: Add frozendict built-in type](https://peps.python.org/pep-0814/) (Python 3.15).
- [pyrsistent](https://pyrsistent.readthedocs.io/en/latest/intro.html) e [Immutable.js](https://immutable-js.com/).
