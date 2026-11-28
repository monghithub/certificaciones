# Dobles de prueba y mocks

## Objetivos de aprendizaje

- **3.1** Elegir el tipo de doble de prueba adecuado.
- **3.2** Escribir un fake a mano y usar `Mock` para verificar interacciones.
- **3.3** Sustituir dependencias con `patch` en el sitio correcto.
- **3.4** Evitar el abuso de mocks.

## Cuándo hace falta un doble

Una prueba unitaria no debe enviar correos, cobrar ni depender de la red. Las dependencias así se sustituyen por **dobles de prueba**. Martin Fowler, siguiendo a Gerard Meszaros, distingue:

| Tipo | Qué hace |
|---|---|
| *Dummy* | Se pasa, pero no se usa |
| *Stub* | Devuelve respuestas preparadas |
| *Spy* | Un stub que además registra cómo se le llamó |
| *Mock* | Se le programan las llamadas esperadas y comprueba que ocurren |
| *Fake* | Una implementación que funciona, con un atajo (en memoria) |

## Un fake escrito a mano

Si el código recibe sus dependencias (inyección por constructor), un doble es una clase sencilla:

```python
class NotificadorFalso:
    def __init__(self):
        self.enviados = []

    def enviar(self, destino, texto):
        self.enviados.append((destino, texto))


def test_confirmar_notifica_con_fake():
    carrito = Carrito()
    carrito.anadir("libro", Decimal("20"))
    falso = NotificadorFalso()
    ServicioPedidos(falso).confirmar("ana@example.com", carrito)
    assert falso.enviados == [("ana@example.com", "Pedido confirmado: 20 EUR")]
```

La prueba comprueba el **resultado** (qué se envió), y se lee sin conocer ninguna biblioteca.

## Mock

`unittest.mock.Mock` crea un objeto que acepta cualquier llamada y la registra:

```python
def test_confirmar_notifica_con_mock():
    notificador = Mock()
    ...
    ServicioPedidos(notificador).confirmar("ana@example.com", carrito)
    notificador.enviar.assert_called_once_with("ana@example.com", "Pedido confirmado: 20 EUR")
```

Cómodo, pero acepta **cualquier** llamada, incluidas las de métodos que no existen en el objeto real. `Mock(spec=ClaseReal)` o `create_autospec` limitan el doble a la interfaz real.

## patch: sustituir donde se busca

Cuando el código crea su dependencia dentro (aquí, `smtplib.SMTP`), se sustituye temporalmente con `patch`:

```python
# notificaciones.py
import smtplib

def avisar_pedido(correo, total):
    with smtplib.SMTP("smtp.empresa.com") as smtp:
        smtp.sendmail("tienda@empresa.com", [correo], f"Pedido de {total} EUR")

# prueba
def test_avisar_pedido_sin_servidor_smtp():
    with patch("notificaciones.smtplib.SMTP") as smtp:
        avisar_pedido("ana@example.com", 20)
    smtp.return_value.__enter__.return_value.sendmail.assert_called_once()
```

La regla de la documentación de Python: **parchea donde se busca el objeto, no donde se define**. Si el módulo hiciera `from smtplib import SMTP`, el nombre que usa es `notificaciones.SMTP`, y habría que parchear ese.

Que la prueba necesite una línea como `smtp.return_value.__enter__.return_value.sendmail` es una señal: el código está muy acoplado a la biblioteca. Inyectar un notificador, como en el ejemplo del fake, deja pruebas más simples.

## No abuses de los mocks

| Síntoma | Problema |
|---|---|
| Cada prueba programa muchos `assert_called_with` | La prueba fija la implementación; cualquier refactorización la rompe |
| Se mockean objetos de valor o del propio dominio | Se pierde la comprobación de que el código real funciona |
| Se mockea lo que no es tuyo (la API de una biblioteca) | La prueba pasa aunque uses mal la biblioteca |

Regla práctica: dobles en los **bordes** (red, correo, reloj, base de datos en las unitarias), código real dentro. Y comprobar el estado final antes que cada interacción.

## Puntos clave

- Dobles: dummy, stub, spy, mock y fake.
- Un fake a mano y la inyección de dependencias dan pruebas legibles.
- `Mock` registra llamadas; `spec` o `create_autospec` evitan que acepte métodos inexistentes.
- `patch` sustituye un nombre temporalmente; parchea donde se busca, no donde se define.
- Dobles en los bordes y código real dentro; mejor comprobar resultados que interacciones.

## Referencias

- Python, [unittest.mock](https://docs.python.org/3/library/unittest.mock.html) y [Where to patch](https://docs.python.org/3/library/unittest.mock.html#where-to-patch).
- Martin Fowler, [Test Double](https://martinfowler.com/bliki/TestDouble.html).
