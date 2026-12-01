# Medir y automatizar: ruff, radon y mutación

## Objetivos de aprendizaje

- **5.1** Calcular e interpretar la complejidad ciclomática y el índice de mantenibilidad que da radon.
- **5.2** Configurar ruff para que avise de complejidad, ramas y números mágicos en cada cambio.
- **5.3** Explicar las pruebas de mutación y usarlas para encontrar huecos en las pruebas.
- **5.4** Valorar qué dicen y qué no dicen las métricas y la cobertura.

## Complejidad ciclomática

La **complejidad ciclomática** (de McCabe) cuenta los caminos independientes de una función: **uno más el número de puntos de decisión** (`if`, `elif`, bucles, operadores lógicos…). Cada camino es un caso que hay que entender y, en principio, probar.

En `calc` hay diez puntos de decisión: el `for`, el `if` y el `elif` del IVA, y siete `if` más en el descuento y el envío. Su complejidad es 11. radon la calcula así:

```text
$ radon cc -s pedidos_original.py
pedidos_original.py
    F 1:0 calc - C (11)

$ radon cc -s -a pedidos.py
pedidos.py
    F 19:0 gastos_de_envio - A (5)
    F 28:0 total_pedido - A (3)
    F 8:0 subtotal_con_iva - A (2)
    F 15:0 descuento_vip - A (2)

4 blocks (classes, functions, methods) analyzed.
Average complexity: A (3.0)
```

| Complejidad | Rango de radon | Riesgo según radon |
|---|---|---|
| 1–5 | A | Bajo: bloque simple |
| 6–10 | B | Bajo: bien estructurado |
| 11–20 | C | Moderado: algo complejo |
| 21–30 | D | Más que moderado |
| 31–40 | E | Alto: alarmante |
| 41 o más | F | Muy alto: propenso a errores |

La complejidad **total** no desaparece. Las reglas de negocio siguen ahí, repartidas en funciones. Lo que baja es la de cada función, que es lo que hay que tener en la cabeza para entenderla o probarla.

## El índice de mantenibilidad

radon también calcula el **índice de mantenibilidad**, de 0 a 100, que combina el volumen de Halstead, la complejidad ciclomática, las líneas de código y el porcentaje de comentarios:

```text
$ radon mi -s pedidos_original.py pedidos.py
pedidos_original.py - A (60.54)
pedidos.py - A (64.43)
```

| Índice | Rango | Mantenibilidad |
|---|---|---|
| 20–100 | A | Muy alta |
| 10–19 | B | Media |
| 0–9 | C | Extremadamente baja |

Las dos versiones tienen rango A, y la mejora es de 60,5 a 64,4. Para el índice, `calc` ya era «muy mantenible». Es una señal gruesa, útil para comparar módulos grandes o ver tendencias. No sirve para juzgar una función concreta.

## ruff en cada cambio

Medir a mano una vez no evita que la complejidad vuelva. Lo que funciona es que el *linter* avise **en cada cambio**: en el editor, en un *hook* de pre-commit y en la integración continua. En ruff 0.17.6 esas reglas no están activas por defecto, así que se activan en `pyproject.toml`:

```toml
[tool.ruff.lint]
extend-select = ["E711", "E712", "C901", "PLR0912", "PLR2004"]

[tool.ruff.lint.mccabe]
max-complexity = 10
```

`extend-select` añade reglas a las que vienen por defecto, en lugar de sustituirlas como haría `select`. Con esta configuración:

```text
$ ruff check --output-format concise pedidos_original.py
pedidos_original.py:1:5: C901 `calc` is too complex (11 > 10)
pedidos_original.py:1:5: PLR0912 Too many branches (15 > 12)
...
Found 6 errors.

$ ruff check pedidos.py
All checks passed!
```

El umbral de 10 es el valor por defecto de `max-complexity`. Bajarlo a 5 avisaría antes; subirlo para que pase el código actual anula la regla. Si una función concreta tiene un motivo real para ser compleja, es mejor marcarla con `# noqa: C901` y un comentario que diga por qué que relajar la regla para todo el proyecto.

## Pruebas de mutación

La cobertura dice qué líneas se ejecutaron, no si las pruebas comprobaron lo que hacen. Las **pruebas de mutación** miden eso: introducen un fallo pequeño en el código (un **mutante**) y ejecutan las pruebas. Si alguna falla, el mutante **muere**. Si todas pasan, el mutante **sobrevive** y señala un comportamiento que nadie comprueba.

```mermaid
flowchart LR
    COD["<b>Código</b><br/>importe >= 50"]
    MUT["<b>Mutante</b><br/>importe > 50"]
    PRU["<b>Ejecutar las pruebas</b>"]
    DEC{"<b>¿Falla alguna?</b>"}
    MUE["<b>Muerto</b><br/>las pruebas lo detectan"]
    VIV["<b>Superviviente</b><br/>falta una prueba"]
    COD --> MUT
    MUT --> PRU
    PRU --> DEC
    DEC -->|sí| MUE
    DEC -->|no| VIV
    class COD componente
    class MUT dato
    class PRU proceso
    class DEC decision
    class MUE accion
    class VIV aviso
    class MUT,VIV foco
```

```nodos
COD:
  titulo: El código
  texto: La condición del envío gratis en gastos_de_envio.
MUT:
  concepto: mutante
PRU:
  titulo: Ejecutar las pruebas
  texto: Las mismas pruebas, sin cambiar nada, contra el código mutado.
DEC:
  concepto: prueba-de-mutacion
MUE:
  titulo: Mutante muerto
  texto: Alguna prueba detecta el cambio. Es lo que se quiere.
VIV:
  titulo: Mutante superviviente
  texto: Ninguna prueba nota el cambio. En el laboratorio, este sobrevivió a los 60 casos de caracterización con un 100 % de cobertura.
```

En el laboratorio se aplicaron cuatro mutaciones a mano sobre la versión refactorizada:

| Mutación | Caracterización (60 casos) | Pruebas de los límites (2) |
|---|---|---|
| `importe >= 50` → `importe > 50` | Sobrevive: pasan las 60 | Muere: 1 falla |
| `importe > 100` → `importe >= 100` | Sobrevive: pasan las 60 | Muere: 1 falla |
| Envío urgente nacional de 5 a 6 | Muere: fallan 12 | Sobrevive |
| IVA de la comida de 1.10 a 1.21 | Muere: fallan 20 | Sobrevive |

Los mutantes de los límites sobreviven porque ningún caso tiene un importe de exactamente 50 o 100. Las pruebas que los matan son unitarias, con nombre y justo en el límite:

```python
from pedidos import descuento_vip, gastos_de_envio


def test_envio_estandar_gratis_desde_50():
    assert gastos_de_envio(50, "ES", 2) == 0
    assert gastos_de_envio(49.99, "ES", 2) == 3.5


def test_descuento_mayor_solo_por_encima_de_100():
    assert descuento_vip(100) == 95
    assert round(descuento_vip(100.01), 2) == 90.01
```

Las dos clases de prueba se complementan. La caracterización detecta los cambios en las tarifas y los tipos; las de los límites, los cambios de `>` por `>=`.

**Herramientas.** Hacerlo a mano sirve para entender la idea. Las herramientas generan los mutantes y los ejecutan solas: **mutmut** en Python (`pip install mutmut` y `mutmut run`, que lanza pytest) y **PIT** en Java. Ejecutan las pruebas una vez por mutante, así que son lentas en proyectos grandes. Lo habitual es aplicarlas a los módulos críticos, o solo a los ficheros que cambian, y no en cada commit de todo el proyecto.

## Lo que dicen y no dicen las métricas

| Métrica | Qué dice | Qué no dice |
|---|---|---|
| Complejidad ciclomática | Cuántos caminos tiene una función | Si los nombres son buenos o si la función mezcla responsabilidades |
| Índice de mantenibilidad | Una tendencia gruesa del módulo | Si una función concreta es fácil de cambiar: calc saca un A |
| Cobertura | Qué líneas y ramas se ejecutaron | Si se comprobaron sus resultados y sus límites |
| Mutantes supervivientes | Qué cambios no detectan las pruebas | Si el comportamiento es el correcto |

Una métrica es una alarma, no un objetivo. Si el objetivo es «complejidad ≤ 10», se puede cumplir partiendo una función en `paso1` y `paso2` sin que nadie la entienda mejor.

## Puntos clave

- La complejidad ciclomática es uno más el número de puntos de decisión; calc tiene 11 y la versión refactorizada, una media de 3.
- radon clasifica la complejidad de A (1–5) a F (41 o más).
- El índice de mantenibilidad de radon dio A a las dos versiones (60,5 y 64,4): es una señal gruesa.
- ruff solo vigila la complejidad y los números mágicos si se activan sus reglas en pyproject.toml; extend-select las añade a las de por defecto.
- Una prueba de mutación introduce un fallo pequeño; si ninguna prueba falla, el mutante sobrevive y señala un hueco.
- Con un 100 % de cobertura, los mutantes de los límites sobrevivieron a la caracterización y murieron con dos pruebas unitarias en los límites.
- mutmut (Python) y PIT (Java) automatizan las mutaciones; son lentas y se aplican a lo crítico.
- Las métricas son alarmas: convertirlas en objetivo invita a cumplirlas sin mejorar el código.

## Referencias

- radon, [Command-line usage](https://radon.readthedocs.io/en/latest/commandline.html) y [API](https://radon.readthedocs.io/en/latest/api.html).
- ruff, [complex-structure (C901)](https://docs.astral.sh/ruff/rules/complex-structure/), [too-many-branches (PLR0912)](https://docs.astral.sh/ruff/rules/too-many-branches/) y [Settings](https://docs.astral.sh/ruff/settings/).
- Wikipedia, [Cyclomatic complexity](https://en.wikipedia.org/wiki/Cyclomatic_complexity).
- PIT, [pitest.org](https://pitest.org/), y [mutmut](https://mutmut.readthedocs.io/en/latest/).
- coverage.py, [Branch coverage measurement](https://coverage.readthedocs.io/en/latest/branch.html).
