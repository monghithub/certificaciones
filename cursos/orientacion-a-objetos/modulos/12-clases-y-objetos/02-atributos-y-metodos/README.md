# Atributos y métodos

## Objetivos de aprendizaje

- **1.2.2** Definir atributos y métodos de instancia.

## Atributos: el estado

Los **atributos** guardan el estado de cada instancia. En Java se declaran en la clase, con su tipo, y se llaman campos (*fields*). En Python se crean al asignarlos sobre `self`, normalmente en `__init__`:

```java pestaña
class Cuenta {
    String titular;   // campo: cada instancia tiene el suyo
    int saldo;        // valor inicial por defecto: 0
}
```

```python pestaña
class Cuenta:
    def __init__(self, titular: str) -> None:
        self.titular = titular   # atributo de instancia
        self.saldo = 0
```

En Java, un campo sin valor inicial recibe el valor por defecto de su tipo (`0`, `false` o `null`). En Python no hay valores por defecto: un atributo no existe hasta que se le asigna un valor.

## Métodos: el comportamiento

Un **método** es una función definida en la clase que trabaja sobre una instancia concreta. Dentro del método, el objeto que lo ejecuta se llama `this` en Java (implícito) y `self` en Python (explícito, primer parámetro):

```java pestaña
class Cuenta {
    String titular;
    int saldo;

    void ingresar(int cantidad) {
        saldo += cantidad;          // equivale a this.saldo += cantidad
    }

    String describir() {
        return titular + " tiene " + saldo + " céntimos";
    }
}
```

```python pestaña
class Cuenta:
    def __init__(self, titular: str) -> None:
        self.titular = titular
        self.saldo = 0

    def ingresar(self, cantidad: int) -> None:
        self.saldo += cantidad      # self es obligatorio

    def describir(self) -> str:
        return f"{self.titular} tiene {self.saldo} céntimos"
```

Al llamar `ana.ingresar(1500)`, el lenguaje pasa `ana` como el objeto del método: en Java es `this`; en Python, `self`. Por eso el mismo método cambia el saldo de Ana y no el de Luis.

```mermaid
flowchart LR
    L["📞 <b>ana.ingresar(1500)</b>"] --> M["⚙️ <b>Método ingresar</b><br/>uno para toda la clase"]
    M -->|"this / self = ana"| A["💳 <b>Cuenta de Ana</b><br/>saldo 5000 → 6500"]
    class L accion
    class M proceso
    class A dato
```

```nodos
L:
  concepto: mensaje
M:
  concepto: metodo
  texto: El código del método está una sola vez en la clase; trabaja sobre el objeto que recibe el mensaje.
A:
  concepto: this-self
  texto: Dentro del método, this (Java) o self (Python) es la cuenta de Ana.
```

## Por qué Python pide `self`

En Python, `ana.ingresar(1500)` equivale a `Cuenta.ingresar(ana, 1500)`: el objeto se pasa como primer argumento. Es una decisión de diseño del lenguaje para que quede explícito qué es atributo (`self.saldo`) y qué es variable local (`saldo`). Olvidar `self.` es un error frecuente: `saldo += cantidad` dentro del método falla, porque `saldo` sería una variable local sin valor.

## Nombrar bien

- **Atributos:** sustantivos (`saldo`, `titular`, `encendida`).
- **Métodos:** verbos que expresan una acción del dominio (`ingresar`, `retirar`, `completar`) o una consulta (`describir`, `estaEncendida` / `esta_encendida`).

## Puntos clave

- Los atributos guardan el estado de cada instancia; los métodos, el comportamiento común.
- Java declara los campos con tipo y les da un valor por defecto; Python crea los atributos al asignarlos en `self`.
- El objeto que recibe el mensaje es `this` en Java (implícito) y `self` en Python (explícito).
- `ana.ingresar(1500)` equivale en Python a `Cuenta.ingresar(ana, 1500)`.
- Olvidar `self.` en Python crea una variable local en lugar de usar el atributo.

## Referencias

- dev.java, [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/).
- Documentación de Python, [Method Objects](https://docs.python.org/3/tutorial/classes.html#method-objects) y [Random Remarks](https://docs.python.org/3/tutorial/classes.html#random-remarks).
