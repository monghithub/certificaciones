# Práctica: un avisador con varios canales

## Objetivos de aprendizaje

- **2.4.1** Usar una clase abstracta con código común y un hueco.
- **2.4.2** Definir el contrato con una interfaz (Java) y un protocolo (Python).
- **2.4.3** Escribir un avisador que solo dependa del contrato.

## Qué vas a hacer

Una interfaz o protocolo `Canal`, una clase abstracta `CanalConRegistro` que numera los envíos y dos canales concretos, `Correo` y `Sms`. El `Avisador` envía cada aviso por todos sus canales sin saber cuáles son.

## El código

[//]: # (practica:24-abstraccion)

```java pestaña
import java.util.List;

// Interfaz: solo el contrato. Cualquier clase puede cumplirlo.
interface Canal {
    String enviar(String destino, String texto);
}

// Clase abstracta: comparte código y deja huecos para las subclases
abstract class CanalConRegistro implements Canal {
    private int enviados = 0;

    @Override
    public final String enviar(String destino, String texto) {
        enviados++;
        return "#" + enviados + " " + entregar(destino, texto);
    }

    protected abstract String entregar(String destino, String texto);
}

class Correo extends CanalConRegistro {
    @Override
    protected String entregar(String destino, String texto) {
        return "correo a " + destino + ": " + texto;
    }
}

class Sms extends CanalConRegistro {
    @Override
    protected String entregar(String destino, String texto) {
        return "SMS a " + destino + ": " + texto.substring(0, Math.min(texto.length(), 12));
    }
}

class Avisador {
    private final List<Canal> canales;

    Avisador(List<Canal> canales) {
        this.canales = canales;
    }

    void avisar(String destino, String texto) {
        for (Canal c : canales) {
            System.out.println(c.enviar(destino, texto)); // no sabe qué canal concreto es
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Avisador avisador = new Avisador(List.of(new Correo(), new Sms()));
        avisador.avisar("ana", "Tu pedido ha salido");
        avisador.avisar("ana", "Entrega mañana");
        // new CanalConRegistro() no compila: la clase es abstracta
        System.out.println("¿Se puede instanciar CanalConRegistro? no (no compila)");
    }
}
```

```python pestaña
from abc import ABC, abstractmethod
from typing import Protocol


# Protocolo: solo el contrato. Cualquier clase con ese método lo cumple, sin declararlo.
class Canal(Protocol):
    def enviar(self, destino: str, texto: str) -> str: ...


# Clase abstracta: comparte código y deja huecos para las subclases
class CanalConRegistro(ABC):
    def __init__(self) -> None:
        self._enviados = 0

    def enviar(self, destino: str, texto: str) -> str:
        self._enviados += 1
        return f"#{self._enviados} {self._entregar(destino, texto)}"

    @abstractmethod
    def _entregar(self, destino: str, texto: str) -> str: ...


class Correo(CanalConRegistro):
    def _entregar(self, destino: str, texto: str) -> str:
        return f"correo a {destino}: {texto}"


class Sms(CanalConRegistro):
    def _entregar(self, destino: str, texto: str) -> str:
        return f"SMS a {destino}: {texto[:12]}"


class Avisador:
    def __init__(self, canales: list[Canal]) -> None:
        self._canales = canales

    def avisar(self, destino: str, texto: str) -> None:
        for c in self._canales:
            print(c.enviar(destino, texto))  # no sabe qué canal concreto es


avisador = Avisador([Correo(), Sms()])
avisador.avisar("ana", "Tu pedido ha salido")
avisador.avisar("ana", "Entrega mañana")
try:
    CanalConRegistro()
except TypeError:
    print("¿Se puede instanciar CanalConRegistro? no (TypeError)")
```

Salida:

```java pestaña
#1 correo a ana: Tu pedido ha salido
#1 SMS a ana: Tu pedido ha
#2 correo a ana: Entrega mañana
#2 SMS a ana: Entrega maña
¿Se puede instanciar CanalConRegistro? no (no compila)
```

```python pestaña
#1 correo a ana: Tu pedido ha salido
#1 SMS a ana: Tu pedido ha
#2 correo a ana: Entrega mañana
#2 SMS a ana: Entrega maña
¿Se puede instanciar CanalConRegistro? no (TypeError)
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Cada canal lleva su propia cuenta** (`#1`, `#2`): el contador vive en cada instancia de la clase abstracta.
2. **`enviar` es `final` en Java:** las subclases no pueden cambiar la numeración, solo `entregar`.
3. **La última línea difiere:** en Java la instancia de la clase abstracta ni siquiera compila (está comentada); en Python se intenta y salta `TypeError`.

## Ejercicios

1. Añade un canal `Webhook` que implemente `Canal` directamente, sin heredar de `CanalConRegistro`. Pásalo al avisador. ¿Lleva numeración? No, porque no hereda el código común.
2. Escribe un `CanalFalso` que guarde los mensajes en una lista en lugar de devolverlos con prefijo, y úsalo para comprobar que el avisador envía dos avisos.
3. En Python, quita `_entregar` de `Sms` y ejecuta: ¿en qué línea falla? En Java, haz lo mismo y lee el error del compilador.

### Preguntas de reflexión

- **¿Por qué `Avisador` recibe los canales en el constructor en lugar de crearlos?** Para que quien lo usa decida qué canales hay, incluido uno falso en las pruebas.
- **¿Por qué hay una interfaz y además una clase abstracta?** La interfaz es el contrato; la clase abstracta, código común opcional. El `Webhook` del ejercicio 1 cumple el contrato sin el código común.
