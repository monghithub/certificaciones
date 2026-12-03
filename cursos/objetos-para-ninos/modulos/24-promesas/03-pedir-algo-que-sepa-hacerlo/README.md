# Pedir algo que sepa hacerlo

## Lo que vas a aprender

- **2.4.3** Pedir «algo que sepa hacerlo» en lugar de un molde concreto.

## Un mando muy listo

Imagina un mando con un solo botón: «encender». ¿Qué enciende? Una lámpara, la tele, un robot… Al mando le da igual **qué** sea. Solo necesita que sepa **encenderse**.

Si el mando solo sirviera para lámparas, tendrías que comprar un mando nuevo para cada cosa. Es mucho mejor un mando que pida «algo que se pueda encender».

## Pedir la promesa, no el molde

En los programas pasa igual. Cuando un método recibe un ingrediente, puedes pedir:

- **Un molde concreto:** «dame una `Lampara`». Solo valen lámparas.
- **Una promesa:** «dame algo `Encendible`». Vale cualquier cosa que haya prometido encenderse.

```java pestaña
interface Encendible {
    String encender();
}

class Lampara implements Encendible {
    @Override
    public String encender() {
        return "La lámpara da luz";
    }
}

class Robot implements Encendible {
    @Override
    public String encender() {
        return "El robot dice: ¡bip, bip!";
    }
}

void pulsarMando(Encendible cosa) {
    IO.println(cosa.encender());
}

void main() {
    pulsarMando(new Lampara());
    pulsarMando(new Robot());
}
```

```python pestaña
from typing import Protocol


class Encendible(Protocol):
    def encender(self) -> str: ...


class Lampara:
    def encender(self) -> str:
        return "La lámpara da luz"


class Robot:
    def encender(self) -> str:
        return "El robot dice: ¡bip, bip!"


def pulsar_mando(cosa: Encendible) -> None:
    print(cosa.encender())


pulsar_mando(Lampara())
pulsar_mando(Robot())
```

```text
La lámpara da luz
El robot dice: ¡bip, bip!
```

`pulsarMando` no sabe nada de lámparas ni de robots. Solo sabe que lo que recibe es `Encendible`. Si mañana inventas una `Tele` que firme la promesa, el mando funcionará con ella **sin cambiar nada**.

```mermaid
flowchart LR
    M["🎮 <b>pulsarMando</b><br/>pide algo Encendible"] -->|"✉️ encender"| E["📜 <b>Encendible</b><br/>promete encender()"]
    L["🍪 <b>Lampara</b>"] -->|"cumple"| E
    R["🍪 <b>Robot</b>"] -->|"cumple"| E
    T["🍪 <b>Tele</b><br/>la de mañana"] -->|"cumple"| E
    class M accion
    class E aviso
    class L,R,T proceso
```

```nodos
M:
  titulo: El mando
  texto: Recibe cualquier cosa que haya prometido encenderse y le envía el mensaje encender.
E:
  titulo: La promesa
  texto: Solo dice que hay que saber encender(). No dice cómo.
L:
  titulo: Lámpara
  texto: Cumple la promesa a su manera, dando luz.
R:
  titulo: Robot
  texto: Cumple la promesa a su manera, haciendo bip.
T:
  titulo: Tele
  texto: Un molde que todavía no existe. Si cumple la promesa, el mando funcionará con ella sin cambiar nada.
```

## Una buena costumbre

Cuando escribas un método que recibe objetos, pregúntate: **¿qué necesito que sepa hacer?** Si la respuesta es «encenderse», pide `Encendible`, no `Lampara`. Así tu código sirve para muchas más cosas.

## Para recordar

- Un método puede pedir un molde concreto o una promesa.
- Si pide la promesa, vale cualquier objeto que la cumpla.
- Así el código sirve para moldes nuevos sin cambiarlo.
- Pregúntate qué necesitas que sepa hacer el objeto y pide eso.

## Para saber más

- dev.java, [Using an Interface as a Type](https://dev.java/learn/language/oop/interfaces/interfaces-as-a-type/) (en inglés).
- Documentación de Python, [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol) (en inglés).
