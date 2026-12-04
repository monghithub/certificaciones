# Programar contra la abstracción

## Objetivos de aprendizaje

- **2.4.3** Depender de la abstracción en lugar de la clase concreta.

## Depender de lo que no cambia

El `Avisador` de la práctica recibe una lista de `Canal`, no de `Correo` ni de `Sms`:

```java pestaña
class Avisador {
    private final List<Canal> canales;      // depende de la interfaz

    Avisador(List<Canal> canales) {
        this.canales = canales;
    }

    void avisar(String destino, String texto) {
        for (Canal c : canales) {
            System.out.println(c.enviar(destino, texto));
        }
    }
}
```

```python pestaña
class Avisador:
    def __init__(self, canales: list[Canal]) -> None:   # depende del protocolo
        self._canales = canales

    def avisar(self, destino: str, texto: str) -> None:
        for c in self._canales:
            print(c.enviar(destino, texto))
```

Consecuencias:

- **Canales nuevos sin tocar el avisador:** un `Webhook` que implemente `Canal` funciona desde el primer día.
- **Pruebas sencillas:** en una prueba se le pasa un canal falso que guarda los mensajes en una lista, sin enviar correos de verdad. Los dobles de prueba se ven en el nivel Medio.
- **Quien crea los canales decide:** el avisador no hace `new Correo()`; los recibe en el constructor. Esto se llama **inyección de dependencias**.

```mermaid
flowchart LR
    A["🔔 <b>Avisador</b>"] -->|"usa"| I["📜 <b>Canal</b><br/>interfaz o protocolo"]
    C["📧 <b>Correo</b>"] -.->|"cumple"| I
    S["📱 <b>Sms</b>"] -.->|"cumple"| I
    F["🧪 <b>CanalFalso</b><br/>para pruebas"] -.->|"cumple"| I
    class A accion
    class I aviso
    class C,S,F proceso
```

```nodos
A:
  titulo: Avisador
  texto: Solo conoce la interfaz Canal. No sabe qué canales concretos existen.
I:
  concepto: interfaz
  texto: El contrato del que dependen el avisador y los canales. Es lo más estable del diseño.
C:
  titulo: Correo
  texto: Un canal concreto. Puede cambiar o sustituirse sin tocar el avisador.
S:
  titulo: Sms
  texto: Otro canal concreto.
F:
  titulo: Canal falso
  texto: Canal de pruebas que guarda los mensajes en una lista en lugar de enviarlos.
```

## Tipos declarados abstractos

La misma idea en pequeño: declara las variables y parámetros con el tipo más abstracto que te sirva.

| En lugar de | Mejor | Por qué |
|---|---|---|
| `ArrayList<Tarea> tareas` | `List<Tarea> tareas` | Puedes cambiar a otra lista sin tocar quien la usa |
| `def total(lineas: list[Linea])` | `def total(lineas: Iterable[Linea])` | Acepta listas, tuplas o generadores |
| `Avisador(Correo correo)` | `Avisador(Canal canal)` | Acepta cualquier canal |

## Sin abstracciones de más

Una interfaz con una sola implementación y sin perspectivas de tener otra es ceremonia. Crea la abstracción cuando aparece la segunda implementación o cuando la necesitas para probar. Es la otra cara del principio de inversión de dependencias, que se ve en el nivel Medio.

## Puntos clave

- Depender de una interfaz o protocolo permite añadir implementaciones sin tocar a quien las usa.
- Recibir las dependencias en el constructor (inyección de dependencias) deja elegir la implementación desde fuera, también en las pruebas.
- Declara variables y parámetros con el tipo más abstracto que te sirva: `List` mejor que `ArrayList`.
- Crea abstracciones cuando hay una segunda implementación o hace falta para probar, no por si acaso.

## Referencias

- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/).
- Documentación de Python, [`collections.abc`](https://docs.python.org/3/library/collections.abc.html) y [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol).
