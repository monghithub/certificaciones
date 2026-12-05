# Manejo de errores

## Objetivos de aprendizaje

- **6.1** Señalar los errores con excepciones en lugar de con códigos de retorno, y no devolver ni pasar `None` cuando significa «algo ha ido mal».
- **6.2** Lanzar excepciones con contexto y capturarlas en el nivel que puede hacer algo con ellas.
- **6.3** Aplicar *fail fast*: detectar los datos no válidos en cuanto entran y fallar de forma visible.
- **6.4** Representar errores como valores con un tipo `Result` y decidir cuándo conviene más que una excepción.
- **6.5** Liberar recursos con `with` en Python y *try-with-resources* en Java.

Los ejemplos siguen con la función de pedidos de las lecciones anteriores y se comprobaron con Python 3.12, ruff 0.17.6 y Java 21.

> | Técnica | Qué problema resuelve | La idea en una línea |
> |---|---|---|
> | [Excepciones](#excepciones-en-lugar-de-códigos-de-retorno) | El error se ignora sin querer | Un error que nadie captura para el programa |
> | [Sin `None` como error](#no-devolver-ni-pasar-none) | `None` viaja lejos y falla donde no se entiende | Lanzar una excepción con nombre o un caso especial |
> | [Contexto y nivel](#excepciones-con-contexto) | El mensaje no dice qué pasó ni dónde | Mensaje con datos, `from` y captura en la frontera |
> | [*Fail fast*](#fail-fast) | El error aparece lejos de su causa | Comprobar al entrar y fallar en el acto |
> | [`Result`](#errores-como-valores-el-tipo-result) | Errores esperados que hay que acumular | El error es un valor del tipo de retorno |
> | [`with`](#liberar-recursos-with-y-try-with-resources) | Ficheros o conexiones que quedan abiertos | El recurso se cierra pase lo que pase |

## Excepciones en lugar de códigos de retorno

Un **código de retorno** es un valor especial (`-1`, `0`, `False`) que una función devuelve para decir que algo ha fallado. El problema es que **quien llama puede no mirarlo**, y entonces el error se convierte en un dato. Esta versión del cálculo de una línea devuelve `-1` si la cantidad no es válida:

```python
from pedidos import IVA, IVA_GENERAL


def importe_linea(linea):
    if linea["cant"] <= 0:
        return -1  # código de error: cantidad no válida
    return linea["precio"] * linea["cant"] * IVA.get(linea["tipo"], IVA_GENERAL)


lineas = [
    {"tipo": "libro", "precio": 20, "cant": 1},
    {"tipo": "otro", "precio": 30, "cant": 0},
]
print(round(sum(importe_linea(linea) for linea in lineas), 2))
```

```text
19.8
```

El libro cuesta 20,80 € con IVA, y el pedido sale por 19,80: el `-1` se ha **restado** del total. No hay ningún aviso, y el fallo aparecerá semanas después en una factura.

Una **excepción** invierte el reparto: si nadie la captura, el programa se para y dice dónde. Ignorarla exige escribir código a propósito.

```python
class ErrorDePedido(Exception):
    """Datos de un pedido que no se pueden procesar."""


class LineaNoValida(ErrorDePedido):
    pass


def importe_linea(linea):
    if linea["cant"] <= 0:
        raise LineaNoValida(
            f"cantidad {linea['cant']} en {linea}: debe ser mayor que 0"
        )
    return linea["precio"] * linea["cant"] * IVA.get(linea["tipo"], IVA_GENERAL)
```

```text
errores.LineaNoValida: cantidad 0 en {'tipo': 'otro', 'precio': 30, 'cant': 0}: debe ser mayor que 0
```

Las excepciones propias heredan de `Exception`, como recomienda la documentación de Python, y no de `BaseException`, que reúne también `KeyboardInterrupt` y `SystemExit`. Una clase base del dominio (`ErrorDePedido`) permite capturar todos los errores de datos de un pedido de una vez.

| Situación | Opción |
|---|---|
| La función no puede cumplir su tarea con esos datos | Lanzar una excepción con nombre |
| El valor especial forma parte del resultado normal (`str.find` da `-1` si no encuentra) | Aceptable si está documentado, pero hay que comprobarlo siempre; mejor una alternativa que lance (`str.index`) |
| Lenguaje sin excepciones, como C | Código de error, comprobado en cada llamada |

## No devolver ni pasar None

`None` tiene el mismo problema que el `-1`, con una dificultad añadida: el fallo aparece **lejos** de su causa. Una búsqueda que devuelve `None` cuando no encuentra el cliente:

```python
from pedidos import total_pedido

CLIENTES = {"c1": {"vip": True, "pais": "ES"}}


def buscar_cliente(id_cliente):
    return CLIENTES.get(id_cliente)


def es_vip(id_cliente):
    return buscar_cliente(id_cliente)["vip"]


linea = {"tipo": "libro", "precio": 20, "cant": 1}
print(total_pedido([linea], buscar_cliente("c9"), 2))
print(es_vip("c9"))
```

```text
20.8
Traceback (most recent call last):
  ...
    return buscar_cliente(id_cliente)["vip"]
           ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
TypeError: 'NoneType' object is not subscriptable
```

Hay dos fallos distintos:

- **`es_vip` falla con un mensaje que no habla del problema.** `'NoneType' object is not subscriptable` no dice que el cliente `c9` no existe; hay que remontar la llamada para descubrirlo.
- **`total_pedido` no falla, y eso es peor.** En `total_pedido`, `cliente=None` ya significaba «pedido sin cliente, no se cobra envío». El cliente inexistente se cuela por esa puerta y el pedido sale sin gastos de envío. Un mismo `None` tiene dos significados: «sin cliente» y «no lo he encontrado».

Pasar `None` como argumento tiene el mismo riesgo: obliga a la función a adivinar qué quiere decir. La versión con excepción encadena el error original:

```python
class ClienteNoEncontrado(ErrorDePedido):
    pass


def buscar_cliente(id_cliente):
    try:
        return CLIENTES[id_cliente]
    except KeyError as err:
        raise ClienteNoEncontrado(
            f"no hay ningún cliente con id {id_cliente!r}"
        ) from err
```

Si el «sin cliente» es una regla de negocio, la refactorización *Introduce Special Case* (también llamada *Introduce Null Object*) la convierte en un objeto propio, como un `CLIENTE_ANONIMO` con su comportamiento, en lugar de un `None` que cada función tiene que interpretar.

| Situación | Opción |
|---|---|
| No encontrar algo es un error para quien llama | Lanzar una excepción con nombre (`ClienteNoEncontrado`) |
| No encontrar es un resultado normal y quien llama lo espera | Devolver `None` con el tipo anotado (`Cliente \| None`) para que se vea en la firma, como hace `dict.get` |
| El «vacío» tiene un comportamiento propio (cliente anónimo, lista vacía) | Un caso especial: un objeto o una colección vacía, no `None` |

## Excepciones con contexto

Un buen mensaje de error dice **qué** ha fallado, **con qué datos** y, si se puede, **qué se esperaba**. `ValueError("dato no válido")` obliga a depurar; `tipo_envio=3; se esperaba 1 o 2` no.

Cuando una excepción se lanza dentro de un `except`, `raise … from err` guarda la original como causa (`__cause__`). Python muestra las dos:

```text
Traceback (most recent call last):
  ...
KeyError: 'c9'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  ...
errores.ClienteNoEncontrado: no hay ningún cliente con id 'c9'
```

La regla B904 de ruff (`raise-without-from-inside-except`) avisa de un `raise` dentro de un `except` sin `from`. Con `from None` se oculta la causa a propósito, cuando no aporta nada. Desde Python 3.11, `err.add_note("…")` añade información a una excepción que ya existe antes de relanzarla.

## Capturar en el nivel adecuado

Una excepción se captura **donde se puede hacer algo con ella**: reintentar, usar otro valor con sentido o traducirla a una respuesta. En el resto de niveles se deja pasar. Capturarla «por si acaso» y seguir es lo mismo que el código de retorno ignorado:

```python
def total_seguro(lineas):
    try:
        return sum(importe_linea(linea) for linea in lineas)
    except Exception:
        return 0


def registrar(lineas):
    try:
        print(total_seguro(lineas))
    except:
        pass
```

Con su configuración por defecto, ruff 0.17.6 ya avisa de los tres problemas:

```text
$ ruff check --output-format concise frontera_mal.py
frontera_mal.py:7:12: BLE001 Do not catch blind exception: `Exception`
frontera_mal.py:14:5: E722 Do not use bare `except`
frontera_mal.py:14:5: S110 `try`-`except`-`pass` detected, consider logging the exception
Found 3 errors.
```

`except:` sin tipo captura incluso `KeyboardInterrupt`, así que ni Ctrl+C para el programa. `except Exception` captura también los fallos de programación (un `KeyError` por un nombre mal escrito) y los convierte en un total de 0 €.

En una aplicación, el sitio natural es la **frontera**: la capa que recibe la petición. Allí se traducen los errores de datos a una respuesta para el usuario, y los demás errores, que son fallos del programa, se dejan subir hasta el *framework*, que los registra y responde con un error interno.

```python
def atender_peticion(datos):
    try:
        comprobar_tipo_envio(datos["envio"])
        cliente = buscar_cliente(datos["cliente"])
        total = total_pedido(datos["lineas"], cliente, datos["envio"])
    except ErrorDePedido as err:
        return {"estado": 400, "error": str(err)}
    return {"estado": 200, "total": total}
```

```text
{'estado': 200, 'total': 23.26}
{'estado': 400, 'error': "no hay ningún cliente con id 'c9'"}
{'estado': 400, 'error': 'tipo_envio=3; se esperaba 1 o 2'}
```

```mermaid
flowchart TB
    subgraph APP["<b>Aplicación</b>"]
        FRONT["<b>Frontera</b><br/>atender_peticion"]
        CASO["<b>Cálculo</b><br/>total_pedido"]
        DOM["<b>Comprobaciones</b><br/>buscar_cliente, importe_linea"]
    end
    R400["<b>Respuesta 400</b><br/>mensaje para el usuario"]
    R500["<b>Error interno</b><br/>registro y aviso"]
    DOM -->|"lanza ErrorDePedido"| CASO
    CASO -->|"no captura: deja pasar"| FRONT
    FRONT -->|"captura ErrorDePedido"| R400
    FRONT -.->|"otros errores: fallos del programa"| R500
    class FRONT decision
    class CASO,DOM componente
    class R400 accion
    class R500 aviso
    class FRONT,DOM foco
```

```nodos
APP:
  titulo: Aplicación
  texto: Cada capa decide si puede hacer algo con el error. Si no puede, lo deja pasar.
FRONT:
  titulo: Frontera
  texto: Es la única capa que sabe cómo contestar al usuario. Captura los errores de datos (ErrorDePedido) y los traduce a una respuesta.
CASO:
  titulo: Cálculo
  texto: No tiene nada útil que hacer con un cliente inexistente, así que no captura. Un try/except aquí solo escondería el error.
DOM:
  titulo: Comprobaciones
  texto: Detectan el dato no válido en cuanto llega y lanzan una excepción con nombre y contexto, sin intentar arreglarlo.
  seccion: 34-codigo-limpio-y-refactorizacion/06-manejo-de-errores#fail-fast
R400:
  titulo: Respuesta 400
  texto: El mensaje de la excepción, con sus datos, le dice al usuario qué corregir.
R500:
  titulo: Error interno
  texto: Un KeyError o un TypeError son fallos del programa. Se dejan subir para que el framework los registre; capturarlos con except Exception los esconde.
  no_usar_cuando: No conviertas estos errores en un valor por defecto (un total de 0 €); pierdes la pista del fallo.
```

| Situación | Opción |
|---|---|
| La función no puede hacer nada útil con el error | No capturar: dejarlo subir |
| Frontera de la aplicación (petición HTTP, tarea, línea de órdenes) | Capturar los errores esperados y traducirlos a una respuesta |
| Hay que registrar y seguir con el resto (un lote de mil pedidos) | Capturar el tipo concreto, registrar con `logging.exception` y continuar con el siguiente |
| Cualquier error, sin saber cuál | No `except:` ni `except Exception: pass`; captura el tipo concreto |

## Fail fast

**Fallar pronto** (*fail fast*) es detectar un problema en cuanto aparece y parar de forma visible, en lugar de seguir con un valor por defecto. Jim Shore lo explicó en 2004 en la columna de diseño de *IEEE Software*: un sistema que intenta «arreglar» los problemas solo falla más tarde, de forma rara y lejos de la causa; uno que falla pronto es más fácil de depurar.

`total_pedido` acepta cualquier tipo de envío: el 1 es urgente y **todo lo demás**, estándar. Un `3` por error se cobra como estándar sin que nadie lo note:

```python
>>> linea = {"tipo": "libro", "precio": 20, "cant": 1}
>>> total_pedido([linea], {"vip": True, "pais": "ES"}, 3)
23.26
```

La comprobación va en la frontera, donde entran los datos:

```python
ESTANDAR = 2


class TipoEnvioDesconocido(ErrorDePedido):
    pass


def comprobar_tipo_envio(tipo_envio):
    if tipo_envio not in (URGENTE, ESTANDAR):
        raise TipoEnvioDesconocido(f"tipo_envio={tipo_envio!r}; se esperaba 1 o 2")
```

Ojo con la lección 3: rechazar el `3` **cambia el comportamiento**, porque antes se aceptaba. No es una refactorización; va en un paso aparte, con su prueba y, si hay clientes que ya envían otros valores, avisándoles.

**`assert` no sirve para validar datos.** Python no ejecuta los `assert` cuando se lanza con `-O`:

```python
def gastos(tipo_envio):
    assert tipo_envio in (1, 2), f"tipo de envío desconocido: {tipo_envio}"
    return 5 if tipo_envio == 1 else 3.5


print(gastos(3))
```

```text
$ python ej_assert.py
AssertionError: tipo de envío desconocido: 3
$ python -O ej_assert.py
3.5
```

`assert` sirve para comprobar suposiciones internas del programa mientras se desarrolla; los datos que llegan de fuera se validan con un `if` y una excepción. La regla S101 de ruff marca cualquier `assert`; en los ficheros de pruebas de pytest, donde `assert` es lo normal, se desactiva con `per-file-ignores`.

## Errores como valores: el tipo Result

Otra forma de señalar un error es **devolverlo como un valor**. Un tipo `Result` tiene dos variantes: `Ok`, con el valor, y `Err`, con el error. En Rust es el tipo estándar para los errores esperados y recuperables (`Result<T, E>`), y el operador `?` propaga el `Err` hacia arriba.

Python no trae un `Result`, pero dos `dataclass` y `match` (Python 3.10+) bastan para la idea:

```python
from dataclasses import dataclass

from pedidos import IVA, IVA_GENERAL


@dataclass(frozen=True)
class Ok:
    valor: float


@dataclass(frozen=True)
class Err:
    error: str


def importe_linea(linea) -> Ok | Err:
    if linea["cant"] <= 0:
        return Err(f"cantidad {linea['cant']}: debe ser mayor que 0")
    return Ok(linea["precio"] * linea["cant"] * IVA.get(linea["tipo"], IVA_GENERAL))


def revisar(lineas):
    total, errores = 0, []
    for numero, linea in enumerate(lineas, start=1):
        match importe_linea(linea):
            case Ok(valor):
                total += valor
            case Err(error):
                errores.append(f"línea {numero}: {error}")
    return round(total, 2), errores


lineas = [
    {"tipo": "libro", "precio": 20, "cant": 1},
    {"tipo": "otro", "precio": 30, "cant": 0},
    {"tipo": "comida", "precio": 8.5, "cant": -2},
]
print(revisar(lineas))
```

```text
(20.8, ['línea 2: cantidad 0: debe ser mayor que 0', 'línea 3: cantidad -2: debe ser mayor que 0'])
```

Con excepciones, la primera línea mala habría parado la revisión; con valores, el usuario ve **todos** los errores a la vez. Es el argumento de Martin Fowler en *Replacing Throwing Exceptions with Notification in Validations* (2014): una validación que falla es un resultado esperado, no algo excepcional. El tipo de retorno `Ok | Err` además deja el error a la vista en la firma.

El tema **Programación funcional** trata `Result` y su encadenamiento a fondo. Aquí basta con saber cuándo elegirlo:

| Situación | Opción |
|---|---|
| Error esperado que quien llama tiene que tratar (validar un formulario) | `Result` o una lista de errores |
| Hay que acumular varios errores antes de responder | `Result` o notificación, no excepciones |
| Error inesperado o que se trata lejos (base de datos caída) | Excepción |
| Lenguaje y equipo acostumbrados a excepciones (Python, Java) | Excepciones como norma; `Result` solo donde aporte, y sin mezclar los dos estilos en la misma capa |

En Python, la costumbre es **EAFP** (*easier to ask for forgiveness than permission*): intentar la operación y capturar la excepción, como hace `buscar_cliente` con el `KeyError`. Lo contrario, **LBYL** (*look before you leap*), comprueba antes con un `if`.

## Liberar recursos: with y try-with-resources

Un fichero, una conexión o un bloqueo hay que **liberarlos aunque haya un error**. En Python, `with` lo garantiza: al salir del bloque, por el final o por una excepción, el gestor de contexto cierra el recurso.

La prueba de caracterización de la lección 4 leía así lo esperado:

```python
datos = json.load(open("esperado.json"))
```

Funciona, pero deja el cierre del fichero en manos del recolector de basura. Python lo avisa en modo de desarrollo, y ruff, con la regla SIM115, activa por defecto:

```text
$ python -X dev ej_open.py
ej_open.py:3: ResourceWarning: unclosed file <_io.TextIOWrapper name='esperado.json' mode='r' encoding='UTF-8'>
$ ruff check --output-format concise ej_open.py
ej_open.py:3:19: SIM115 Use a context manager for opening files
```

```python
with open("esperado.json", encoding="utf-8") as f:
    datos = json.load(f)
```

En Java, el equivalente es *try-with-resources* (Java SE 7+). Cualquier objeto que implemente `AutoCloseable` se cierra al terminar el `try`, haya excepción o no:

```java
static long contarLineas(Path ruta) throws IOException {
    try (BufferedReader lector = Files.newBufferedReader(ruta)) {
        return lector.lines().count();
    }
}
```

| Situación | Opción |
|---|---|
| Ficheros, conexiones, bloqueos en Python | `with` |
| Recurso propio que hay que cerrar | Implementar el protocolo de contexto, o `contextlib.contextmanager` |
| Java | *try-with-resources* con un `AutoCloseable` |
| Limpieza que no es un recurso (restaurar un valor) | `try`/`finally`, sin `return` dentro del `finally` |

## Puntos clave

- Un código de retorno se ignora sin querer; el `-1` de `importe_linea` se restó del total sin avisar.
- Una excepción que nadie captura para el programa y dice dónde; ignorarla exige escribir código a propósito.
- `None` como error falla lejos de su causa o, peor, se confunde con otro significado, como el «sin cliente» de `total_pedido`.
- Un buen mensaje de error lleva los datos y lo que se esperaba; `raise … from err` conserva la causa.
- Se captura donde se puede hacer algo, normalmente en la frontera; `except:` y `except Exception: pass` esconden fallos, y ruff 0.17.6 los marca por defecto.
- Fallar pronto es comprobar los datos al entrar; añadir esa comprobación cambia el comportamiento y va en un paso aparte.
- `assert` desaparece con `python -O`: no valida datos de entrada.
- `Result` devuelve el error como valor y permite acumular errores esperados; las excepciones siguen siendo la norma para lo inesperado.
- `with` y *try-with-resources* cierran los recursos aunque haya una excepción.

## Referencias

- Python, [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) (tutorial), [Built-in Exceptions](https://docs.python.org/3/library/exceptions.html), [The raise statement y The assert statement](https://docs.python.org/3/reference/simple_stmts.html) y [Glosario: EAFP, LBYL y gestor de contexto](https://docs.python.org/3/glossary.html). Consultado el 2026-12-05.
- Jim Shore, [Fail Fast](https://martinfowler.com/ieeeSoftware/failFast.pdf), *IEEE Software*, 2004. Consultado el 2026-12-05.
- Martin Fowler, [Replacing Throwing Exceptions with Notification in Validations](https://martinfowler.com/articles/replaceThrowWithNotification.html) (2014). Consultado el 2026-12-05.
- Refactoring.com, [Introduce Special Case](https://refactoring.com/catalog/introduceSpecialCase.html). Consultado el 2026-12-05.
- Rust, [std::result](https://doc.rust-lang.org/std/result/). Consultado el 2026-12-05.
- Oracle, [The try-with-resources Statement](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html). Consultado el 2026-12-05.
- ruff 0.17.6, reglas [bare-except (E722)](https://docs.astral.sh/ruff/rules/bare-except/), [blind-except (BLE001)](https://docs.astral.sh/ruff/rules/blind-except/), [try-except-pass (S110)](https://docs.astral.sh/ruff/rules/try-except-pass/), [raise-without-from-inside-except (B904)](https://docs.astral.sh/ruff/rules/raise-without-from-inside-except/), [assert (S101)](https://docs.astral.sh/ruff/rules/assert/) y [open-file-with-context-handler (SIM115)](https://docs.astral.sh/ruff/rules/open-file-with-context-handler/).
