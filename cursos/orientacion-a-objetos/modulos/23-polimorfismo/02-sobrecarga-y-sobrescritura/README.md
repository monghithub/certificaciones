# Sobrecarga y sobrescritura

## Objetivos de aprendizaje

- **2.3.2** Distinguir sobrecarga y sobrescritura, y qué ofrece Python en lugar de la sobrecarga.

## Dos ideas con nombre parecido

| | Sobrescritura (*overriding*) | Sobrecarga (*overloading*) |
|---|---|---|
| Qué es | La subclase redefine un método heredado con la **misma firma** | Varios métodos con el **mismo nombre y distintos parámetros** |
| Dónde | Entre superclase y subclase | En la misma clase (o heredados) |
| Quién elige | El **despacho dinámico**, al ejecutar, según la clase real | El **compilador**, al compilar, según los tipos declarados de los argumentos |
| Java | Sí | Sí |
| Python | Sí | No |

## Sobrecarga en Java

```java
class Escalador {
    String escalar(int factor)    { return "entero " + factor; }
    String escalar(String factor) { return "texto " + factor; }
}
```

El compilador elige con los **tipos declarados**, no con el objeto real. Este experimento lo muestra:

```java
static String f(Object o) { return "Object"; }
static String f(String s) { return "String"; }

Object o = "hola";
System.out.println(f(o) + " " + f("hola"));   // imprime: Object String
```

`o` contiene un `String`, pero está declarada como `Object`, así que el compilador elige `f(Object)`. Es la diferencia clave con la sobrescritura, donde manda la clase real.

## Python no tiene sobrecarga

En Python, definir dos métodos con el mismo nombre deja solo el último. Para «un método que acepta cosas distintas» hay varias alternativas:

| Necesidad | Alternativa en Python |
|---|---|
| Parámetros opcionales | Valores por defecto: `def escalar(self, factor=2)` |
| Número variable de argumentos | `*args` y `**kwargs` |
| Comportamiento distinto según el tipo del argumento | `functools.singledispatchmethod` |
| Formas distintas de construir | Métodos de clase de fábrica (`@classmethod`), que se ven en el módulo de identidad |

```python
from functools import singledispatchmethod

class Escalador:
    @singledispatchmethod
    def escalar(self, factor: object) -> str:
        raise TypeError(f"tipo no admitido: {type(factor).__name__}")

    @escalar.register
    def _(self, factor: int) -> str:
        return f"entero {factor}"

    @escalar.register
    def _(self, factor: str) -> str:
        return f"texto {factor}"
```

A diferencia de la sobrecarga de Java, `singledispatchmethod` elige **al ejecutar**, según la clase real del primer argumento después de `self`.

## Puntos clave

- Sobrescribir es redefinir un método heredado con la misma firma; lo elige el despacho dinámico al ejecutar.
- Sobrecargar es tener varios métodos con el mismo nombre y distintos parámetros; en Java lo elige el compilador con los tipos declarados.
- Por eso, en Java, `f(o)` con `Object o = "hola"` llama a `f(Object)`.
- Python no tiene sobrecarga: usa valores por defecto, `*args`, `singledispatchmethod` o métodos de fábrica.
- `singledispatchmethod` decide al ejecutar, según la clase real del argumento.

## Referencias

- Oracle, [Defining Methods](https://docs.oracle.com/javase/tutorial/java/javaOO/methods.html) (sobrecarga) y [Overriding and Hiding Methods](https://docs.oracle.com/javase/tutorial/java/IandI/override.html).
- Documentación de Python, [`functools.singledispatchmethod`](https://docs.python.org/3/library/functools.html#functools.singledispatchmethod).
