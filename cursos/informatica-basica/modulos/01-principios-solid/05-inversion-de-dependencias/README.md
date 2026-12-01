# Inversión de dependencias

## Objetivos de aprendizaje

- **5.1** Enunciar las dos partes del principio de inversión de dependencias.
- **5.2** Invertir una dependencia de un módulo de alto nivel hacia uno de bajo nivel.
- **5.3** Distinguir inversión de dependencias, inyección de dependencias y contenedores de inyección.

## El principio

Tiene dos partes:

1. **Los módulos de alto nivel no deben depender de los de bajo nivel. Ambos deben depender de abstracciones.**
2. **Las abstracciones no deben depender de los detalles. Los detalles deben depender de las abstracciones.**

«Alto nivel» es la política: las reglas de negocio, lo que hace valioso al sistema. «Bajo nivel» son los detalles: la base de datos, el correo, el sistema de ficheros.

## Antes: el negocio depende del detalle

```java
class ServicioPedidos {
    private final SmtpMailer mailer = new SmtpMailer("smtp.empresa.com"); // detalle concreto

    void confirmar(String cliente) {
        // … reglas del pedido …
        mailer.enviar(cliente, "Pedido confirmado");
    }
}
```

Para probar `confirmar` hay que tener un servidor SMTP; cambiar el correo por un SMS obliga a modificar el servicio de pedidos. La política depende del detalle.

## Después: ambos dependen de una abstracción

```python
from typing import Protocol


class Notificador(Protocol):
    def enviar(self, destino: str, texto: str) -> None: ...


class NotificadorConsola:
    def enviar(self, destino: str, texto: str) -> None:
        print(f"[{destino}] {texto}")


class ServicioPedidos:
    def __init__(self, notificador: Notificador) -> None:
        self._notificador = notificador

    def confirmar(self, cliente: str) -> None:
        self._notificador.enviar(cliente, "Pedido confirmado")


ServicioPedidos(NotificadorConsola()).confirmar("ana@example.com")
# [ana@example.com] Pedido confirmado
```

La flecha de dependencia se ha **invertido**: el servicio depende de `Notificador`, y el detalle (consola, SMTP, SMS) también depende de `Notificador` porque lo implementa. Lo importante es **quién es dueño de la abstracción**: `Notificador` pertenece al lado del negocio y se escribe con sus palabras (segunda parte del principio). Si la interfaz copiara la API de la biblioteca de correo, seguiría dependiendo del detalle.

```mermaid
classDiagram
    direction LR
    class ServicioPedidos {
        +confirmar(cliente)
    }
    class Notificador {
        <<Protocol>>
        +enviar(destino, texto)
    }
    class NotificadorConsola {
        +enviar(destino, texto)
    }
    class NotificadorSmtp {
        +enviar(destino, texto)
    }
    ServicioPedidos --> Notificador : depende de
    NotificadorConsola ..|> Notificador
    NotificadorSmtp ..|> Notificador
```

```nodos
ServicioPedidos:
  titulo: ServicioPedidos
  texto: El negocio. Recibe el notificador en el constructor y no sabe si escribe en consola, por correo o por SMS.
Notificador:
  concepto: dip
NotificadorConsola:
  titulo: NotificadorConsola
  texto: Un detalle. Depende de Notificador porque lo implementa. Por eso la flecha apunta ahora hacia la abstracción.
NotificadorSmtp:
  titulo: Otra implementación
  texto: Cambiar de canal es añadir una clase, sin tocar ServicioPedidos.
```

Es la idea en la que se apoya la **arquitectura hexagonal**: los puertos de salida son abstracciones que define la aplicación y que implementan los adaptadores.

## Inversión, inyección y contenedores

Tres conceptos que se confunden a menudo:

| Concepto | Qué es | En el ejemplo |
|---|---|---|
| **Inversión de dependencias** (principio) | Hacia dónde apuntan las dependencias del código | `ServicioPedidos` depende de `Notificador`, no de `NotificadorConsola` |
| **Inyección de dependencias** (técnica) | Pasar los colaboradores desde fuera en lugar de crearlos | El notificador llega por el constructor |
| **Contenedor de inyección** (herramienta) | Un framework que crea los objetos y los conecta | Spring, Guice o, en Python, bibliotecas como *dependency-injector* |

Se puede inyectar sin invertir (pasar por constructor un `SmtpMailer` concreto) y se puede invertir sin contenedor (conectar a mano en el `main`). El contenedor es cómodo, pero no es el principio.

## Puntos clave

- Alto nivel (política) y bajo nivel (detalles) dependen de abstracciones; los detalles dependen de las abstracciones.
- La abstracción pertenece al lado del negocio y usa su vocabulario.
- Invertir permite probar la política sin detalles y cambiar un detalle sin tocar la política.
- Es la base de la arquitectura hexagonal (puertos de salida).
- Inversión es el principio; inyección, la técnica; el contenedor, una herramienta opcional.

## Referencias

- Wikipedia, [Dependency inversion principle](https://en.wikipedia.org/wiki/Dependency_inversion_principle).
- Wikipedia, [Dependency injection](https://en.wikipedia.org/wiki/Dependency_injection).
- Python, [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol).
