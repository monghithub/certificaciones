# Duck typing

## Objetivos de aprendizaje

- **2.3.3** Aprovechar el *duck typing* de Python.

## «Si grazna como un pato…»

En Python, para enviar un mensaje a un objeto basta con que **tenga ese método**. No hace falta que herede de ninguna clase concreta. Es el ***duck typing***: «si camina como un pato y grazna como un pato, es un pato».

```python
class Parcela:                 # no hereda de Figura
    def __init__(self, metros: int) -> None:
        self._metros = metros

    def nombre(self) -> str:
        return "parcela"

    def area(self) -> int:
        return self._metros


for f in [Rectangulo(3, 4), Parcela(120)]:
    print(f.nombre(), f.area())   # funciona: las dos tienen nombre() y area()
```

`Parcela` no es una `Figura`, pero el bucle funciona porque solo usa `nombre()` y `area()`. Si un objeto no tiene el método, el error llega al ejecutar esa línea: `AttributeError`.

## Y en Java

Java exige que el tipo declarado tenga el método antes de compilar. Para tratar igual a `Rectangulo` y a `Parcela`, las dos deben compartir un tipo: una superclase común o, mejor, una **interfaz** que ambas implementen. Las interfaces se ven en el módulo siguiente.

| | Python | Java |
|---|---|---|
| Qué hace falta para enviar `area()` | Que el objeto tenga `area()` al ejecutar | Que el tipo declarado tenga `area()` al compilar |
| Cómo se relacionan las clases | No hace falta relación | Superclase común o interfaz |
| Cuándo aparece el error | Al ejecutar, en esa línea | Al compilar |

## Duck typing con red: los protocolos

El duck typing es flexible, pero un error tipográfico solo aparece al ejecutar. Python ofrece una forma de **declarar** qué métodos se esperan sin obligar a heredar: los **protocolos** (`typing.Protocol`). Un verificador de tipos como `mypy` comprueba entonces, antes de ejecutar, que lo que pasas tiene esos métodos. Se ven en el módulo siguiente.

## EAFP frente a LBYL

El duck typing va con un estilo propio de Python:

- **LBYL** (*look before you leap*): comprobar antes. `if hasattr(f, "area"): f.area()`.
- **EAFP** (*easier to ask forgiveness than permission*): intentarlo y tratar el error. `try: f.area() except AttributeError: ...`.

La documentación de Python describe EAFP como el estilo habitual del lenguaje. En los dos casos, lo más frecuente es no comprobar nada: si el objeto no sirve, el error es útil.

## Puntos clave

- Duck typing: en Python basta con que el objeto tenga el método; su clase no importa.
- Clases sin relación pueden usarse igual si responden a los mismos mensajes.
- Java necesita un tipo común (superclase o interfaz) y lo comprueba al compilar.
- El riesgo del duck typing es que los errores aparecen al ejecutar; los protocolos permiten comprobarlos antes con un verificador de tipos.
- EAFP (intentar y tratar el error) es el estilo habitual de Python.

## Referencias

- Documentación de Python, glosario: [duck-typing](https://docs.python.org/3/glossary.html#term-duck-typing), [EAFP](https://docs.python.org/3/glossary.html#term-EAFP) y [LBYL](https://docs.python.org/3/glossary.html#term-LBYL).
- PEP 544, [Protocols: Structural subtyping](https://peps.python.org/pep-0544/).
