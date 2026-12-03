# Una lista de promesas

## Lo que vas a aprender

- **2.4.2** Escribir una lista de promesas (interfaces y protocolos).

## «Prometo que sé tocar»

¿Recuerdas al pato que quería tocar en la orquesta de Java? No podía entrar porque no era un instrumento. Pero ¿y si la orquesta no pidiera «ser un instrumento», sino solo **prometer** que sabes tocar?

Una **lista de promesas** 📜 dice qué métodos tiene que tener un objeto, sin decir cómo. Cualquier molde puede firmarla, sea de la familia que sea. Los programadores la llaman *interfaz* (en Python, *protocolo*).

## En Java: `interface`

```java pestaña
interface Musico {
    String tocar();
}

class Tambor implements Musico {
    @Override
    public String tocar() {
        return "¡Pom, pom!";
    }
}

class Pato implements Musico {
    @Override
    public String tocar() {
        return "¡Cuac!";
    }
}

void main() {
    List<Musico> orquesta = List.of(new Tambor(), new Pato());
    for (Musico musico : orquesta) {
        IO.println(musico.tocar());
    }
}
```

```python pestaña
from typing import Protocol


class Musico(Protocol):
    def tocar(self) -> str: ...


class Tambor:
    def tocar(self) -> str:
        return "¡Pom, pom!"


class Pato:
    def tocar(self) -> str:
        return "¡Cuac!"


orquesta: list[Musico] = [Tambor(), Pato()]
for musico in orquesta:
    print(musico.tocar())
```

```text
¡Pom, pom!
¡Cuac!
```

- `interface Musico` es la lista de promesas: «quien la firme, sabrá `tocar()`».
- `implements Musico` es **firmar** la promesa. *Implements* significa «cumple».
- Ahora la orquesta es una lista de `Musico`, y el pato entra porque ha firmado.

## La palabra `public`

En Java, los métodos de una promesa son siempre **a la vista** 🔓. Por eso, al cumplirlos, hay que escribir `public` delante. Si se te olvida, Java se queja:

```text
Main.java:6: error: volar() in Main.Avion cannot implement volar() in Volador
    String volar() {
           ^
  attempting to assign weaker access privileges; was public
```

Quiere decir: «estás intentando esconder un método que la promesa dice que es público».

## En Python: `Protocol`

En Python, la lista de promesas es una clase hija de `Protocol`. Los moldes **no tienen que firmar nada**: si tienen `tocar()`, ya cumplen. Es el mismo *duck typing* de antes, pero escrito. Así lo ve quien lee el código y lo comprueba el editor.

## ¿Molde a medio hacer o lista de promesas?

| Pregunta | Molde a medio hacer | Lista de promesas |
|---|---|---|
| ¿Tiene código ya escrito? | Sí, puede tener métodos terminados | No, solo dice qué hay que saber hacer |
| ¿Quién puede usarla? | Solo sus hijas | Cualquier molde, sea de la familia que sea |
| ¿Cuántas? | Una madre por clase | Un molde puede firmar varias promesas |

Un `Pajaro` puede ser hijo de `Animal` y, a la vez, firmar la promesa `Volador`. Lo verás en la práctica.

## Para recordar

- Una lista de promesas (*interfaz*) dice qué métodos hay que tener, sin decir cómo.
- Java: `interface` para escribirla e `implements` para firmarla. Los métodos se cumplen con `public`.
- Python: clase hija de `Protocol`. Basta con tener los métodos; no hay que firmar.
- Cualquier molde puede firmar una promesa, y puede firmar varias.

## Para saber más

- dev.java, [Defining an Interface](https://dev.java/learn/language/oop/interfaces/defining-interfaces/) (en inglés).
- Documentación de Python, [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol) (en inglés).
