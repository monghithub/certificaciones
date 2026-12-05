# Clases, cohesión y revisión de código

## Objetivos de aprendizaje

- **8.1** Diseñar clases pequeñas y cohesivas, mirando qué atributos usa cada método.
- **8.2** Distinguir los objetos, que ocultan sus datos y ofrecen comportamiento, de las estructuras de datos, que exponen datos sin comportamiento, y elegir cada uno.
- **8.3** Aplicar la Ley de Deméter y *tell, don't ask* sin convertirlas en dogma.
- **8.4** Revisar código: qué mirar, cómo comentar y qué tamaño debe tener un cambio.
- **8.5** Preparar la revisión con una lista de comprobación y automatizar antes lo que no necesita a una persona.

Los ejemplos siguen con la función de pedidos y se comprobaron con Python 3.12 y pytest 9.2. La clase `Pedido` de esta lección pasa los 60 casos de la prueba de caracterización de la lección 4.

## Clases pequeñas y cohesivas

La **cohesión** mide cuánto tienen que ver entre sí los elementos de un módulo o una clase. El concepto viene del diseño estructurado de Larry Constantine (finales de los años sesenta) y se suele contraponer al acoplamiento: una cohesión alta suele ir con un acoplamiento bajo.

En una clase hay una forma práctica de verla: **qué atributos usa cada método**. Esta clase reúne todo lo que se hace con un pedido:

```python
import csv

from pedidos import total_pedido


class GestorPedidos:
    def __init__(self, lineas, cliente, tipo_envio, correo, ruta_csv):
        self.lineas = lineas
        self.cliente = cliente
        self.tipo_envio = tipo_envio
        self.correo = correo
        self.ruta_csv = ruta_csv

    def total(self):
        return total_pedido(self.lineas, self.cliente, self.tipo_envio)

    def confirmar(self):
        return f"Para: {self.correo}. Total: {self.total()} €"

    def exportar(self):
        with open(self.ruta_csv, "w", newline="", encoding="utf-8") as f:
            filas = (
                (linea["tipo"], linea["precio"], linea["cant"]) for linea in self.lineas
            )
            csv.writer(f).writerows(filas)
```

| Método | `lineas` | `cliente` | `tipo_envio` | `correo` | `ruta_csv` |
|---|---|---|---|---|---|
| `total` | sí | sí | sí | | |
| `confirmar` | (por `total`) | (por `total`) | (por `total`) | sí | |
| `exportar` | sí | | | | sí |

`correo` solo lo usa `confirmar` y `ruta_csv` solo `exportar`: son tres grupos de datos que viven juntos por casualidad. Cada grupo cambia por motivos distintos (las tarifas, la plantilla del correo, el formato del fichero), y para probar `total` hay que inventarse un correo y una ruta. Separados:

| Clase | Datos | Qué hace |
|---|---|---|
| `Pedido` | líneas, cliente, tipo de envío | Calcula el total |
| `ConfirmacionPorCorreo` | dirección de correo | Envía el total de un pedido |
| `ExportadorCsv` | ruta del fichero | Escribe las líneas de un pedido |

Una clase es **pequeña** por sus responsabilidades, no por sus líneas: una clase de 200 líneas con un solo propósito puede estar bien, y una de 30 con tres no. Dos señales rápidas: si el nombre necesita «Gestor», «Utilidades» o una «y», o si hay atributos que solo usa un método, la clase probablemente reúne cosas distintas.

El tema **Principios SOLID** explica el principio de responsabilidad única desde fuera: cuántos actores piden cambios en una clase. La cohesión lo mira desde dentro, y las dos vistas suelen señalar el mismo corte.

| Situación | Opción |
|---|---|
| Atributos que solo usa un método o un grupo de métodos | Extraer una clase con esos atributos y esos métodos |
| Clase «Utilidades» con funciones sin relación | Mover cada función a donde están sus datos, o a un módulo con nombre propio |
| Clase grande con un único propósito claro | Dejarla; partirla solo repartiría la lectura |
| Clase con un solo método y sin estado | En Python, una función suele bastar |

## Objetos y estructuras de datos

No todo lo que lleva `class` es lo mismo:

- Una **estructura de datos** expone sus datos y no tiene comportamiento propio. Las líneas de pedido del tema (diccionarios), un registro leído de un JSON o una `dataclass` son estructuras.
- Un **objeto** oculta sus datos y ofrece operaciones. Quien lo usa le pide resultados (`pedido.total()`) sin saber cómo los guarda.

```python
from dataclasses import dataclass

from pedidos import descuento_vip, gastos_de_envio, subtotal_con_iva


@dataclass(frozen=True)
class Direccion:
    calle: str
    pais: str


@dataclass(frozen=True)
class Cliente:
    nombre: str
    vip: bool
    direccion: Direccion


class Pedido:
    def __init__(self, lineas, cliente, tipo_envio):
        self._lineas = list(lineas)
        self._cliente = cliente
        self._tipo_envio = tipo_envio

    def pais_de_envio(self):
        return self._cliente.direccion.pais

    def total(self):
        importe = subtotal_con_iva(self._lineas)
        if self._cliente is None:
            return round(importe, 2)
        if self._cliente.vip:
            importe = descuento_vip(importe)
        importe += gastos_de_envio(importe, self.pais_de_envio(), self._tipo_envio)
        return round(importe, 2)
```

`Direccion` y `Cliente` son estructuras: datos con nombre, inmutables (`frozen=True`), sin reglas. `Pedido` es un objeto: el guion bajo de `_lineas` marca, por convención de Python, que sus datos son internos, y lo que ofrece son operaciones. Pasar de diccionarios a esta clase es una refactorización: la prueba de caracterización de la lección 4, adaptada para construir un `Pedido`, sigue dando 60 de 60.

Cada forma facilita un tipo de cambio distinto. Robert C. Martin lo trata en *Clean Code* (2008, capítulo 6) como una antisimetría entre datos y objetos:

| Cambio | Con estructuras y funciones | Con objetos |
|---|---|---|
| Añadir una operación nueva (calcular el peso) | Fácil: una función nueva; las estructuras no cambian | Hay que añadir un método a cada clase |
| Añadir un tipo nuevo (un pedido con suscripción) | Hay que tocar cada función que distingue tipos | Fácil: una clase nueva con sus métodos |

Lo que conviene evitar es el **híbrido**: una clase con atributos públicos que todo el mundo lee y modifica **y** además métodos con reglas. Tiene los inconvenientes de las dos formas. En Java, el equivalente de la `dataclass` inmutable es el `record`, pensado como «portador de datos» con campos `final`.

## La Ley de Deméter

La **Ley de Deméter** nació en 1987 en el proyecto Demeter de la Universidad Northeastern. Dice que un método solo debería llamar a métodos de:

- su propio objeto,
- sus parámetros,
- los objetos que crea,
- sus atributos.

Es decir, **no hablar con los desconocidos** que devuelven otros objetos. Se resume a menudo como «un solo punto»: `a.m().n()` la incumple. Esta función, fuera de `Pedido`, recibe un pedido que expone sus atributos (`lineas`, `cliente`, `tipo_envio`) y recorre su estructura interna para calcular el importe:

```python
def importe_a_cobrar(pedido):
    importe = subtotal_con_iva(pedido.lineas)
    if pedido.cliente.vip:
        importe = descuento_vip(importe)
    pais = pedido.cliente.direccion.pais
    return round(importe + gastos_de_envio(importe, pais, pedido.tipo_envio), 2)
```

`pedido.cliente.direccion.pais` ata a quien llama a tres clases: sabe que un pedido tiene un cliente, que el cliente tiene una dirección y que la dirección tiene un país. Ahora llega un cambio: **el pedido puede tener una dirección de entrega distinta de la del cliente**. Con la cadena, hay que buscar y cambiar cada sitio que la escribe. Con `pedido.pais_de_envio()`, solo cambia un método:

```python
    def pais_de_envio(self):
        if self._entrega is not None:
            return self._entrega.pais
        return self._cliente.direccion.pais
```

Para una clienta no VIP con dirección en España, el libro cuesta 24,30 € con envío estándar; con entrega en Francia pasa a 45,80 € (20,80 + 25 de envío internacional), y ningún código que usa `Pedido` ha cambiado.

La ley tiene límites:

- **En estructuras de datos importa poco.** `cliente.direccion.pais` sobre `dataclass` sin comportamiento es navegar datos; no hay reglas que se estén saltando. El problema aparece cuando la cadena atraviesa objetos para decidir algo fuera de ellos.
- **Las cadenas sobre valores no la incumplen en espíritu.** `texto.strip().lower().split()` encadena puntos, pero cada llamada devuelve un valor nuevo calculado a partir del anterior, no la estructura interna de otro objeto.
- **Aplicada al pie de la letra** obliga a escribir muchos métodos que solo delegan (`pedido.vip_del_cliente()`, `pedido.calle_del_cliente()`…). Si aparecen muchos, quizá la operación debería estar en otra clase.

## Tell, don't ask

***Tell, don't ask*** («di, no preguntes») propone no pedir datos a un objeto para decidir fuera, sino **decirle** que haga la operación. Martin Fowler la asocia a Andy Hunt y Dave Thomas, autores de *The Pragmatic Programmer*.

`importe_a_cobrar` es la versión de «preguntar»: pide las líneas, el cliente, si es VIP y el país, y decide fuera. La de «decir» es `pedido.total()`: los datos y las reglas que los usan quedan juntos. Las dos dan lo mismo (44,76 € para un libro de un VIP con envío a Francia), pero si mañana cambia la regla del descuento, `importe_a_cobrar` y cualquier copia suya hay que encontrarlas a mano.

Fowler matiza que él no la usa como regla. Lo que busca es poner juntos los datos y el comportamiento que los usa, y avisa del extremo contrario: eliminar todos los métodos de consulta. Un objeto puede dar información (`pais_de_envio()` es una consulta) sin dejar de ser un objeto.

| Situación | Opción |
|---|---|
| Código fuera de una clase que pide sus datos para aplicar sus reglas | Mover ese código a un método de la clase (*Move Function*) |
| Cadena de llamadas que atraviesa objetos (`a.b().c().d()`) | Un método en el primer objeto que dé lo que se necesita |
| Cadena sobre estructuras de datos sin reglas | Puede quedarse |
| Un informe que necesita datos de muchos objetos | Consultas, o una estructura de datos pensada para el informe |

## Revisar código

La **revisión de código** es leer el cambio de otra persona antes de integrarlo. Encuentra errores, pero sobre todo reparte el conocimiento y mantiene la salud del código. La guía pública de revisión de Google (*Google Engineering Practices*) es una buena referencia abierta; esta lección resume sus ideas principales.

**Cuándo aprobar.** Un cambio se aprueba cuando **mejora claramente la salud del código**, aunque no sea perfecto. No existe el código perfecto, solo código mejor. Bloquear un cambio útil por detalles de gusto frena al equipo sin mejorar nada.

**Qué mirar.** La guía enumera estos aspectos:

| Aspecto | Pregunta |
|---|---|
| Diseño | ¿Encaja en el sistema? ¿Es el sitio adecuado para este código? |
| Funcionalidad | ¿Hace lo que pretende? ¿Y los casos límite? |
| Complejidad | ¿Se entiende rápido? ¿Resuelve el problema de hoy o uno imaginado? |
| Pruebas | ¿Fallarían si el código se rompe? ¿Comprueban los límites? |
| Nombres y comentarios | ¿Los nombres dicen para qué sirve? ¿Los comentarios cuentan el porqué? |
| Estilo y documentación | ¿Sigue la guía del equipo? ¿Se ha actualizado la documentación? |

La guía pide leer **cada línea** escrita por una persona y mirar el contexto (el fichero entero, no solo el *diff*), y también **decir lo que está bien hecho**.

**Cómo comentar:**

- Sobre el **código**, no sobre la persona: «esta función hace dos consultas por línea; con una lista bastaría una» en lugar de «¿por qué has hecho esto así?».
- Explicar **por qué**: la práctica que se sigue o el riesgo que se evita.
- Marcar la **importancia**: *Nit:* para un detalle que se puede ignorar, *Optional* o *Consider* para una sugerencia, *FYI* para algo que no es de este cambio.
- Si algo no se entiende, lo mejor es que **el código** quede más claro, no una explicación en la herramienta de revisión, que el siguiente lector no verá.

**Tamaño del cambio.** Los cambios pequeños se revisan antes y mejor, introducen menos errores y se deshacen con menos riesgo. La guía de Google da una orientación: unas 100 líneas suele ser razonable y 1000 suele ser demasiado, aunque depende de cuántos ficheros toque. Y repite la regla de la lección 3: **la refactorización va en un cambio distinto** del arreglo o la funcionalidad nueva.

### Qué automatizar antes de la revisión

El tiempo de quien revisa es caro. Lo que una herramienta puede comprobar no debería llegarle:

```mermaid
flowchart LR
    CAM["<b>Cambio pequeño</b><br/>una sola idea"]
    subgraph AUTO["<b>Automático</b><br/>integración continua"]
        FMT["<b>Formato</b><br/>ruff format --check"]
        LINT["<b>Reglas</b><br/>ruff check"]
        PRU["<b>Pruebas</b><br/>pytest"]
    end
    subgraph HUM["<b>Persona</b>"]
        DIS["<b>Diseño y funcionalidad</b><br/>nombres, pruebas, porqués"]
    end
    DEC{"<b>¿Mejora la salud del código?</b>"}
    CAM --> FMT
    FMT --> LINT
    LINT --> PRU
    PRU --> DIS
    DIS --> DEC
    class CAM dato
    class FMT,LINT,PRU proceso
    class DIS actor
    class DEC decision
    class DIS,DEC foco
```

```nodos
CAM:
  titulo: Cambio pequeño
  texto: Una sola idea, sin mezclar refactorización con cambios de comportamiento. Unas 100 líneas suele ser un tamaño razonable.
  seccion: 34-codigo-limpio-y-refactorizacion/03-refactorizar-con-seguridad
AUTO:
  titulo: Comprobaciones automáticas
  texto: Se ejecutan en cada cambio y no se pueden saltar. Si fallan, el cambio no llega a la persona que revisa.
FMT:
  concepto: ruff
  seccion: 34-codigo-limpio-y-refactorizacion/07-comentarios-documentacion-y-formato
LINT:
  titulo: Reglas de ruff
  texto: Complejidad, números mágicos, excepciones capturadas a ciegas, código comentado. Lo configurado en pyproject.toml.
  seccion: 34-codigo-limpio-y-refactorizacion/05-medir-y-automatizar
PRU:
  titulo: Pruebas
  texto: Las de caracterización y las de los límites. Si fallan, no hay nada que revisar todavía.
  seccion: 34-codigo-limpio-y-refactorizacion/04-codigo-heredado
HUM:
  titulo: Revisión humana
  texto: Lo que ninguna herramienta juzga bien.
DIS:
  concepto: revision-de-codigo
DEC:
  titulo: Aprobar
  texto: Se aprueba si el cambio mejora claramente la salud del código, aunque no sea perfecto. Los detalles de gusto se marcan con «Nit:» y no bloquean.
```

Para lo que queda, una **lista de comprobación** corta evita olvidos. Esta reúne lo que ha visto el tema y deja fuera lo que ya comprueban las herramientas:

| Pregunta | Lección |
|---|---|
| ¿El cambio hace una sola cosa? ¿Mezcla refactorización con un cambio de comportamiento? | 3 |
| ¿Los nombres dicen para qué sirve cada cosa, sin números mágicos? | 1 |
| ¿Hay pruebas que fallarían si se rompe, incluidos los límites? | 4 y 5 |
| ¿Los errores se señalan con excepciones con contexto y se capturan donde se pueden tratar? | 6 |
| ¿Los comentarios cuentan el porqué y lo público tiene *docstring*? | 7 |
| ¿Las clases son cohesivas? ¿Hay código que pregunta datos a un objeto para decidir fuera? | 8 |

Una lista útil es corta y cambia: si un punto lo empieza a comprobar una herramienta, sale de la lista; si un error se repite en las revisiones, entra.

## Puntos clave

- La cohesión se ve en qué atributos usa cada método; atributos que solo usa un método señalan otra clase.
- Una clase es pequeña por sus responsabilidades, no por sus líneas; el tema Principios SOLID da la vista desde los actores.
- Las estructuras de datos exponen datos sin reglas; los objetos ocultan sus datos y ofrecen operaciones. El híbrido tiene los inconvenientes de los dos.
- Pasar de diccionarios a la clase `Pedido` fue una refactorización: 60 de 60 casos.
- La Ley de Deméter evita las cadenas que atraviesan objetos; con `pais_de_envio()`, la dirección de entrega cambió un solo método.
- *Tell, don't ask* lleva las reglas a donde están los datos, sin prohibir las consultas.
- Un cambio se aprueba si mejora claramente la salud del código; los detalles de gusto se marcan con *Nit:*.
- Los comentarios de revisión hablan del código, explican el porqué y marcan su importancia.
- Los cambios pequeños se revisan mejor; unas 100 líneas es razonable y 1000 suele ser demasiado.
- El formato, las reglas y las pruebas se comprueban antes, en la integración continua; la persona revisa el diseño.

## Referencias

- Wikipedia, [Cohesion (computer science)](https://en.wikipedia.org/wiki/Cohesion_(computer_science)) y [Law of Demeter](https://en.wikipedia.org/wiki/Law_of_Demeter). Consultado el 2026-12-05.
- Martin Fowler, [Tell Don't Ask](https://martinfowler.com/bliki/TellDontAsk.html) (2013). Consultado el 2026-12-05.
- Refactoring.com, [Extract Class](https://refactoring.com/catalog/extractClass.html) y [Move Function](https://refactoring.com/catalog/moveFunction.html).
- Robert C. Martin, *Clean Code: A Handbook of Agile Software Craftsmanship*, Prentice Hall, 2008, capítulo 6, y [Classes vs. Data Structures](https://blog.cleancoder.com/uncle-bob/2019/06/16/ObjectsAndDataStructures.html) (2019). Consultado el 2026-12-05.
- Python, [dataclasses](https://docs.python.org/3/library/dataclasses.html). Oracle, [Record Classes (Java 21)](https://docs.oracle.com/en/java/javase/21/language/records.html). Consultado el 2026-12-05.
- Google Engineering Practices, [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html), [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) y [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html). Consultado el 2026-12-05.
