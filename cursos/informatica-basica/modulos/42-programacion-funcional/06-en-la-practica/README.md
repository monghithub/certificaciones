# Programación funcional en la práctica

## Objetivos de aprendizaje

- **6.1** Separar la lógica en un núcleo funcional y los efectos en una cáscara imperativa.
- **6.2** Probar funciones puras con ejemplos y con pruebas basadas en propiedades.
- **6.3** Reconocer los errores típicos del estilo funcional en Java, TypeScript y Python.
- **6.4** Decidir cuándo no compensa el estilo funcional y qué usar en su lugar.

## Núcleo funcional, cáscara imperativa

Un programa útil tiene efectos: lee ficheros, consulta la base de datos, mira la hora, envía correos. La propuesta no es eliminarlos, sino **separarlos de las decisiones**. Gary Bernhardt la llamó *Functional Core, Imperative Shell* en un *screencast* de 2012:

- El **núcleo funcional** toma todas las decisiones con funciones puras sobre datos inmutables. Recibe como argumentos todo lo que necesita, también la fecha de hoy.
- La **cáscara imperativa** es una capa fina que reúne los datos (ficheros, reloj, base de datos), llama al núcleo y ejecuta lo que el núcleo ha decidido. No tiene lógica: no hay `if` de negocio en ella.

```mermaid
flowchart LR
    subgraph CASCARA["<b>Cáscara imperativa</b>"]
        FICH["<b>facturas.json</b><br/>leer"]
        RELOJ["<b>date.today()</b><br/>el reloj"]
        ENV["<b>Enviar avisos</b><br/>correo o consola"]
        subgraph NUCLEO["<b>Núcleo funcional</b>"]
            DEC["<b>avisos_de_impago</b><br/>facturas y fecha → avisos"]
        end
    end
    FICH --> DEC
    RELOJ --> DEC
    DEC --> ENV
    class FICH,RELOJ dato
    class DEC proceso
    class ENV accion
    class DEC foco
```

```nodos
CASCARA:
  concepto: nucleo-funcional
FICH:
  titulo: Entrada
  texto: La cáscara lee el fichero y convierte cada registro en un objeto inmutable. Si falla la lectura, el núcleo ni se entera.
RELOJ:
  titulo: El reloj, fuera del núcleo
  texto: La fecha se lee en la cáscara y se pasa como argumento. Así la función de decisión es pura y se prueba con cualquier fecha.
NUCLEO:
  titulo: Núcleo funcional
  texto: Solo funciones puras y datos inmutables. Se prueba con asserts, sin dobles de prueba ni base de datos.
DEC:
  concepto: funcion-pura
ENV:
  titulo: Salida
  texto: La cáscara ejecuta lo decidido. Si mañana el aviso va por correo en lugar de por consola, el núcleo no cambia.
```

Un ejemplo completo en Python: avisar a los clientes con facturas vencidas.

```python
# --- Núcleo funcional: datos inmutables y funciones puras ---------------------
@dataclass(frozen=True)
class Factura:
    numero: str
    cliente: str
    centimos: int
    vence: date


@dataclass(frozen=True)
class Aviso:
    cliente: str
    texto: str


def avisos_de_impago(facturas: list[Factura], hoy: date) -> list[Aviso]:
    """Decide a quién avisar. No lee el reloj ni la red: recibe la fecha."""
    vencidas = sorted((f for f in facturas if f.vence < hoy), key=lambda f: f.vence)
    return [
        Aviso(f.cliente, f"La factura {f.numero} ({f.centimos / 100:.2f} €) venció hace {(hoy - f.vence).days} días")
        for f in vencidas
    ]


# --- Cáscara imperativa: E/S, reloj y efectos, sin decisiones -----------------
def main(ruta: str) -> None:
    with open(ruta, encoding="utf-8") as fichero:
        datos = json.load(fichero)
    facturas = [Factura(d["numero"], d["cliente"], d["centimos"], date.fromisoformat(d["vence"])) for d in datos]
    for aviso in avisos_de_impago(facturas, date.today()):
        print(f"→ {aviso.cliente}: {aviso.texto}")   # aquí iría el envío del correo
```

Ejecutado el 5 de diciembre de 2026 con dos facturas, una vencida el 20 de noviembre y otra que vence el 31 de diciembre:

```text
→ ana: La factura F-1 (120.00 €) venció hace 15 días
```

Y la prueba del núcleo no necesita ni fichero ni reloj:

```python
def test_avisa_solo_de_las_vencidas():
    facturas = [
        Factura("F-1", "ana", 12_000, date(2026, 11, 20)),
        Factura("F-2", "luis", 5_000, date(2026, 12, 31)),
    ]
    assert avisos_de_impago(facturas, hoy=date(2026, 12, 5)) == [
        Aviso("ana", "La factura F-1 (120.00 €) venció hace 15 días"),
    ]
```

La idea encaja con la **arquitectura hexagonal**, que el tema del mismo nombre explica: el dominio no conoce la infraestructura, y los adaptadores (la cáscara) traducen entre el mundo exterior y él. En Java con Spring Boot, la cáscara son los controladores, los repositorios y los clientes HTTP; el núcleo, los records y los servicios de dominio que solo transforman datos.

## Probar funciones puras

Una función pura se prueba con lo mínimo: **argumentos y un `assert`**. No hay que preparar una base de datos, ni simular el reloj, ni comprobar en qué orden se llamó a un doble de prueba. El tema **Pruebas** cubre las pruebas unitarias en general; esta lección añade la técnica que mejor aprovecha la pureza.

### Pruebas basadas en propiedades

Una prueba con ejemplos comprueba **un caso**: con estos datos, este resultado. Una **prueba basada en propiedades** enuncia algo que debe cumplirse **para cualquier entrada válida** y deja que una herramienta genere muchas entradas para intentar refutarlo. Si encuentra una que falla, busca la más sencilla posible (*shrinking*, reducción de contraejemplos) para que el error se entienda.

Con **Hypothesis**, la biblioteca de referencia en Python (comprobado con Hypothesis 6.170 y pytest 9.2 en Python 3.15). Un ejemplo: repartir un importe en céntimos entre varias personas.

```python
def repartir_ingenuo(total: int, personas: int) -> list[int]:
    return [total // personas] * personas


def repartir(total: int, personas: int) -> list[int]:
    base, resto = divmod(total, personas)
    return [base + 1] * resto + [base] * (personas - resto)
```

```python
from hypothesis import given, strategies as st

totales = st.integers(min_value=0, max_value=1_000_000)
personas = st.integers(min_value=1, max_value=50)


@given(totales, personas)
def test_no_se_pierde_ni_un_centimo(total, n):
    assert sum(repartir_ingenuo(total, n)) == total


@given(totales, personas)
def test_reparto_justo(total, n):
    partes = repartir(total, n)
    assert sum(partes) == total
    assert len(partes) == n
    assert max(partes) - min(partes) <= 1
```

```text
E       assert 0 == 1
E        +  where 0 = sum([0, 0])
E        +    where [0, 0] = repartir_ingenuo(1, 2)
E       Failing test case: test_no_se_pierde_ni_un_centimo(
E           total=1,
E           n=2,
E       )
1 failed, 1 passed in 0.45s
```

Hypothesis prueba 100 entradas por defecto y, al fallar, no muestra un caso aleatorio enorme, sino el más pequeño: **1 céntimo entre 2 personas**. La versión corregida cumple las tres propiedades.

Propiedades que suelen funcionar:

| Tipo de propiedad | Ejemplo |
|---|---|
| Invariante | La suma de las partes es el total; el total nunca es negativo |
| Ida y vuelta | `leer(escribir(x)) == x` (serializar y deserializar, codificar y decodificar) |
| Comparar con una versión sencilla | La función optimizada da lo mismo que una versión lenta y obvia |
| Relación entre entradas | Ser cliente VIP no encarece un pedido |

En otros lenguajes:

| Lenguaje | Herramienta | Estado a 2026-12-05 |
|---|---|---|
| TypeScript | fast-check | Para JavaScript y TypeScript, con cualquier ejecutor de pruebas; versión estable 4.x y 5.x en vista previa |
| Java | jqwik | Motor para la plataforma JUnit. Su repositorio lo declara **en modo de solo mantenimiento** (correcciones y dependencias, sin funciones nuevas) y, desde la versión 1.10, incluye una cláusula sobre el uso con IA que conviene leer antes de adoptarlo. No se ha ejecutado para este tema |

## Errores típicos

| Error | Qué pasa | Corrección |
|---|---|---|
| Efectos dentro de un *pipeline* | Ver abajo: en paralelo, resultados erróneos o excepciones | Que el *pipeline* devuelva el resultado (`toList`, `collect`) y hacer los efectos al final |
| Construir una colección copiándola en cada paso de `reduce` | Coste cuadrático (medido abajo) | `map` y `filter`, o una colección local mutable |
| Recursión para recorrer secuencias largas | `StackOverflowError`, `RecursionError`, `RangeError` (lección 5) | Bucle, `reduce` o *stream* |
| Creer que `record`, `frozen=True`, `readonly` o `Object.freeze` son profundos | Una lista interna cambia por debajo (lección 2) | Copias defensivas, tuplas, `readonly` en todos los niveles |
| `Optional` como campo o parámetro, o `optional.get()` sin comprobar | Código más largo y `NoSuchElementException` | `Optional` solo como retorno; `map`, `orElse`, `orElseThrow` |
| Reutilizar un *stream* o un generador | `IllegalStateException` en Java; en Python, un generador vacío que no avisa | Materializar en una lista si se recorre más de una vez |
| Memoizar una función impura | La caché devuelve resultados viejos (precios de ayer) | Memoizar solo funciones puras |
| Cadenas de *lambdas* largas o composición sin nombres | Código que solo entiende quien lo escribió | Funciones con nombre, un paso por línea, o un bucle |

### Efectos dentro de un stream

La documentación de Java desaconseja los efectos en las operaciones de los *streams*. En paralelo, el motivo se ve enseguida:

```java
List<Integer> pares = new ArrayList<>();
IntStream.range(0, 100_000).parallel().filter(n -> n % 2 == 0).forEach(pares::add);   // efecto
// tres ejecuciones con JDK 25 en 32 núcleos: 19096 elementos, ArrayIndexOutOfBoundsException, ArrayIndexOutOfBoundsException

List<Integer> bien = IntStream.range(0, 100_000).parallel().filter(n -> n % 2 == 0).boxed().toList();
// 50000, siempre
```

`ArrayList` no admite escrituras concurrentes: se pierden elementos o se corrompe su estado interno. La versión sin efectos deja que el *stream* construya la lista.

### Copiar en cada paso

El *spread* dentro de `reduce` parece funcional, pero **copia el acumulador entero en cada elemento**:

```typescript
function conCopias(n: number): number[] {
  return Array.from({ length: n }, (_, i) => i)
    .reduce<number[]>((acc, x) => [...acc, x * 2], []);    // copia acc en cada paso: O(n²)
}
function sinCopias(n: number): number[] {
  return Array.from({ length: n }, (_, i) => i).map((x) => x * 2);   // O(n)
}
```

Medido con Node 26.13 (dos ejecuciones):

| n | Con copias | Con `map` |
|---|---|---|
| 10 000 | 35–52 ms | menos de 1 ms |
| 20 000 | 376–414 ms | alrededor de 1 ms |
| 40 000 | 1,6–1,7 s | 1–2 ms |

Al duplicar n, la versión con copias tarda unas cuatro veces más: es cuadrática. Lo mismo pasa en Python con `tupla + (x,)` dentro de un bucle. La mutación de una colección **local**, que nadie ve desde fuera, no rompe la pureza de la función (lección 2).

## Cuándo no compensa

El estilo funcional es una herramienta, no una obligación. Cada «no» con su alternativa:

| Situación | No compensa | Mejor |
|---|---|---|
| Un algoritmo con mucho estado que cambia (simulación, un juego, un algoritmo sobre una matriz) | Reescribirlo con copias en cada paso | Mutación local dentro de una función con una interfaz pura hacia fuera |
| Un bucle con varias salidas, `break` y contadores | Forzarlo en un `reduce` con un acumulador de cinco campos | El bucle, con buenos nombres |
| Un equipo que no conoce el estilo y un código base orientado a objetos | Introducir `Either`, mónadas y composición sin nombres de golpe | Empezar por lo barato: funciones puras para el cálculo, datos inmutables y `map`/`filter` |
| Entidades que un *framework* rellena con *setters* (JPA) | Hacerlas inmutables contra el *framework* | Entidades mutables y encapsuladas; records para los DTO y los objetos valor |
| Python con recursión profunda o *pipelines* de `map` y `lambda` | Imitar Haskell | Comprensiones, generadores, `sum`, `itertools` y bucles |
| Rendimiento crítico con colecciones grandes | Copiar estructuras en cada cambio | Colecciones mutables locales, o estructuras persistentes si hay que conservar versiones |

## Puntos clave

- Núcleo funcional, cáscara imperativa: las decisiones en funciones puras, los efectos en una capa fina sin lógica.
- La fecha, los aleatorios y los datos externos se leen en la cáscara y se pasan como argumentos.
- Una función pura se prueba con argumentos y un `assert`, sin dobles de prueba.
- Las pruebas basadas en propiedades (Hypothesis, fast-check, jqwik) generan entradas y reducen el contraejemplo al más sencillo.
- Los efectos dentro de un *stream* dan resultados erróneos en paralelo; el *pipeline* debe devolver el resultado.
- Copiar el acumulador en cada paso de `reduce` es cuadrático.
- El estilo funcional se aplica donde compensa; un bucle claro o una mutación local son mejores en muchos casos.

## Referencias

- Gary Bernhardt, [Functional Core, Imperative Shell](https://www.destroyallsoftware.com/screencasts/catalog/functional-core-imperative-shell), Destroy All Software, 2012 (consultado el 2026-12-05).
- Hypothesis, [documentación](https://hypothesis.readthedocs.io/en/latest/): `@given`, estrategias, 100 ejemplos por defecto y reducción de contraejemplos.
- [fast-check](https://fast-check.dev/) y [jqwik](https://jqwik.net/); estado de mantenimiento de jqwik en [su repositorio](https://github.com/jqwik-team/jqwik).
- Oracle, [java.util.stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/package-summary.html), apartados *Side-effects* y *Non-interference*.
- MDN, [Spread syntax](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax) y [Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map).
- Python, [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html).

## Práctica: separar el núcleo de una función de pedidos

**Objetivo:** convertir una función que mezcla cálculo y efectos en un núcleo puro y una cáscara fina, y probar el núcleo con ejemplos y con propiedades. La solución se ha ejecutado con Python 3.15, pytest 9.2 e Hypothesis 6.170.

### 1. El punto de partida

`pedidos_original.py` calcula el total de un pedido en céntimos, aplica un 10 % de descuento los viernes y 5 € menos a los clientes VIP, lo apunta en un historial y lo imprime:

```python
import datetime

VIP = {"ana"}
historial = []


def procesar_pedido(pedido):
    total = sum(l["centimos"] * l["cantidad"] for l in pedido["lineas"])
    if datetime.date.today().weekday() == 4:      # los viernes, 10 % de descuento
        total = total * 90 // 100
    if pedido["cliente"] in VIP:                  # 5 € menos para los VIP
        total = total - 500
    historial.append((pedido["id"], total))
    print(f"Pedido {pedido['id']}: {total / 100:.2f} €")
    return total
```

Antes de tocar nada, responde:

1. ¿Qué efectos tiene `procesar_pedido`? Hay cuatro.
2. ¿Cómo probarías el descuento de los viernes un martes?

### 2. Extraer el núcleo

Escribe en `pedidos.py` una función pura `calcular_total(lineas, dia, es_vip)` que reciba como argumentos todo lo que hoy se lee de fuera, y deja en `procesar_pedido` solo los efectos. Usa una dataclass congelada para las líneas y una tupla para la colección.

### 3. Probar el núcleo

En `test_pedidos.py`:

1. Una prueba con un ejemplo: un viernes, un cliente VIP y una línea de 20 € × 2 deben dar 3100 céntimos.
2. Dos propiedades con Hypothesis: el total nunca es negativo, y ser VIP nunca encarece un pedido.

Instala lo necesario en un entorno virtual y ejecuta:

```bash
python -m venv .venv && . .venv/bin/activate
pip install pytest hypothesis
python -m pytest -q
```

### 4. Solución orientativa

**Respuestas del paso 1.** Lee el reloj (`date.today()`), lee una variable global (`VIP`), modifica una lista global (`historial`) y escribe en la consola. Para probar el viernes un martes habría que simular el reloj, por ejemplo con `unittest.mock.patch`; con el núcleo separado basta con pasar una fecha.

`pedidos.py`:

```python
import datetime
from dataclasses import dataclass

VIERNES = 4
DESCUENTO_VIERNES = 10          # %
DESCUENTO_VIP = 500             # céntimos


# --- Núcleo funcional ---------------------------------------------------------
@dataclass(frozen=True)
class Linea:
    centimos: int
    cantidad: int


def calcular_total(lineas: tuple[Linea, ...], dia: datetime.date, es_vip: bool) -> int:
    total = sum(l.centimos * l.cantidad for l in lineas)
    if dia.weekday() == VIERNES:
        total = total * (100 - DESCUENTO_VIERNES) // 100
    if es_vip:
        total = max(0, total - DESCUENTO_VIP)
    return total


# --- Cáscara imperativa -------------------------------------------------------
VIP = {"ana"}
historial: list[tuple[str, int]] = []


def procesar_pedido(pedido: dict) -> int:
    lineas = tuple(Linea(l["centimos"], l["cantidad"]) for l in pedido["lineas"])
    total = calcular_total(lineas, datetime.date.today(), pedido["cliente"] in VIP)
    historial.append((pedido["id"], total))
    print(f"Pedido {pedido['id']}: {total / 100:.2f} €")
    return total
```

`test_pedidos.py`:

```python
import datetime

from hypothesis import given, strategies as st

from pedidos import Linea, calcular_total

VIERNES = datetime.date(2026, 12, 4)

lineas = st.lists(
    st.builds(Linea, centimos=st.integers(0, 100_000), cantidad=st.integers(1, 20)), max_size=10
).map(tuple)


def test_ejemplo_viernes_vip():
    assert calcular_total((Linea(2_000, 2),), VIERNES, es_vip=True) == 3_100


@given(lineas, st.dates(), st.booleans())
def test_el_total_nunca_es_negativo(ls, dia, vip):
    assert calcular_total(ls, dia, vip) >= 0


@given(lineas, st.dates())
def test_ser_vip_no_encarece(ls, dia):
    assert calcular_total(ls, dia, True) <= calcular_total(ls, dia, False)
```

```text
...                                                                      [100%]
3 passed in 0.20s
```

**El fallo que encuentran las propiedades.** Si se traslada al núcleo la resta tal cual (`total = total - DESCUENTO_VIP`, sin `max`), Hypothesis encuentra un error que el código original ya tenía:

```text
E       assert -500 >= 0
E       Failing test case: test_el_total_nunca_es_negativo(
E           ls=(),
E           dia=datetime.date(2000, 1, 1),  # or any other generated value
E           vip=True,
FAILED test_pedidos.py::test_el_total_nunca_es_negativo - assert -500 >= 0
```

Un pedido **vacío** de un cliente VIP cuesta −5 €. Ninguna prueba con ejemplos «normales» lo habría encontrado. El contraejemplo es el más sencillo posible (sin líneas) y la fecha da igual, como indica el comentario de Hypothesis. Que el total no baje de cero es una decisión de negocio: hay que confirmarla con quien conoce las reglas antes de añadir el `max`.

### 5. Preguntas

1. ¿Por qué `calcular_total` recibe `es_vip` en lugar del nombre del cliente y el conjunto `VIP`?
2. ¿Qué cambiaría en el núcleo si los descuentos se leyeran de una base de datos?
3. `procesar_pedido` sigue sin pruebas. ¿Hace falta probarla? ¿Cómo?

**Respuestas orientativas.**

1. Al núcleo solo le importa si el cliente es VIP, no cómo se decide. Pasar el booleano mantiene la función pura y pequeña; pasar también el conjunto sería válido, pero mezcla dos decisiones.
2. Nada en su lógica: los descuentos pasarían a ser argumentos (o un objeto inmutable de configuración) que la cáscara lee de la base de datos antes de llamar.
3. Como no tiene decisiones, basta con pocas pruebas de integración (o ninguna, si es tan fina como aquí). Es la ventaja del diseño: lo que necesita muchas pruebas es lo fácil de probar.
