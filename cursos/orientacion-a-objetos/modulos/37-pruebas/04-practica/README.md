# Práctica: probar el avisador

## Objetivos de aprendizaje

- **3.7.1** Escribir y lanzar pruebas con JUnit 6 y `unittest`.
- **3.7.2** Usar un canal falso como doble de prueba.
- **3.7.3** Aprovechar que el avisador recibe su dependencia.

## Qué vas a hacer

Un `Avisador` que envía un aviso de retraso a cada cliente por un `Canal`, y tres pruebas: que avisa a cada cliente, que sin clientes no envía nada y que rechaza un número de días no positivo. Las pruebas usan un `CanalFalso` que guarda los mensajes.

En esta práctica hay dos ficheros por lenguaje: el código y sus pruebas.

## El código

[//]: # (practica:37-pruebas)

```java pestaña
// ---- Avisador.java ----
import java.util.List;

interface Canal {
    void enviar(String destino, String texto);
}

class Avisador {
    private final Canal canal;

    Avisador(Canal canal) { // la dependencia llega desde fuera: en las pruebas, un canal falso
        this.canal = canal;
    }

    int avisarRetraso(List<String> clientes, int dias) {
        if (dias <= 0) {
            throw new IllegalArgumentException("días no válidos: " + dias);
        }
        for (String c : clientes) {
            canal.enviar(c, "Tu pedido llega con " + dias + " días de retraso");
        }
        return clientes.size();
    }
}

// ---- AvisadorTest.java ----
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class AvisadorTest {
    // Doble de prueba: un canal falso que guarda lo enviado en lugar de enviarlo
    static class CanalFalso implements Canal {
        final List<String> enviados = new ArrayList<>();

        @Override
        public void enviar(String destino, String texto) {
            enviados.add(destino + ": " + texto);
        }
    }

    @Test
    void avisaACadaCliente() {
        CanalFalso canal = new CanalFalso();
        int avisados = new Avisador(canal).avisarRetraso(List.of("ana", "luis"), 2);
        assertEquals(2, avisados);
        assertEquals("ana: Tu pedido llega con 2 días de retraso", canal.enviados.get(0));
    }

    @Test
    void sinClientesNoEnviaNada() {
        CanalFalso canal = new CanalFalso();
        new Avisador(canal).avisarRetraso(List.of(), 2);
        assertTrue(canal.enviados.isEmpty());
    }

    @Test
    void rechazaDiasNoPositivos() {
        Avisador avisador = new Avisador(new CanalFalso());
        assertThrows(IllegalArgumentException.class, () -> avisador.avisarRetraso(List.of("ana"), 0));
    }
}
```

```python pestaña
# ---- avisador.py ----
from typing import Protocol


class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> None: ...


class Avisador:
    def __init__(self, canal: Canal) -> None:  # la dependencia llega desde fuera: en las pruebas, un canal falso
        self._canal = canal

    def avisar_retraso(self, clientes: list[str], dias: int) -> int:
        if dias <= 0:
            raise ValueError(f"días no válidos: {dias}")
        for c in clientes:
            self._canal.enviar(c, f"Tu pedido llega con {dias} días de retraso")
        return len(clientes)

# ---- test_avisador.py ----
import unittest

from avisador import Avisador


class CanalFalso:
    """Doble de prueba: guarda lo enviado en lugar de enviarlo."""

    def __init__(self) -> None:
        self.enviados: list[str] = []

    def enviar(self, destino: str, texto: str) -> None:
        self.enviados.append(f"{destino}: {texto}")


class AvisadorTest(unittest.TestCase):
    def test_avisa_a_cada_cliente(self) -> None:
        canal = CanalFalso()
        avisados = Avisador(canal).avisar_retraso(["ana", "luis"], 2)
        self.assertEqual(2, avisados)
        self.assertEqual("ana: Tu pedido llega con 2 días de retraso", canal.enviados[0])

    def test_sin_clientes_no_envia_nada(self) -> None:
        canal = CanalFalso()
        Avisador(canal).avisar_retraso([], 2)
        self.assertEqual([], canal.enviados)

    def test_rechaza_dias_no_positivos(self) -> None:
        avisador = Avisador(CanalFalso())
        with self.assertRaises(ValueError):
            avisador.avisar_retraso(["ana"], 0)


if __name__ == "__main__":
    unittest.main()
```

Salida:

```java pestaña
╷
├─ JUnit Platform Suite ✔
├─ JUnit Jupiter ✔
│  └─ AvisadorTest ✔
│     ├─ avisaACadaCliente() ✔
│     ├─ rechazaDiasNoPositivos() ✔
│     └─ sinClientesNoEnviaNada() ✔
└─ JUnit Vintage ✔

[         4 containers found      ]
[         0 containers skipped    ]
[         4 containers started    ]
[         0 containers aborted    ]
[         4 containers successful ]
[         0 containers failed     ]
[         3 tests found           ]
[         0 tests skipped         ]
[         3 tests started         ]
[         0 tests aborted         ]
[         3 tests successful      ]
[         0 tests failed          ]
```

```python pestaña
test_avisa_a_cada_cliente (test_avisador.AvisadorTest.test_avisa_a_cada_cliente) ... ok
test_rechaza_dias_no_positivos (test_avisador.AvisadorTest.test_rechaza_dias_no_positivos) ... ok
test_sin_clientes_no_envia_nada (test_avisador.AvisadorTest.test_sin_clientes_no_envia_nada) ... ok

----------------------------------------------------------------------

OK
```

[//]: # (/practica)

## Ejecutarlo

```bash
# Java: descargar JUnit una vez y lanzar las pruebas
curl -fsSLO https://repo1.maven.org/maven2/org/junit/platform/junit-platform-console-standalone/6.1.3/junit-platform-console-standalone-6.1.3.jar
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk sh -c \
  'javac -d /tmp/c -cp junit-platform-console-standalone-6.1.3.jar *.java && java -jar junit-platform-console-standalone-6.1.3.jar execute --class-path /tmp/c --select-class AvisadorTest'

# Python
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python -m unittest -v test_avisador
```

La salida de arriba omite la línea con el tiempo de ejecución, que cambia cada vez.

## Qué observar

1. **No se envía nada de verdad:** el canal falso guarda los mensajes en una lista.
2. **El avisador no sabe que está en una prueba:** recibe un `Canal` y lo usa, igual que en producción.
3. **El orden de las pruebas lo decide la herramienta**, no el orden del fichero. Cada prueba crea sus propios objetos para no depender de las demás.

## Ejercicios

1. Rompe a propósito el `Avisador` (por ejemplo, que no envíe al último cliente) y observa cómo informa cada herramienta del fallo.
2. Añade una prueba de que el texto incluye el número de días.
3. En Python, reescribe una prueba con `unittest.mock.Mock` en lugar de `CanalFalso` y compara la legibilidad.

### Preguntas de reflexión

- **¿Qué habría que cambiar si el avisador creara un `CanalSms` dentro?** Habría que poder sustituirlo: recibirlo por el constructor, como ahora.
- **¿Por qué no se prueba que la lista interna del canal es un `ArrayList`?** Porque es un detalle; las pruebas comprueban el comportamiento.
