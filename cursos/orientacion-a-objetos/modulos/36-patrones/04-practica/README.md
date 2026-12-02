# Práctica: una caja con descuentos y avisos

## Objetivos de aprendizaje

- **3.6.1** Elegir el descuento como estrategia.
- **3.6.2** Crear descuentos con una fábrica.
- **3.6.3** Avisar a suscriptores (observador) y limitar un descuento envolviéndolo (decorador).

## Qué vas a hacer

Una `Caja` que cobra con un descuento intercambiable, creado por una fábrica a partir del nombre de la campaña, y que avisa a dos suscriptores. El tercer cobro usa las rebajas del 20 % envueltas en un decorador que limita el descuento a 10 €.

## El código

[//]: # (practica:36-patrones)

```java pestaña
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

// Estrategia: el cálculo del descuento es intercambiable
interface Descuento {
    int aplicar(int importe);
}

class SinDescuento implements Descuento {
    public int aplicar(int importe) {
        return importe;
    }
}

class Porcentaje implements Descuento {
    private final int porcentaje;

    Porcentaje(int porcentaje) {
        this.porcentaje = porcentaje;
    }

    public int aplicar(int importe) {
        return importe - importe * porcentaje / 100;
    }
}

// Fábrica: crea el descuento a partir del nombre de la campaña
class FabricaDeDescuentos {
    private static final Map<String, Supplier<Descuento>> CAMPANAS = Map.of(
            "ninguna", SinDescuento::new,
            "rebajas", () -> new Porcentaje(20));

    static Descuento para(String campana) {
        Supplier<Descuento> s = CAMPANAS.get(campana);
        if (s == null) {
            throw new IllegalArgumentException("campaña desconocida: " + campana);
        }
        return s.get();
    }
}

// Observador: la caja avisa a quien se suscriba, sin conocerlos
interface Suscriptor {
    void cobrado(int importe);
}

class Caja {
    private final List<Suscriptor> suscriptores = new ArrayList<>();

    void suscribir(Suscriptor s) {
        suscriptores.add(s);
    }

    void cobrar(int importe, Descuento descuento) {
        int total = descuento.aplicar(importe);
        suscriptores.forEach(s -> s.cobrado(total));
    }
}

// Decorador: añade comportamiento envolviendo a otro objeto del mismo tipo
class DescuentoConTope implements Descuento {
    private final Descuento envuelto;
    private final int tope;

    DescuentoConTope(Descuento envuelto, int tope) {
        this.envuelto = envuelto;
        this.tope = tope;
    }

    public int aplicar(int importe) {
        int conDescuento = envuelto.aplicar(importe);
        return Math.max(conDescuento, importe - tope); // nunca descuenta más del tope
    }
}

public class Main {
    public static void main(String[] args) {
        Caja caja = new Caja();
        caja.suscribir(total -> System.out.println("Contabilidad: " + total));
        caja.suscribir(total -> System.out.println("Fidelización: " + total / 100 + " puntos"));

        caja.cobrar(10000, FabricaDeDescuentos.para("ninguna"));
        caja.cobrar(10000, FabricaDeDescuentos.para("rebajas"));
        caja.cobrar(10000, new DescuentoConTope(FabricaDeDescuentos.para("rebajas"), 1000));
    }
}
```

```python pestaña
from collections.abc import Callable
from typing import Protocol


# Estrategia: el cálculo del descuento es intercambiable
class Descuento(Protocol):
    def aplicar(self, importe: int) -> int: ...


class SinDescuento:
    def aplicar(self, importe: int) -> int:
        return importe


class Porcentaje:
    def __init__(self, porcentaje: int) -> None:
        self._porcentaje = porcentaje

    def aplicar(self, importe: int) -> int:
        return importe - importe * self._porcentaje // 100


# Fábrica: crea el descuento a partir del nombre de la campaña
CAMPANAS: dict[str, Callable[[], Descuento]] = {
    "ninguna": SinDescuento,
    "rebajas": lambda: Porcentaje(20),
}


def descuento_para(campana: str) -> Descuento:
    try:
        return CAMPANAS[campana]()
    except KeyError:
        raise ValueError(f"campaña desconocida: {campana}") from None


# Observador: la caja avisa a quien se suscriba, sin conocerlos
class Caja:
    def __init__(self) -> None:
        self._suscriptores: list[Callable[[int], None]] = []

    def suscribir(self, suscriptor: Callable[[int], None]) -> None:
        self._suscriptores.append(suscriptor)

    def cobrar(self, importe: int, descuento: Descuento) -> None:
        total = descuento.aplicar(importe)
        for s in self._suscriptores:
            s(total)


# Decorador: añade comportamiento envolviendo a otro objeto del mismo tipo
class DescuentoConTope:
    def __init__(self, envuelto: Descuento, tope: int) -> None:
        self._envuelto = envuelto
        self._tope = tope

    def aplicar(self, importe: int) -> int:
        con_descuento = self._envuelto.aplicar(importe)
        return max(con_descuento, importe - self._tope)  # nunca descuenta más del tope


caja = Caja()
caja.suscribir(lambda total: print(f"Contabilidad: {total}"))
caja.suscribir(lambda total: print(f"Fidelización: {total // 100} puntos"))

caja.cobrar(10000, descuento_para("ninguna"))
caja.cobrar(10000, descuento_para("rebajas"))
caja.cobrar(10000, DescuentoConTope(descuento_para("rebajas"), 1000))
```

Salida (la misma en los dos lenguajes):

```text
Contabilidad: 10000
Fidelización: 100 puntos
Contabilidad: 8000
Fidelización: 80 puntos
Contabilidad: 9000
Fidelización: 90 puntos
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **La caja no conoce ningún descuento concreto** ni a los suscriptores: solo las interfaces.
2. **El tope funciona sin tocar `Porcentaje`:** el 20 % de 100 € son 20 €, pero el decorador limita a 10 € y cobra 90 €.
3. **Los suscriptores son lambdas:** cuando la interfaz tiene un solo método, una función basta.

## Ejercicios

1. Añade la campaña `"socios"` con un 10 % a la fábrica. ¿Qué otra clase cambia? Ninguna.
2. Escribe un decorador `DescuentoConRegistro` que imprima el importe antes y después, y apílalo sobre el del tope.
3. Añade un suscriptor que avise si un cobro supera los 80 €.

### Preguntas de reflexión

- **¿Por qué el tope es un decorador y no una subclase de `Porcentaje`?** Porque así sirve para cualquier descuento, no solo para el porcentual.
- **¿Qué pasa si un suscriptor lanza una excepción?** Los siguientes no reciben el aviso. Habría que decidir si se capturan los errores de cada suscriptor.
