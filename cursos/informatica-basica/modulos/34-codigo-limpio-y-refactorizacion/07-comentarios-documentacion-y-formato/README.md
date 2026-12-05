# Comentarios, documentación y formato

## Objetivos de aprendizaje

- **7.1** Distinguir los comentarios que aportan (el porqué, los avisos, los contratos) de los que son un olor.
- **7.2** Escribir *docstrings* según PEP 257 y saber qué documentar de una función pública.
- **7.3** Mantener la documentación junto al código y comprobarla con `doctest`.
- **7.4** Aplicar el formato automático de `ruff format` y las convenciones de estilo de PEP 8.
- **7.5** Acordar el estilo de un equipo y automatizarlo en la configuración, el *hook* de pre-commit y la integración continua.

Los ejemplos siguen con la función de pedidos y se comprobaron con Python 3.12, ruff 0.17.6 y pytest 9.2.

## Comentarios que aportan y comentarios que sobran

En la lección 1 se quitó `# calcula el total` porque repetía lo que ya decía el nombre. La regla general es que **el código cuenta qué hace y cómo; el comentario cuenta lo que el código no puede contar**: por qué se hizo así, qué riesgo hay o qué compromiso cumple.

Esta versión de `total_pedido` tiene tres comentarios que sobran:

```python
from pedidos import descuento_vip, gastos_de_envio, subtotal_con_iva


def total_pedido(lineas, cliente, tipo_envio):
    # suma el subtotal
    importe = subtotal_con_iva(lineas)
    if cliente is None:
        return round(importe, 2)
    # if cliente["pais"] == "PT":
    #     importe += 10
    if cliente["vip"]:
        importe = descuento_vip(importe)
    # TODO: revisar esto
    importe += gastos_de_envio(importe, cliente["pais"], tipo_envio)
    return round(importe, 2)
```

- `# suma el subtotal` **repite** el código. Si un día el código cambia y el comentario no, además **miente**, y PEP 8 avisa de que un comentario que contradice el código es peor que no tener ninguno.
- El bloque de Portugal es **código comentado**. Nadie sabe si sigue haciendo falta, así que nadie se atreve a borrarlo. Git ya guarda el historial: si hace falta, se recupera de ahí.
- `# TODO: revisar esto` no dice qué hay que revisar, quién ni dónde se sigue. Un TODO útil enlaza una incidencia.

ruff tiene reglas para dos de los tres, que hay que activar:

```text
$ ruff check --output-format concise --select ERA001,TD002,TD003,FIX002 comentarios.py
comentarios.py:10:5: ERA001 Found commented-out code
comentarios.py:13:7: FIX002 Line contains TODO, consider resolving the issue
comentarios.py:13:7: TD002 Missing author in TODO; try: `# TODO(<author_name>): ...` or `# TODO @<author_name>: ...`
comentarios.py:13:7: TD003 Missing issue link for this TODO
Found 4 errors.
```

El comentario redundante no lo detecta: saber si un comentario aporta exige entender el código, y eso queda para quien lo lee o lo revisa.

Un comentario que sí aporta explica una decisión que no se ve en el código. En la lección 4 apareció que el descuento VIP puede dejar el importe por debajo del envío gratis. Mientras negocio no responda, el código debe avisar:

```python
    if cliente["vip"]:
        # El descuento va antes del envío, así que puede dejar el importe por
        # debajo del envío gratis. Pendiente de confirmar con negocio (lección 4).
        importe = descuento_vip(importe)
```

| Comentario | ¿Aporta? | Qué hacer |
|---|---|---|
| Explica por qué (una regla de negocio, un límite legal, el fallo de una biblioteca) | Sí | Mantenerlo junto al código que justifica |
| Avisa de una consecuencia («no cambiar el orden: …») | Sí | Mantenerlo |
| Describe un contrato: qué recibe, qué devuelve, qué lanza | Sí | Mejor en el *docstring* |
| TODO con incidencia enlazada | Sí, temporalmente | Cerrar la incidencia y borrarlo |
| Repite lo que dice el código | No | Borrarlo |
| Explica un nombre confuso | No | Cambiar el nombre (lección 1) |
| Código comentado | No | Borrarlo; está en el historial de Git |
| Historial de cambios o autores al principio del fichero | No | `git log` y `git blame` |

## Docstrings y PEP 257

Un ***docstring*** es la cadena que aparece como primera instrucción de un módulo, una clase o una función. Python la guarda en `__doc__`, y la muestran `help()`, los editores y los generadores de documentación. PEP 257 (2001) fija sus convenciones:

- Siempre entre **comillas dobles triples** (`"""…"""`).
- La **primera línea es un resumen** que acaba en punto. Si hay más, una línea en blanco y después el detalle.
- En una función documenta **lo que necesita quien la llama**: el comportamiento, los argumentos, el valor devuelto, los efectos secundarios, las excepciones que lanza y las restricciones de uso. No repite la firma, que ya se obtiene por introspección.
- Lo llevan los módulos, y las funciones, clases y métodos públicos.

```python
"""Cálculo del total de un pedido: IVA, descuento VIP y gastos de envío."""

from pedidos import descuento_vip, gastos_de_envio, subtotal_con_iva


def total_pedido(lineas, cliente, tipo_envio):
    """Devuelve el total del pedido en euros, redondeado a céntimos.

    Suma el IVA de cada línea, aplica el descuento VIP y, después, los
    gastos de envío. Sin cliente (``None``), no cobra envío.

    >>> linea = {"tipo": "libro", "precio": 20, "cant": 1}
    >>> total_pedido([linea], {"vip": False, "pais": "ES"}, 2)
    24.3
    >>> total_pedido([linea], {"vip": True, "pais": "ES"}, 2)
    23.26
    """
    importe = subtotal_con_iva(lineas)
    if cliente is None:
        return round(importe, 2)
    if cliente["vip"]:
        # El descuento va antes del envío, así que puede dejar el importe por
        # debajo del envío gratis. Pendiente de confirmar con negocio (lección 4).
        importe = descuento_vip(importe)
    importe += gastos_de_envio(importe, cliente["pais"], tipo_envio)
    return round(importe, 2)
```

El *docstring* dice lo que no se ve en la firma: la unidad (euros), el redondeo, el orden de las reglas y el caso especial de `None`, que en la lección 6 resultó peligroso. Si la función lanza excepciones, como `buscar_cliente` con `ClienteNoEncontrado`, el *docstring* las nombra.

**Idioma.** PEP 257 pide la primera línea en imperativo inglés («*Return …*», no «*Returns …*»), y la regla D401 de ruff lo comprueba con una lista de verbos ingleses. En un proyecto que documenta en español, D401 no reconoce los verbos: no avisa de «Calcula el total», pero sí de «Calculates el total». El equipo elige una forma (por ejemplo, «Devuelve…», en tercera persona) y la mantiene en todo el proyecto.

Para el detalle de argumentos y excepciones hay estilos con secciones fijas, como el de Google o el de NumPy. ruff los conoce con la opción `lint.pydocstyle.convention` (`google`, `numpy` o `pep257`), que activa o desactiva las reglas D según el estilo.

| Situación | Opción |
|---|---|
| Función, clase o módulo público | *Docstring* con resumen y lo que necesita quien lo llama |
| Función privada de tres líneas con buen nombre | Puede bastar el nombre |
| Detalle de cómo está implementado por dentro | Comentario en el código, no en el *docstring* |
| Equipo que genera documentación de referencia | Un estilo con secciones (Google o NumPy) y la convención en ruff |

## Documentación que vive con el código

La documentación que está lejos del código (una wiki, un documento aparte) se desfasa, porque nadie la mira al cambiar el código. La que vive **junto** al código tiene más opciones de seguir al día, y alguna se puede **comprobar**:

- **Los *docstrings*** se revisan en el mismo cambio que el código.
- **Los ejemplos de los *docstrings*** se ejecutan con `doctest` (abajo).
- **Las anotaciones de tipos** (`def total_pedido(lineas: list[dict], cliente: dict | None, tipo_envio: int) -> float`) documentan qué recibe y devuelve la función. Python no las comprueba al ejecutar, pero un comprobador de tipos sí, y así tampoco se desfasan.
- **El README del proyecto** explica cómo instalar, probar y usar el código, y se cambia en el mismo commit que lo que describe.

`doctest` busca en los *docstrings* fragmentos con aspecto de sesión interactiva (`>>>`), los ejecuta y comprueba que dan lo que dicen. Se lanza solo o desde pytest:

```text
$ python -m doctest -v pedidos_doc.py
...
3 tests in 2 items.
3 passed and 0 failed.
Test passed.

$ pytest -q --doctest-modules pedidos_doc.py
.                                                                        [100%]
1 passed in 0.01s
```

Si alguien cambia el envío estándar y no actualiza el ejemplo, la prueba falla: un ejemplo que se comprueba no puede mentir.

`doctest` sirve para ejemplos cortos que documentan. No sustituye a las pruebas del tema **Pruebas**: los casos límite y los errores van en pytest, donde tienen nombre y no ensucian la documentación.

## Formato automático y PEP 8

**PEP 8** es la guía de estilo de Python: sangría de 4 espacios, líneas de 79 caracteres como máximo (permite hasta 99 si el equipo lo acuerda, con comentarios y *docstrings* a 72), dos líneas en blanco entre funciones, `minusculas_con_guiones` para funciones y variables y `MAYUSCULAS` para constantes. Insiste en algo más importante que cualquiera de sus reglas: la **consistencia**. Dentro de un proyecto pesa más que la propia guía, y dentro de un módulo o una función, más aún.

Discutir a mano dónde va cada espacio es tiempo perdido. Un **formateador** reescribe el código con un estilo fijo y acaba la discusión. `ruff format` es un sustituto de Black (en proyectos como Django, el 99,9 % de las líneas quedan igual que con Black). Con ruff 0.17.6, por defecto usa líneas de 88 caracteres y comillas dobles.

```python
IVA = { 'libro':1.04,'comida':1.10 }
def gastos_de_envio(importe,pais,tipo_envio):
    urgente=tipo_envio==1
    if pais!='ES': return 15 if urgente else 25
    if urgente :
        return 5
    return 0 if importe>=50 else 3.5
TIPOS = ["libro", "comida", "otro",]
```

```text
$ ruff format feo.py
1 file reformatted
```

```python
IVA = {"libro": 1.04, "comida": 1.10}


def gastos_de_envio(importe, pais, tipo_envio):
    urgente = tipo_envio == 1
    if pais != "ES":
        return 15 if urgente else 25
    if urgente:
        return 5
    return 0 if importe >= 50 else 3.5


TIPOS = [
    "libro",
    "comida",
    "otro",
]
```

Dos detalles:

- La **coma final** de `TIPOS` (*magic trailing comma*) le dice al formateador que deje un elemento por línea, aunque quepa en una. Sin ella, la lista quedaría en una sola línea.
- El formateador cambia **la forma, no el comportamiento**: es una refactorización automática. Aun así, conviene aplicarlo en un commit aparte para que la revisión del cambio de verdad no quede enterrada entre cientos de líneas de espacios.

Si un bloque tiene un formato pensado a mano (una tabla de valores alineada), `# fmt: off` y `# fmt: on` lo protegen, y `# fmt: skip` protege una sola instrucción.

| Situación | Opción |
|---|---|
| Discusiones de estilo en las revisiones | Formateador automático; el estilo deja de discutirse |
| Proyecto que ya usa Black | `ruff format` da casi el mismo resultado; probarlo antes en una rama |
| Bloque alineado a mano a propósito | `# fmt: off` / `# fmt: on`, con moderación |
| Primera vez que se formatea un proyecto grande | Un commit solo de formato, sin otros cambios |

## El estilo del equipo, automatizado

Un estilo que depende de la memoria de cada persona no se cumple. Lo que funciona es **escribirlo en la configuración** y **comprobarlo en cada cambio**.

**1. La configuración, en el repositorio.** En `pyproject.toml`, junto a las reglas de la lección 5:

```toml
[tool.ruff]
line-length = 88

[tool.ruff.lint]
extend-select = ["E711", "E712", "C901", "PLR0912", "PLR2004", "B904", "ERA001", "TD003", "D103"]

[tool.ruff.lint.pydocstyle]
convention = "pep257"
```

Activar reglas sobre código que ya existe da avisos de golpe: con D103, `pedidos.py` da cuatro, uno por función pública sin *docstring*. `ruff check --add-noqa` marca los avisos actuales para empezar a exigir la regla en el código nuevo, y se van quitando las marcas al pasar por cada función, con la regla del campamento.

**2. El *hook* de pre-commit**, para que el aviso llegue antes del commit. ruff publica los suyos (`ruff-check` y `ruff-format`), con el linter antes que el formateador porque sus arreglos pueden necesitar volver a formatear.

**3. La integración continua**, que es la que no se puede saltar. `ruff format --check` no escribe nada y termina con error si algún fichero no está formateado:

```text
$ ruff format --check feo.py
...
1 file would be reformatted
$ echo $?
1
```

```text
ruff check .
ruff format --check .
pytest
```

Con esto, la revisión de código de la lección 8 ya no tiene que mirar espacios ni comillas.

## Puntos clave

- El código dice qué y cómo; el comentario cuenta lo que el código no puede contar: el porqué, los avisos y los contratos.
- Los comentarios redundantes, desfasados y el código comentado son olores; un comentario que contradice el código es peor que ninguno.
- ruff detecta el código comentado (ERA001) y los TODO sin incidencia (TD003), pero no los comentarios redundantes.
- PEP 257: comillas dobles triples, una línea de resumen y lo que necesita quien llama, incluidas las excepciones.
- D401 comprueba el imperativo en inglés; en español, el equipo elige una forma y la mantiene.
- Los ejemplos de los *docstrings* se comprueban con `doctest`; la documentación que se ejecuta no se desfasa.
- PEP 8 pide sobre todo consistencia; `ruff format` la impone con líneas de 88 caracteres y comillas dobles por defecto.
- El estilo se escribe en `pyproject.toml` y se comprueba en pre-commit y en la integración continua con `ruff format --check`.

## Referencias

- Python, [PEP 8: Style Guide for Python Code](https://peps.python.org/pep-0008/) y [PEP 257: Docstring Conventions](https://peps.python.org/pep-0257/). Consultado el 2026-12-05.
- Python, [doctest](https://docs.python.org/3/library/doctest.html) y [Glosario: docstring](https://docs.python.org/3/glossary.html). Consultado el 2026-12-05.
- pytest, [How to run doctests](https://docs.pytest.org/en/stable/how-to/doctest.html).
- ruff 0.17.6, [The Ruff Formatter](https://docs.astral.sh/ruff/formatter/), [Integrations (pre-commit)](https://docs.astral.sh/ruff/integrations/) y reglas [commented-out-code (ERA001)](https://docs.astral.sh/ruff/rules/commented-out-code/), [missing-todo-link (TD003)](https://docs.astral.sh/ruff/rules/missing-todo-link/), [undocumented-public-function (D103)](https://docs.astral.sh/ruff/rules/undocumented-public-function/) y [non-imperative-mood (D401)](https://docs.astral.sh/ruff/rules/non-imperative-mood/). Consultado el 2026-12-05.
