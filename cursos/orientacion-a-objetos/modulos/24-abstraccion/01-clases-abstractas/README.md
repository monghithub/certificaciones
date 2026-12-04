# Clases abstractas

## Objetivos de aprendizaje

- **2.4.1** Definir clases abstractas (`abstract`, `abc`).

## Una clase que no se instancia

A veces una superclase solo tiene sentido como base: no existe «un canal» a secas, existen el correo y el SMS. Una **clase abstracta**:

- **no se puede instanciar**;
- puede tener código común (atributos y métodos completos);
- puede dejar **métodos abstractos**, sin cuerpo, que cada subclase concreta está obligada a implementar.

```java pestaña
abstract class CanalConRegistro {
    private int enviados = 0;

    public final String enviar(String destino, String texto) {   // código común
        enviados++;
        return "#" + enviados + " " + entregar(destino, texto);
    }

    protected abstract String entregar(String destino, String texto);  // hueco
}

class Correo extends CanalConRegistro {
    @Override
    protected String entregar(String destino, String texto) {
        return "correo a " + destino + ": " + texto;
    }
}
```

```python pestaña
from abc import ABC, abstractmethod

class CanalConRegistro(ABC):
    def __init__(self) -> None:
        self._enviados = 0

    def enviar(self, destino: str, texto: str) -> str:            # código común
        self._enviados += 1
        return f"#{self._enviados} {self._entregar(destino, texto)}"

    @abstractmethod
    def _entregar(self, destino: str, texto: str) -> str: ...     # hueco


class Correo(CanalConRegistro):
    def _entregar(self, destino: str, texto: str) -> str:
        return f"correo a {destino}: {texto}"
```

Este reparto (la superclase fija los pasos y las subclases rellenan uno) se conoce como patrón **método plantilla**, que se ve en el nivel Medio.

## Qué pasa si se intenta instanciar

| | Java | Python |
|---|---|---|
| `new CanalConRegistro()` / `CanalConRegistro()` | No compila: `CanalConRegistro is abstract; cannot be instantiated` | Falla al ejecutar: `TypeError: Can't instantiate abstract class CanalConRegistro without an implementation for abstract method '_entregar'` |
| Subclase que no implementa el método abstracto | No compila, salvo que también se declare `abstract` | Falla al instanciar la subclase, con el mismo `TypeError` |

Son los mensajes reales de Java 25 y Python 3.15. En Python, la comprobación la hace `ABC` al crear el objeto; sin heredar de `ABC`, `@abstractmethod` no impide nada.

## Puntos clave

- Una clase abstracta no se instancia; reúne código común y deja huecos para las subclases.
- En Java: `abstract class` y métodos `abstract` sin cuerpo.
- En Python: heredar de `abc.ABC` y marcar los huecos con `@abstractmethod`.
- Java rechaza la instancia al compilar; Python, al ejecutar, con `TypeError`.
- Una subclase concreta debe implementar todos los métodos abstractos.

## Referencias

- Oracle, [Abstract Methods and Classes](https://docs.oracle.com/javase/tutorial/java/IandI/abstract.html).
- dev.java, [Abstract Methods and Classes](https://dev.java/learn/language/oop/inheritance/abstract-classes/).
- Documentación de Python, [`abc`](https://docs.python.org/3/library/abc.html).
