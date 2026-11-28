# Código heredado: pruebas de caracterización y costuras

## Objetivos de aprendizaje

- **4.1** Explicar qué es código heredado y por qué cambiarlo sin pruebas es arriesgado.
- **4.2** Escribir una prueba de caracterización que grabe el comportamiento actual.
- **4.3** Reconocer los límites de una prueba de caracterización.
- **4.4** Usar costuras para probar y sustituir código heredado poco a poco.

## Qué es código heredado

Michael Feathers, en *Working Effectively with Legacy Code*, define el código heredado como **código sin pruebas**. No importa su edad: una función escrita ayer sin pruebas ya es heredada, porque nada avisa si un cambio rompe lo que hace.

`calc` es heredada en ese sentido. No tiene pruebas, nadie ha escrito sus reglas y su comportamiento exacto solo está en el propio código. Para refactorizarla con la red de la lección 3, primero hace falta **una prueba que diga qué hace hoy**.

## La prueba de caracterización

Una **prueba de caracterización** (también llamada *golden master*) describe el comportamiento **real** del código, sea correcto o no. El término es de Feathers. No pregunta qué debería hacer `calc`, sino qué hace, y avisa si eso cambia.

```mermaid
flowchart LR
    CASOS["<b>Entradas combinadas</b><br/>60 casos"]
    ORIG["<b>calc original</b><br/>se ejecuta una vez"]
    ESP["<b>esperado.json</b><br/>salidas grabadas"]
    NUEVO["<b>Código refactorizado</b><br/>tras cada paso"]
    CMP{"<b>¿Mismo resultado?</b>"}
    CASOS --> ORIG
    ORIG --> ESP
    CASOS --> NUEVO
    NUEVO --> CMP
    ESP --> CMP
    class CASOS dato
    class ORIG,NUEVO componente
    class ESP dato
    class CMP decision
    class ESP,CMP foco
```

```nodos
CASOS:
  titulo: Entradas combinadas
  texto: Seis listas de líneas, cinco clientes (ninguno, VIP o no, España o Francia) y dos tipos de envío. Todas las combinaciones dan 60 casos.
ORIG:
  titulo: El código actual
  texto: Se ejecuta una vez, antes de tocar nada, para grabar lo que hace.
ESP:
  concepto: prueba-de-caracterizacion
NUEVO:
  titulo: El código que se refactoriza
  texto: Tras cada paso pequeño se ejecuta con las mismas entradas.
CMP:
  titulo: Comparar
  texto: Cualquier diferencia es un cambio de comportamiento. La tabla de envíos de la lección 3 dio 4 diferencias.
  seccion: 34-codigo-limpio-y-refactorizacion/03-refactorizar-con-seguridad#el-arreglo-que-no-era-una-refactorización
```

Se hace en tres pasos.

**1. Elegir las entradas.** Se combinan valores que recorran las ramas del código: tipos de producto, importes por encima y por debajo de los límites, clientes de cada tipo y los dos envíos.

```python
import itertools

LINEAS = [
    [],
    [{"tipo": "libro", "precio": 20, "cant": 1}],
    [{"tipo": "comida", "precio": 8.5, "cant": 3}],
    [{"tipo": "otro", "precio": 30, "cant": 2}, {"tipo": "libro", "precio": 12, "cant": 4}],
    [{"tipo": "otro", "precio": 99.99, "cant": 1}],
    [{"tipo": "comida", "precio": 40, "cant": 1}],
]
CLIENTES = [None] + [{"vip": v, "pais": p} for v in (True, False) for p in ("ES", "FR")]
ENVIOS = [1, 2]


def todos():
    return list(itertools.product(range(len(LINEAS)), range(len(CLIENTES)), ENVIOS))
```

**2. Grabar lo que hace el código actual**, una sola vez y antes de cambiar nada:

```python
import json
from casos import todos, LINEAS, CLIENTES
from pedidos_original import calc

with open("esperado.json", "w") as f:
    json.dump([[l, c, t, calc(LINEAS[l], CLIENTES[c], t)] for l, c, t in todos()], f)
```

**3. Comparar** en una prueba parametrizada de pytest, que ejecuta un caso por cada combinación grabada:

```python
import json
import pytest
from casos import LINEAS, CLIENTES
import pedidos


@pytest.mark.parametrize("l,c,t,esperado", json.load(open("esperado.json")))
def test_mismo_resultado(l, c, t, esperado):
    assert pedidos.calc(LINEAS[l], CLIENTES[c], t) == esperado
```

El resultado son 60 pruebas en verde, y es la red con la que se dieron los tres pasos de la lección 3. Con `coverage --branch`, ejecutan el 100 % de las líneas y de las ramas de la versión refactorizada.

## Sus límites

**Graba los fallos como si fueran reglas.** En `calc`, el descuento VIP se aplica **antes** de mirar si el envío es gratis. Con una línea de 43 € de tipo general (52,03 € con IVA):

```text
VIP     52,03 × 0,95 = 49,43 → no llega a 50 → +3,50 de envío → 52,93
no VIP  52,03 → llega a 50 → envío gratis            → 52,03
```

El cliente VIP paga 0,90 € **más** que el que no lo es. ¿Es un fallo o una regla? El código no lo dice: hay que preguntarlo a negocio. Si es un fallo, se corrige **después** de refactorizar y en un paso aparte, cambiando lo esperado a propósito.

**Solo protege los casos que contiene.** Ningún caso de los 60 cae en esa franja, así que la prueba no protege ese comportamiento. Tampoco hay ningún país distinto de ES y FR (el `KeyError` de la lección 3), ni importes justo en 50 o en 100. Una cobertura del 100 % solo dice que cada línea se ejecutó, no que se comprobaran sus límites. La lección 5 lo mide con mutaciones.

**Es una prueba de transición.** Dice *qué* hace el código, no *por qué*. Cuando las reglas se entienden, se sustituye poco a poco por pruebas con nombre, como `test_envio_estandar_gratis_desde_50`.

| Situación | Opción |
|---|---|
| Código sin pruebas que hay que refactorizar | Prueba de caracterización antes de tocarlo |
| Comportamiento sospechoso que aparece al grabar | Anotarlo, preguntarlo y no corregirlo durante la refactorización |
| Reglas ya entendidas | Pruebas unitarias con nombre, sobre todo en los límites |
| Salidas que cambian en cada ejecución (fechas, identificadores) | Fijarlas o excluirlas antes de grabar |

## Costuras

Una **costura** (*seam*), otro término de Feathers, es un lugar donde se puede **cambiar el comportamiento del programa sin editar el código en ese punto**. Sirve para romper dependencias al probar, para observar qué pasa y para desviar llamadas a código nuevo.

En Python, una costura muy común es el nombre de módulo. `total_pedido` llama a `gastos_de_envio` buscándolo en el módulo `pedidos`, así que una prueba puede sustituirlo con `monkeypatch` de pytest sin tocar `total_pedido`:

```python
import pedidos


def test_envio_sustituido(monkeypatch):
    monkeypatch.setattr(pedidos, "gastos_de_envio", lambda importe, pais, tipo_envio: 7)
    linea = {"tipo": "libro", "precio": 20, "cant": 1}
    assert pedidos.total_pedido([linea], {"vip": False, "pais": "ES"}, 2) == 27.8
```

Otras costuras habituales:

| Costura | Cómo se usa |
|---|---|
| Parámetro | La dependencia (un reloj, un cliente HTTP) se recibe en lugar de crearse dentro, y la prueba pasa un doble |
| Nombre de módulo | `monkeypatch.setattr` sustituye una función o una clase durante la prueba |
| Alias | `calc = total_pedido` mantiene el nombre antiguo mientras se migran las llamadas |
| Interfaz | Con inyección de dependencias, se cambia la implementación sin tocar a quien la usa |

## Sustituir poco a poco

Cuando lo heredado es un sistema entero, reescribirlo de una vez es arriesgado: durante meses no se entrega nada y el sistema nuevo tiene que igualar todo lo que hacía el viejo antes de servir. Fowler propone la **higuera estranguladora** (*Strangler Fig*): poner una costura delante del sistema antiguo, desviar una funcionalidad cada vez al código nuevo y retirar el antiguo cuando ya no recibe nada. La inversión y los resultados llegan de forma gradual y visible.

## Puntos clave

- Para Feathers, código heredado es código sin pruebas, sea antiguo o no.
- La prueba de caracterización graba lo que el código hace hoy y avisa si cambia; no dice si es correcto.
- Se construye combinando entradas, grabando las salidas del código actual y comparándolas tras cada paso.
- Los 60 casos de calc cubren el 100 % de líneas y ramas, y aun así no protegen los límites ni otros países.
- calc cobra más envío a un VIP de 52,03 € que a un cliente normal: un posible fallo que se pregunta y se corrige en un paso aparte.
- Una costura permite cambiar el comportamiento sin editar ese punto: un parámetro, un nombre de módulo, un alias o una interfaz.
- La higuera estranguladora sustituye un sistema heredado poco a poco en lugar de reescribirlo de una vez.

## Referencias

- Wikipedia, [Characterization test](https://en.wikipedia.org/wiki/Characterization_test).
- Martin Fowler, [Legacy Seam](https://martinfowler.com/bliki/LegacySeam.html) y [Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html).
- pytest, [How to monkeypatch/mock modules and environments](https://docs.pytest.org/en/stable/how-to/monkeypatch.html) y [How to parametrize fixtures and test functions](https://docs.pytest.org/en/stable/how-to/parametrize.html).
- coverage.py, [Branch coverage measurement](https://coverage.readthedocs.io/en/latest/branch.html).
