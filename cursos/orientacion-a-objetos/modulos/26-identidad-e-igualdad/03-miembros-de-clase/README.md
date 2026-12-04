# Atributos y métodos de clase

## Objetivos de aprendizaje

- **2.6.3** Usar atributos y métodos de clase (estáticos).

## De la clase, no de cada instancia

Hasta ahora cada atributo pertenecía a una instancia: cada cuenta tiene su saldo. A veces un dato o una operación pertenece a **la clase entera**: cuántos objetos se han creado, una constante, o una forma de construir objetos.

```java pestaña
class Dinero {
    private static int creados = 0;       // uno para toda la clase

    Dinero(int centimos, String moneda) {
        // ...
        creados++;
    }

    static int creados() {                 // se llama sobre la clase: Dinero.creados()
        return creados;
    }
}
```

```python pestaña
class Dinero:
    creados = 0                            # atributo de clase: uno para toda la clase

    def __init__(self, centimos: int, moneda: str) -> None:
        # ...
        Dinero.creados += 1

    @classmethod
    def total_creados(cls) -> int:         # recibe la clase: Dinero.total_creados()
        return cls.creados
```

| | Java | Python |
|---|---|---|
| Atributo de clase | `static int creados` | Asignado en el cuerpo de la clase: `creados = 0` |
| Método que no necesita instancia ni clase | `static` | `@staticmethod` (sin `self` ni `cls`) |
| Método que recibe la clase | — | `@classmethod` (recibe `cls`) |
| Constante | `static final int MAXIMO = 3;` | Convención: `MAXIMO = 3` en mayúsculas |

## Una trampa de Python

`self.creados += 1` dentro de `__init__` **no** sube el contador de la clase: crea un atributo de instancia `creados` que tapa al de la clase. Para cambiar el de la clase hay que escribir `Dinero.creados` (o `type(self).creados`).

## Métodos de fábrica

Un uso muy habitual de los métodos de clase es ofrecer **otras formas de construir** un objeto con un nombre que explica cuál:

```java pestaña
static Dinero euros(int euros) {
    return new Dinero(euros * 100, "EUR");
}

Dinero cinco = Dinero.euros(5);
```

```python pestaña
@classmethod
def euros(cls, euros: int) -> "Dinero":
    return cls(euros * 100, "EUR")

cinco = Dinero.euros(5)
```

En Python es la alternativa a la sobrecarga de constructores; en Java, un complemento con nombres más claros que varios constructores con parámetros parecidos.

## Con moderación

Un atributo de clase que cambia (como el contador) es **estado compartido**: todos los objetos lo ven y cualquiera puede alterarlo, igual que una variable global. Úsalo para constantes y métodos de fábrica; para contadores y cachés, con cuidado.

## Puntos clave

- Un miembro de clase pertenece a la clase entera, no a cada instancia.
- Java usa `static`; Python, atributos en el cuerpo de la clase, `@staticmethod` y `@classmethod`.
- En Python, `self.x += 1` sobre un atributo de clase crea uno de instancia: usa `Clase.x`.
- Los métodos de fábrica (`Dinero.euros(5)`) dan nombres claros a otras formas de construir.
- Un atributo de clase que cambia es estado compartido: úsalo con moderación.

## Referencias

- Oracle, [Understanding Class Members](https://docs.oracle.com/javase/tutorial/java/javaOO/classvars.html).
- Documentación de Python, [Class and Instance Variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables), [`classmethod`](https://docs.python.org/3/builtins/functions.html#classmethod) y [`staticmethod`](https://docs.python.org/3/builtins/functions.html#staticmethod).
