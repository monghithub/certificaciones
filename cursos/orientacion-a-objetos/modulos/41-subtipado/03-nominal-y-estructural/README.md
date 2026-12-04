# Subtipado nominal y estructural

## Objetivos de aprendizaje

- **4.1.3** Distinguir subtipado nominal y estructural.

## Dos formas de ser subtipo

| | Nominal | Estructural |
|---|---|---|
| Un tipo es subtipo de otro si… | **lo declara**: `extends`, `implements`, `class Hija(Padre)` | **tiene sus métodos**, sin declararlo |
| Dónde | Clases e interfaces de Java; clases y `abc` de Python | Protocolos de Python (`typing.Protocol`); duck typing |
| Ventaja | La intención es explícita; dos tipos con métodos iguales por casualidad no se confunden | Encajan clases ajenas que no puedes modificar |
| Riesgo | Hay que tocar la clase para que cumpla un tipo nuevo | Una coincidencia de nombres puede pasar por compatible |

```java pestaña
interface Canal {
    void enviar(String destino, String texto);
}

// Nominal: Correo es un Canal porque lo declara
class Correo implements Canal {
    public void enviar(String destino, String texto) { ... }
}

// Esta clase tiene el mismo método, pero NO es un Canal para Java
class Impresora {
    public void enviar(String destino, String texto) { ... }
}
```

```python pestaña
class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> None: ...

# Estructural: Correo cumple Canal sin declararlo
class Correo:
    def enviar(self, destino: str, texto: str) -> None: ...

# Para el verificador, Impresora TAMBIÉN cumple Canal: tiene el mismo método
class Impresora:
    def enviar(self, destino: str, texto: str) -> None: ...
```

## Cuándo usar cada uno en Python

Python tiene las dos herramientas:

- **Clase base abstracta (`abc`):** cuando quieres que la pertenencia sea **intencionada** y comprobable con `isinstance`, o compartir código. Nominal.
- **Protocolo:** cuando quieres aceptar **cualquier cosa que encaje**, incluidas clases de bibliotecas ajenas. Estructural.

Los tipos de `collections.abc` (`Iterable`, `Sized`…) combinan las dos: son clases abstractas, pero reconocen clases que tienen los métodos aunque no hereden de ellas, gracias a `__subclasshook__`.

## Y en Java

Java es nominal, pero algunas piezas se acercan a lo estructural: una **lambda** o una **referencia a método** cumplen cualquier interfaz funcional cuya firma encaje (`String::toUpperCase` vale como `Function<String, String>` sin declarar nada). Es lo más parecido al duck typing que ofrece el lenguaje.

## Puntos clave

- Nominal: se es subtipo declarándolo. Estructural: se es subtipo teniendo los métodos.
- Java es nominal; los protocolos de Python son estructurales; las clases de `abc` son nominales.
- Lo nominal hace explícita la intención; lo estructural permite encajar clases ajenas.
- En el estructural, una coincidencia de nombres puede pasar por compatible.
- En Java, las lambdas y referencias a métodos encajan en interfaces funcionales por su firma.

## Referencias

- PEP 544, [Protocols: Structural subtyping](https://peps.python.org/pep-0544/).
- Documentación de Python, [`collections.abc`](https://docs.python.org/3/library/collections.abc.html) y [`abc`](https://docs.python.org/3/library/abc.html).
- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/) y [Lambda Expressions](https://dev.java/learn/language/fp/lambdas/).
