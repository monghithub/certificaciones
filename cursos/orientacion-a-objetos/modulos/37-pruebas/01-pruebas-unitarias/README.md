# Pruebas unitarias

## Objetivos de aprendizaje

- **3.7.1** Escribir pruebas unitarias con JUnit y `unittest`.

## Qué es una prueba unitaria

Una **prueba unitaria** comprueba una clase o un método **aislados**, de forma automática, rápida y repetible. Sigue tres pasos (*arrange, act, assert*):

1. **Preparar:** crear el objeto y lo que necesita.
2. **Actuar:** enviar el mensaje que se prueba.
3. **Comprobar:** que el resultado o el estado es el esperado.

```java pestaña
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;

class AvisadorTest {
    @Test
    void avisaACadaCliente() {
        CanalFalso canal = new CanalFalso();                                   // preparar
        int avisados = new Avisador(canal).avisarRetraso(List.of("ana", "luis"), 2);   // actuar
        assertEquals(2, avisados);                                             // comprobar
    }

    @Test
    void rechazaDiasNoPositivos() {
        Avisador avisador = new Avisador(new CanalFalso());
        assertThrows(IllegalArgumentException.class,
                () -> avisador.avisarRetraso(List.of("ana"), 0));
    }
}
```

```python pestaña
import unittest

class AvisadorTest(unittest.TestCase):
    def test_avisa_a_cada_cliente(self) -> None:
        canal = CanalFalso()                                                   # preparar
        avisados = Avisador(canal).avisar_retraso(["ana", "luis"], 2)          # actuar
        self.assertEqual(2, avisados)                                          # comprobar

    def test_rechaza_dias_no_positivos(self) -> None:
        avisador = Avisador(CanalFalso())
        with self.assertRaises(ValueError):
            avisador.avisar_retraso(["ana"], 0)
```

## Las herramientas

| | Java | Python |
|---|---|---|
| Herramienta del curso | **JUnit 6** (6.1.3), la más extendida; necesita Java 17 o superior | **`unittest`**, en la biblioteca estándar |
| Marcar una prueba | `@Test` en un método | Método que empieza por `test_` en una subclase de `TestCase` |
| Comprobar | `assertEquals(esperado, real)`, `assertTrue`, `assertThrows` | `self.assertEqual(esperado, real)`, `assertTrue`, `assertRaises` |
| Alternativa muy usada | — | **pytest**: funciones con `assert` normal; ver [pytest en Informática Básica](/c/informatica-basica/modulo/03-pruebas/02-pytest) |

## Qué probar en una clase

- **El comportamiento público**, no los detalles privados: si refactorizas por dentro, las pruebas no deben romperse.
- **Los invariantes:** que el objeto rechaza lo que debe rechazar.
- **Los casos límite:** colección vacía, cero, el máximo, el valor justo en el borde.
- **Una idea por prueba**, con un nombre que la diga: `rechazaDiasNoPositivos`.

## Puntos clave

- Una prueba unitaria comprueba una clase aislada, de forma automática y rápida: preparar, actuar, comprobar.
- Java: JUnit 6 con `@Test` y `Assertions`. Python: `unittest` con `TestCase` y métodos `test_…`; pytest es la alternativa más usada.
- Prueba el comportamiento público, los invariantes y los casos límite.
- Una idea por prueba, con un nombre que la describa.

## Referencias

- JUnit, [User Guide](https://docs.junit.org/current/user-guide/).
- Documentación de Python, [`unittest`](https://docs.python.org/3/library/unittest.html).
- En «Informática Básica»: [Qué y cómo probar](/c/informatica-basica/modulo/03-pruebas/01-que-y-como-probar).
