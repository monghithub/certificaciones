# Constructores

## Objetivos de aprendizaje

- **1.2.3** Inicializar objetos con constructores.

## Nacer en un estado válido

Una cuenta sin titular no tiene sentido. El **constructor** es el código que se ejecuta al crear el objeto y le da un estado inicial válido desde el primer momento, en lugar de crearlo vacío y confiar en que alguien rellene los datos después.

```java pestaña
class Cuenta {
    private final String titular;
    private int saldo;

    // se llama como la clase y no tiene tipo de retorno
    Cuenta(String titular, int saldoInicial) {
        this.titular = titular;   // this distingue el campo del parámetro
        this.saldo = saldoInicial;
    }
}

Cuenta ana = new Cuenta("Ana", 5000);
```

```python pestaña
class Cuenta:
    def __init__(self, titular: str, saldo_inicial: int = 0) -> None:
        self.titular = titular
        self.saldo = saldo_inicial

ana = Cuenta("Ana", 5000)
```

- **Java:** el constructor se llama como la clase y no declara tipo de retorno. Si una clase no define ninguno, Java añade uno sin parámetros.
- **Python:** el método especial `__init__` inicializa el objeto que el lenguaje acaba de crear. Recibe `self` y los argumentos de la llamada.

## Varias formas de crear un objeto

A veces conviene crear una cuenta con saldo inicial y otras veces sin él. Cada lenguaje lo resuelve a su manera:

```java pestaña
class Cuenta {
    private final String titular;
    private int saldo;

    Cuenta(String titular, int saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial;
    }

    Cuenta(String titular) {
        this(titular, 0);   // sobrecarga: otro constructor que delega en el primero
    }
}
```

```python pestaña
class Cuenta:
    # Python no admite dos __init__: un valor por defecto cubre los dos casos
    def __init__(self, titular: str, saldo_inicial: int = 0) -> None:
        self.titular = titular
        self.saldo = saldo_inicial
```

| Necesidad | Java | Python |
|---|---|---|
| Parámetro opcional | Otro constructor (sobrecarga) que llama al principal con `this(...)` | Valor por defecto en `__init__` |
| Creaciones muy distintas | Varios constructores o un método estático de fábrica | Un método de clase de fábrica (`@classmethod`), que se ve en el nivel Básico |

En Python, si defines dos `__init__`, el segundo **sustituye** al primero sin aviso: la clase solo conserva la última definición.

## Qué no hacer en un constructor

- **Trabajo lento o arriesgado:** conectarse a una red o leer ficheros grandes. El constructor debería solo dejar el objeto listo.
- **Objetos a medias:** si falta un dato obligatorio, es mejor fallar al construir (lanzar una excepción) que crear un objeto inválido. Las excepciones se ven en el nivel Medio.

## Puntos clave

- El constructor da al objeto un estado inicial válido al crearlo.
- En Java se llama como la clase y no tiene tipo de retorno; en Python es `__init__`.
- `this.titular = titular` (Java) y `self.titular = titular` (Python) distinguen el atributo del parámetro.
- Java permite varios constructores (sobrecarga) y encadenarlos con `this(...)`; Python usa valores por defecto.
- En Python, un segundo `__init__` reemplaza al primero.

## Referencias

- dev.java, [Calling Methods and Constructors](https://dev.java/learn/language/oop/classes-objects/calling-methods-constructors/).
- Documentación de Python, [`object.__init__`](https://docs.python.org/3/reference/datamodel.html#object.__init__).
