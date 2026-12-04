# Interfaces y protocolos

## Objetivos de aprendizaje

- **2.4.2** Definir interfaces y protocolos (`interface`, `Protocol`).

## Solo el contrato

Una **interfaz** enumera qué mensajes acepta un tipo, sin decir cómo se hacen ni guardar estado. Cualquier clase que la cumpla se puede usar donde se espera la interfaz, aunque no tenga relación con las demás.

```java pestaña
interface Canal {
    String enviar(String destino, String texto);
}

class Correo implements Canal {                 // declara que cumple el contrato
    @Override
    public String enviar(String destino, String texto) {
        return "correo a " + destino + ": " + texto;
    }
}
```

```python pestaña
from typing import Protocol

class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> str: ...

class Correo:                                   # no declara nada: basta con tener enviar
    def enviar(self, destino: str, texto: str) -> str:
        return f"correo a {destino}: {texto}"
```

## Nominal frente a estructural

| | Interfaz de Java | Protocolo de Python |
|---|---|---|
| Cómo se cumple | Declarándolo: `implements Canal` (subtipado **nominal**) | Teniendo los métodos (subtipado **estructural**) |
| Quién lo comprueba | El compilador | Un verificador de tipos (`mypy`, `pyright`); el intérprete no |
| Varias a la vez | Sí: `implements Canal, Registrable` | Sí: una clase puede cumplir varios protocolos |
| Comprobar al ejecutar | `instanceof Canal` | `isinstance(x, Canal)` solo si el protocolo lleva `@runtime_checkable` |

Python también admite usar una clase abstracta de `abc` como interfaz (subtipado nominal). Los protocolos son la opción más cercana al duck typing.

## Interfaz o clase abstracta

| Si necesitas… | Usa |
|---|---|
| Un contrato que cumplan clases sin relación entre sí | Interfaz (Java) o protocolo (Python) |
| Compartir código y estado entre subclases | Clase abstracta |
| Las dos cosas | Una interfaz y una clase abstracta que la implementa, como en la práctica |

Desde Java 8, una interfaz puede tener métodos `default` con cuerpo. Sirven para ampliar una interfaz sin romper a quien ya la implementa, pero una interfaz sigue sin tener estado de instancia.

```mermaid
flowchart BT
    C["📧 <b>Correo</b>"] --> A["🧩 <b>CanalConRegistro</b><br/>abstracta: código común"]
    S["📱 <b>Sms</b>"] --> A
    A -->|"implements"| I["📜 <b>Canal</b><br/>interfaz: solo el contrato"]
    W["🔔 <b>Webhook</b><br/>sin código común"] -->|"implements"| I
    class C,S,W proceso
    class A dato
    class I aviso
```

```nodos
C:
  titulo: Correo
  texto: Clase concreta. Solo implementa el paso que le falta a la clase abstracta.
S:
  titulo: Sms
  texto: Otra clase concreta de la misma familia.
A:
  concepto: clase-abstracta
  texto: Cuenta los envíos (código común) y deja entregar() a las subclases.
I:
  concepto: interfaz
W:
  titulo: Webhook
  texto: Cumple el contrato directamente, sin heredar el código común. Ejemplo de por qué conviene separar interfaz y clase abstracta.
```

## Puntos clave

- Una interfaz o un protocolo fija qué mensajes acepta un tipo, sin código ni estado.
- Java usa subtipado nominal: la clase declara `implements`. Los protocolos de Python son estructurales: basta con tener los métodos.
- Los protocolos los comprueba un verificador de tipos, no el intérprete; `@runtime_checkable` permite `isinstance`.
- Una clase puede cumplir varias interfaces o protocolos.
- Interfaz para el contrato; clase abstracta para compartir código; las dos juntas cuando hacen falta ambas cosas.

## Referencias

- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/) y [Defining Interfaces](https://dev.java/learn/language/oop/interfaces/defining-interfaces/).
- Documentación de Python, [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol).
- PEP 544, [Protocols: Structural subtyping](https://peps.python.org/pep-0544/).
