# Dobles de prueba

## Objetivos de aprendizaje

- **3.7.2** Sustituir dependencias con dobles de prueba.

## El problema

El `Avisador` envía mensajes por un `Canal`. Si en la prueba se usa el canal real, se envían SMS de verdad, la prueba es lenta y falla si no hay red. Un **doble de prueba** sustituye la dependencia real por otra que se comporta como necesita la prueba.

```java pestaña
// Canal falso: guarda lo enviado en lugar de enviarlo
static class CanalFalso implements Canal {
    final List<String> enviados = new ArrayList<>();

    @Override
    public void enviar(String destino, String texto) {
        enviados.add(destino + ": " + texto);
    }
}
```

```python pestaña
class CanalFalso:
    """Guarda lo enviado en lugar de enviarlo."""

    def __init__(self) -> None:
        self.enviados: list[str] = []

    def enviar(self, destino: str, texto: str) -> None:
        self.enviados.append(f"{destino}: {texto}")
```

La prueba comprueba después `canal.enviados`: qué se habría enviado y a quién.

## Tipos de doble

| Tipo | Qué hace | Ejemplo |
|---|---|---|
| **Dummy** | Solo rellena un parámetro; no se usa | Un canal que no se llama en esa prueba |
| **Stub** | Devuelve respuestas preparadas | Un repositorio que siempre devuelve el mismo cliente |
| **Fake** | Implementación simplificada que funciona | Un repositorio en memoria en lugar de la base de datos |
| **Spy** | Registra cómo se le llamó para comprobarlo después | El `CanalFalso` de la práctica |
| **Mock** | Se le dicen de antemano las llamadas que espera y las verifica | Los de `unittest.mock` o Mockito |

Los nombres vienen del libro de Gerard Meszaros *xUnit Test Patterns* (2007); en la práctica se suele decir «falso» o «mock» para todos.

## Escritos a mano o con biblioteca

- **A mano**, como en la práctica: claros, sin magia, y obligan a que la dependencia tenga una interfaz pequeña.
- **Con biblioteca:** en Python, `unittest.mock` (biblioteca estándar) crea objetos que aceptan cualquier llamada y la registran; en Java, la más usada es Mockito (biblioteca externa). Ahorran código, pero una prueba con muchos mocks prueba más la implementación que el comportamiento.

## Puntos clave

- Un doble de prueba sustituye una dependencia lenta, con efectos o difícil de preparar.
- Tipos: dummy, stub, fake, spy y mock.
- Los dobles escritos a mano son claros y requieren interfaces pequeñas.
- `unittest.mock` (Python) y Mockito (Java) generan dobles; con demasiados, la prueba se ata a la implementación.
- Usa el objeto real cuando sea rápido y sin efectos, como un objeto de valor.

## Referencias

- Documentación de Python, [`unittest.mock`](https://docs.python.org/3/library/unittest.mock.html).
- En «Informática Básica»: [Dobles y mocks](/c/informatica-basica/modulo/03-pruebas/03-dobles-y-mocks).
