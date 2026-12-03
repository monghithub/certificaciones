# Si sabe hacerlo, vale

## Lo que vas a aprender

- **2.3.3** Usar objetos que «saben hacerlo» aunque no sean de la misma familia (*duck typing*).

## El pato que quería tocar en la orquesta

En una orquesta hay un tambor, una flauta y una guitarra. Los tres son instrumentos y saben `tocar()`. Un día llega un pato que también sabe hacer ruido: «¡Cuac!». ¿Puede tocar en la orquesta?

## Python: si sabe hacerlo, vale

Python no pregunta de qué familia eres. Solo comprueba, en el momento, que sabes hacer lo que te piden. Si el pato tiene un método `tocar()`, puede estar en la orquesta, aunque no sea un instrumento.

```python
class Tambor:
    def tocar(self) -> str:
        return "¡Pom, pom!"


class Pato:
    def tocar(self) -> str:
        return "¡Cuac!"


for musico in [Tambor(), Pato()]:
    print(musico.tocar())
```

```text
¡Pom, pom!
¡Cuac!
```

Hay un dicho en inglés: «si camina como un pato y hace cuac como un pato, es un pato». Por eso los programadores lo llaman *duck typing*. *Duck* significa «pato».

## Java: primero dime de qué familia eres

Java es más estricto. Antes de ejecutar nada, comprueba que en una lista de `Instrumento` solo hay instrumentos. Un `Pato` que no es hijo de `Instrumento` no entra, aunque tenga un método `tocar()`:

```text
Main.java:14: error: incompatible types: inference variable E has incompatible bounds
    List<Instrumento> orquesta = List.of(new Pato());
                                        ^
```

El mensaje sigue con más líneas, pero lo importante es *incompatible types*: «tipos que no encajan». Para Java, un pato no es un instrumento.

¿Cómo puede entrar el pato en Java? Con una **lista de promesas**: una forma de decir «yo sé tocar» sin ser de la familia de los instrumentos. Lo verás en el módulo siguiente.

## Ventajas y cuidado

| | Python (*duck typing*) | Java (familias y promesas) |
|---|---|---|
| Ventaja | Muy flexible: vale cualquiera que sepa hacerlo | Los errores salen antes de ejecutar |
| Cuidado | Si alguien no sabe hacerlo, el error sale al ejecutar | Hay que decir antes quién sabe hacer qué |

En Python, si metes en la orquesta algo **sin** `tocar()`, el programa se para al llegar a él. El error es un `AttributeError`.

## Para recordar

- Python acepta cualquier objeto que sepa hacer lo que se le pide: es el *duck typing*.
- Java comprueba antes de ejecutar que cada objeto es de la familia correcta.
- En Java, un objeto de otra familia no entra aunque tenga el método.
- El módulo siguiente enseña las promesas, que lo permiten en Java.

## Para saber más

- Glosario de Python, [duck-typing](https://docs.python.org/3/glossary.html#term-duck-typing) (en inglés).
- dev.java, [Polymorphism](https://dev.java/learn/language/oop/inheritance/polymorphism/) (en inglés).
