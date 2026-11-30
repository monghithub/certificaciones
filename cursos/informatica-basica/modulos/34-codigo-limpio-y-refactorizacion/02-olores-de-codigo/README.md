# Olores de código

## Objetivos de aprendizaje

- **2.1** Definir qué es un olor de código y explicar por qué es una señal y no un error.
- **2.2** Reconocer los olores más frecuentes en una función.
- **2.3** Detectar olores con las reglas de ruff y saber qué no detecta.
- **2.4** Asociar cada olor con la refactorización que lo corrige.

## Qué es un olor

Un **olor de código** es, según Martin Fowler, «una indicación superficial que suele corresponder a un problema más profundo del sistema». El término lo acuñó Kent Beck mientras ayudaba a Fowler con su libro *Refactoring*.

La definición tiene dos matices:

- Un olor **se ve rápido**: una función de cien líneas, un nombre de una letra, el mismo cálculo copiado tres veces. No hace falta entender el programa para notarlo.
- Un olor **no es un error**. Es una invitación a mirar más de cerca. A veces hay un problema detrás, y a veces la función larga es la forma más clara de escribir ese código.

```mermaid
flowchart LR
    OL["<b>Olor</b><br/>se ve rápido"]
    DEC{"<b>¿Hay un problema detrás?</b>"}
    DEJ["<b>Dejarlo</b><br/>y seguir"]
    REF["<b>Refactorizar</b><br/>en pasos pequeños"]
    PRU["<b>Pruebas en verde</b><br/>tras cada paso"]
    OL --> DEC
    DEC -->|no| DEJ
    DEC -->|sí| REF
    REF --> PRU
    class OL idea
    class DEC decision
    class DEJ accion
    class REF proceso
    class PRU accion
    class OL,DEC foco
```

```nodos
OL:
  concepto: olor-de-codigo
DEC:
  titulo: Mirar más de cerca
  texto: El olor es una pista. Hay que comprobar si de verdad dificulta entender o cambiar el código.
DEJ:
  titulo: Dejarlo
  texto: Una función larga que se lee de corrido, o un número que solo se usa una vez y se entiende por el contexto, pueden quedarse como están.
REF:
  concepto: refactorizacion
  seccion: 34-codigo-limpio-y-refactorizacion/03-refactorizar-con-seguridad
PRU:
  titulo: Pruebas en verde
  texto: Sin pruebas que comprueben el comportamiento, refactorizar es arriesgado. Con código heredado, primero van las pruebas de caracterización.
  seccion: 34-codigo-limpio-y-refactorizacion/04-codigo-heredado
```

## Los olores de calc

Volviendo a la función de la lección 1, se ven casi todos los olores habituales:

| Olor | Cómo se ve | En calc |
|---|---|---|
| Nombres crípticos | Hay que leer el cuerpo para saber qué es cada cosa | `p`, `c`, `t`, `tot`, `i` |
| Números mágicos | Literales con significado de negocio sin nombre | `1.04`, `1.10`, `1.21`, `100`, `50`, `t == 1` |
| Código duplicado | La misma expresión repetida con pequeñas variaciones | `tot = tot + i["precio"] * i["cant"] * …`, tres veces |
| Condicionales anidados | Varios niveles de `if` y `else` dentro de otros | Hasta cinco niveles de sangría en el cálculo del envío |
| Función larga | Hace varias cosas a la vez | IVA, descuento VIP y envío en 28 líneas |
| Comentario que tapa | El comentario dice lo que debería decir el nombre | `# calcula el total` |
| Obsesión por primitivos | Conceptos del negocio como tipos básicos | El cliente es un diccionario, el tipo de envío un entero y el dinero un `float` |

Fuera de `calc` hay otros olores frecuentes:

| Olor | Cómo se ve |
|---|---|
| Lista larga de parámetros | `crear_pedido(cliente, calle, numero, ciudad, cp, pais, urgente, nota)` |
| Envidia de características | Una función usa más los datos de otro objeto que los suyos |
| Clase grande | Una clase con decenas de métodos y atributos sin relación entre sí |

**El dinero en `float`.** `0.1 + 0.2` da `0.30000000000000004` en Python, y en importes eso acaba en céntimos de diferencia. Para dinero se usa `Decimal`. Pero cambiar `float` por `Decimal` en `calc` puede cambiar algún resultado redondeado: eso **no es una refactorización**, es un arreglo, y va en un paso aparte con sus propias pruebas. En este tema se mantiene el `float` para no cambiar el comportamiento.

## Lo que ve ruff y lo que no

ruff es un *linter* de Python que reúne reglas de varias herramientas. Con ruff 0.17.6, las reglas de complejidad y de comparaciones **no están activadas por defecto**: con la configuración por defecto, `ruff check` sobre `calc` responde `All checks passed!`. Activándolas:

```text
$ ruff check --output-format concise --select E711,E712,C901,PLR0912,PLR2004 pedidos_original.py
pedidos_original.py:1:5: C901 `calc` is too complex (11 > 10)
pedidos_original.py:1:5: PLR0912 Too many branches (15 > 12)
pedidos_original.py:11:13: E711 Comparison to `None` should be `cond is not None`
pedidos_original.py:12:12: E712 Avoid equality comparisons to `True`; use `c["vip"]:` for truth checks
pedidos_original.py:13:22: PLR2004 Magic value used in comparison, consider replacing `100` with a constant variable
pedidos_original.py:26:26: PLR2004 Magic value used in comparison, consider replacing `50` with a constant variable
Found 6 errors.
2 unsafe fixes available with `--fix --unsafe-fixes`.
```

| Regla | Qué detecta | Umbral por defecto |
|---|---|---|
| C901 | Complejidad ciclomática alta (lección 5) | 10 |
| PLR0912 | Demasiadas ramas | 12 |
| PLR2004 | Números mágicos **en comparaciones** | Ignora 0, 1, -1, 0.0, 1.0, -1.0, `""` y `"__main__"`, y por defecto cualquier cadena o *bytes* (`allow-magic-value-types`) |
| E711 | Comparar con `None` usando `==` o `!=` | — |
| E712 | Comparar con `True` o `False` usando `==` | — |

Igual de importante es lo que **no** ve:

- No avisa de `1.04` ni de `1.21`, porque no están en una comparación.
- No avisa de `t == 1`, porque el 1 está en la lista de valores que ignora, ni de `"ES"`, porque por defecto ignora las cadenas.
- No sabe que `p` y `c` son malos nombres, ni que hay código duplicado, ni que la función mezcla tres decisiones.

Un *linter* encuentra olores mecánicos. Los que dependen del significado los encuentra una persona que lee el código.

## De cada olor a su refactorización

El catálogo de Fowler da a cada olor una o varias refactorizaciones con nombre:

| Olor | Refactorización |
|---|---|
| Función larga, comentario que tapa | Extraer función (*Extract Function*) |
| Condicionales anidados | Sustituir condicionales anidados por cláusulas de guarda (*Replace Nested Conditional with Guard Clauses*) |
| Números mágicos | Sustituir el literal mágico (*Replace Magic Literal*) por una constante |
| Lista larga de parámetros | Introducir un objeto parámetro (*Introduce Parameter Object*) |
| Obsesión por primitivos | Sustituir el primitivo por un objeto (*Replace Primitive with Object*) |
| Envidia de características | Mover la función (*Move Function*) a donde están los datos |
| Código duplicado | Extraer función, o una tabla si solo cambian los datos |

En `calc`, la duplicación del IVA desaparece con una tabla: `IVA.get(linea["tipo"], IVA_GENERAL)` sustituye a los tres `if`. Cómo se aplican estas refactorizaciones sin romper nada es el tema de la lección 3.

## Puntos clave

- Un olor es una señal superficial que suele apuntar a un problema más profundo; no es un error.
- Ante un olor, se mira si hay un problema real; a veces lo mejor es dejar el código como está.
- calc tiene nombres crípticos, números mágicos, duplicación, condicionales anidados y obsesión por primitivos.
- Cambiar float por Decimal arregla un problema, pero cambia el comportamiento: no es una refactorización.
- En ruff 0.17.6, las reglas de complejidad, números mágicos y comparaciones con None o True hay que activarlas.
- PLR2004 solo mira comparaciones e ignora valores comunes como 0 y 1.
- Un linter no detecta malos nombres ni responsabilidades mezcladas.
- Cada olor tiene refactorizaciones con nombre en el catálogo de Fowler.

## Referencias

- Martin Fowler, [Code Smell](https://martinfowler.com/bliki/CodeSmell.html).
- Refactoring.com, [catálogo de refactorizaciones](https://refactoring.com/catalog/): [Extract Function](https://refactoring.com/catalog/extractFunction.html), [Replace Nested Conditional with Guard Clauses](https://refactoring.com/catalog/replaceNestedConditionalWithGuardClauses.html), [Introduce Parameter Object](https://refactoring.com/catalog/introduceParameterObject.html), [Replace Primitive with Object](https://refactoring.com/catalog/replacePrimitiveWithObject.html) y [Move Function](https://refactoring.com/catalog/moveFunction.html).
- ruff, reglas [complex-structure (C901)](https://docs.astral.sh/ruff/rules/complex-structure/), [too-many-branches (PLR0912)](https://docs.astral.sh/ruff/rules/too-many-branches/), [magic-value-comparison (PLR2004)](https://docs.astral.sh/ruff/rules/magic-value-comparison/), [none-comparison (E711)](https://docs.astral.sh/ruff/rules/none-comparison/) y [true-false-comparison (E712)](https://docs.astral.sh/ruff/rules/true-false-comparison/).
