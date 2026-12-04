# Subclases y super

## Objetivos de aprendizaje

- **2.2.1** Definir subclases e inicializar la superclase con `super`.

## «Es un»

La **herencia** crea una clase nueva (la **subclase**) a partir de otra (la **superclase**). La subclase recibe sus atributos y métodos y puede añadir o cambiar los suyos. Expresa una relación **«es un»**: un responsable *es un* empleado.

```java pestaña
class Empleado {
    private final String nombre;
    protected final int sueldoBase;

    Empleado(String nombre, int sueldoBase) {
        this.nombre = nombre;
        this.sueldoBase = sueldoBase;
    }
}

class Responsable extends Empleado {          // extends: hereda de Empleado
    private final int complemento;

    Responsable(String nombre, int sueldoBase, int complemento) {
        super(nombre, sueldoBase);             // primero, la parte de Empleado
        this.complemento = complemento;
    }
}
```

```python pestaña
class Empleado:
    def __init__(self, nombre: str, sueldo_base: int) -> None:
        self._nombre = nombre
        self._sueldo_base = sueldo_base


class Responsable(Empleado):                   # entre paréntesis: hereda de Empleado
    def __init__(self, nombre: str, sueldo_base: int, complemento: int) -> None:
        super().__init__(nombre, sueldo_base)  # inicializa la parte de Empleado
        self._complemento = complemento
```

## Inicializar la superclase

Un objeto `Responsable` contiene también la parte de `Empleado`, y esa parte la inicializa el constructor de `Empleado`. Por eso la subclase llama primero a la superclase:

| | Java | Python |
|---|---|---|
| Llamada | `super(nombre, sueldoBase);` | `super().__init__(nombre, sueldo_base)` |
| Dónde | Obligatoriamente la primera sentencia del constructor | Donde quieras; lo normal es al principio |
| Si se omite | Java llama a `super()` sin argumentos; si la superclase no tiene ese constructor, no compila | No se ejecuta el `__init__` de la superclase y sus atributos no existen |

El olvido en Python es silencioso hasta que algo usa el atributo: `AttributeError: 'Responsable' object has no attribute '_nombre'`.

## Lo privado no se ve desde la subclase

En Java, la subclase hereda los campos `private` de la superclase pero **no puede usarlos** directamente: pasa por los métodos públicos o `protected`. En la práctica, `sueldoBase` es `protected` para que la subclase lo lea. En Python, la convención del guion bajo también vale para las subclases, aunque el lenguaje no lo impida.

## Una sola superclase

Una clase de Java hereda de **una sola** clase (puede cumplir varias interfaces, que se ven más adelante). Python admite herencia múltiple: `class C(A, B)`. Sus reglas y riesgos son materia del nivel Experto.

## Puntos clave

- La herencia expresa «es un»: la subclase es un caso particular de la superclase.
- Java hereda con `extends`; Python, con la superclase entre paréntesis.
- La subclase inicializa primero la superclase: `super(...)` en Java (primera sentencia) y `super().__init__(...)` en Python.
- En Python, olvidar `super().__init__` deja sin crear los atributos de la superclase.
- Java permite una sola superclase; Python, varias.

## Referencias

- dev.java, [Inheritance](https://dev.java/learn/language/oop/inheritance/).
- Oracle, [Using the Keyword super](https://docs.oracle.com/javase/tutorial/java/IandI/super.html).
- Documentación de Python, [Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance) y [`super`](https://docs.python.org/3/builtins/functions.html#super).
