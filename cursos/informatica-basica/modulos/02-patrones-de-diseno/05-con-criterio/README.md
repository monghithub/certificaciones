# Patrones con criterio

## Objetivos de aprendizaje

- **5.1** Reconocer cuándo una característica del lenguaje sustituye a un patrón.
- **5.2** Detectar el abuso de patrones y los antipatrones más comunes.
- **5.3** Introducir un patrón a partir de un problema real, mediante refactorización.

## El lenguaje se come patrones

En 1996, Peter Norvig mostró que **16 de los 23 patrones** de la GoF se simplifican o desaparecen en lenguajes como Lisp o Dylan, que tienen funciones de primera clase, macros o tipado dinámico. Un patrón es, a menudo, la forma de suplir algo que el lenguaje no ofrece. Desde entonces, Java y Python han incorporado muchas de esas características:

| Patrón | Característica que lo simplifica | Ejemplo |
|---|---|---|
| Strategy, Command | Funciones de primera clase y lambdas | `Comparator.comparing(...)`, `lambda i: i * 0.9` |
| Iterator | Bucles `for-each` y generadores | `for x in coleccion`, `yield` |
| Observer | Funciones como suscriptores, flujos reactivos | `List<Consumer<T>>` |
| Template Method | Funciones pasadas como parámetro | Un método que recibe el paso variable como lambda |
| Singleton | Módulos (Python) o contenedores de inyección | Una variable de módulo, un *bean* de Spring |
| Decorator (de funciones) | Decoradores de Python | `@functools.cache` |

Conocer el patrón sigue siendo útil para **reconocerlo y nombrarlo**, aunque se escriba en dos líneas.

## Abuso de patrones

| Síntoma | Por qué es un problema |
|---|---|
| `FabricaDeFabricasDeEstrategias` para una sola variante | Complejidad sin variación que la justifique (YAGNI) |
| Singleton para tener acceso global cómodo | Estado global, dependencias ocultas, pruebas difíciles |
| Patrones aplicados «porque sí» en el primer día | Se diseña para problemas imaginarios |
| Un patrón distinto en cada clase para practicar | El código se vuelve difícil de leer para el equipo |

Un **antipatrón** es una solución que parece buena pero suele empeorar las cosas. Algunos clásicos: el **objeto dios** (una clase que lo sabe y lo hace todo), el **código espagueti**, el **martillo de oro** (usar la misma herramienta o patrón para todo) y el uso indiscriminado de **Singleton**.

## Llegar al patrón refactorizando

El camino recomendable no es empezar por el patrón, sino por el **problema**:

1. Escribe la solución directa.
2. Cuando aparezca un síntoma (un `switch` repetido, una subclase por combinación, una interfaz incompatible), identifica el patrón que lo resuelve.
3. Refactoriza hacia él con pruebas que protejan el comportamiento.

Así, cada patrón del código tiene una razón visible, y el equipo entiende por qué está ahí.

## Puntos clave

- Norvig mostró en 1996 que 16 de los 23 patrones se simplifican o desaparecen en lenguajes más expresivos.
- Lambdas, `for-each`, generadores y decoradores de Python absorben buena parte del catálogo.
- Conocer el patrón sigue sirviendo para reconocerlo y nombrarlo.
- Los patrones aplicados sin un problema real son sobreingeniería; Singleton es el abuso más común.
- Lo recomendable es llegar al patrón refactorizando desde un síntoma concreto.

## Referencias

- Peter Norvig, [Design Patterns in Dynamic Languages](https://norvig.com/design-patterns/) (1996).
- Wikipedia, [Anti-pattern](https://en.wikipedia.org/wiki/Anti-pattern).
- Martin Fowler, [Yagni](https://martinfowler.com/bliki/Yagni.html).
