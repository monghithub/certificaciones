# Práctica: el agregado pedido

## Objetivos de aprendizaje

- **4.5.1** Implementar un agregado con raíz, entidades internas y valores.
- **4.5.2** Ver cómo un modelo rico rechaza las operaciones inválidas.

## Qué vas a hacer

Un `Pedido` (raíz) con líneas internas y `Dinero` inmutable. Las reglas: no se confirma vacío, el total no supera 500 €, un pedido confirmado no admite líneas y un artículo repetido se suma a su línea.

## El código

[//]: # (practica:45-dominio)

```java pestaña
import java.util.ArrayList;
import java.util.List;

record Dinero(int centimos) {
    Dinero {
        if (centimos < 0) throw new IllegalArgumentException("importe negativo");
    }

    Dinero mas(Dinero otro) {
        return new Dinero(centimos + otro.centimos);
    }

    Dinero por(int n) {
        return new Dinero(centimos * n);
    }
}

// Entidad interna del agregado: solo se crea y cambia a través del pedido
class Linea {
    private final String articulo;
    private int unidades;
    private final Dinero precio;

    Linea(String articulo, int unidades, Dinero precio) {
        this.articulo = articulo;
        this.unidades = unidades;
        this.precio = precio;
    }

    Dinero importe() {
        return precio.por(unidades);
    }

    String articulo() {
        return articulo;
    }

    void sumar(int mas) {
        unidades += mas;
    }
}

// Raíz del agregado: protege los invariantes de todo el conjunto
class Pedido {
    enum Estado { ABIERTO, CONFIRMADO }

    private static final Dinero LIMITE = new Dinero(50000);
    private final String id;
    private final List<Linea> lineas = new ArrayList<>();
    private Estado estado = Estado.ABIERTO;

    Pedido(String id) {
        this.id = id;
    }

    void anadir(String articulo, int unidades, Dinero precio) {
        if (estado != Estado.ABIERTO) throw new IllegalStateException("el pedido " + id + " ya está confirmado");
        if (unidades <= 0) throw new IllegalArgumentException("unidades no válidas");
        if (total().mas(precio.por(unidades)).centimos() > LIMITE.centimos()) {
            throw new IllegalStateException("superaría el límite de " + LIMITE.centimos());
        }
        for (Linea l : lineas) {
            if (l.articulo().equals(articulo)) { // mismo artículo: se suma a su línea
                l.sumar(unidades);
                return;
            }
        }
        lineas.add(new Linea(articulo, unidades, precio));
    }

    void confirmar() {
        if (lineas.isEmpty()) throw new IllegalStateException("no se puede confirmar un pedido vacío");
        estado = Estado.CONFIRMADO;
    }

    Dinero total() {
        Dinero t = new Dinero(0);
        for (Linea l : lineas) t = t.mas(l.importe());
        return t;
    }

    String resumen() {
        return id + " " + estado + ": " + lineas.size() + " líneas, total " + total().centimos();
    }
}

public class Main {
    static void intentar(Runnable accion) {
        try {
            accion.run();
        } catch (IllegalStateException | IllegalArgumentException e) {
            System.out.println("Rechazado: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        Pedido p = new Pedido("P-1");
        intentar(p::confirmar);
        p.anadir("taza", 2, new Dinero(450));
        p.anadir("taza", 1, new Dinero(450));
        intentar(() -> p.anadir("cafetera", 1, new Dinero(49000)));
        p.confirmar();
        intentar(() -> p.anadir("té", 1, new Dinero(300)));
        System.out.println(p.resumen());
    }
}
```

```python pestaña
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True)
class Dinero:
    centimos: int

    def __post_init__(self) -> None:
        if self.centimos < 0:
            raise ValueError("importe negativo")

    def mas(self, otro: "Dinero") -> "Dinero":
        return Dinero(self.centimos + otro.centimos)

    def por(self, n: int) -> "Dinero":
        return Dinero(self.centimos * n)


class Linea:
    """Entidad interna del agregado: solo se crea y cambia a través del pedido."""

    def __init__(self, articulo: str, unidades: int, precio: Dinero) -> None:
        self.articulo = articulo
        self._unidades = unidades
        self._precio = precio

    def importe(self) -> Dinero:
        return self._precio.por(self._unidades)

    def sumar(self, mas: int) -> None:
        self._unidades += mas


class Estado(Enum):
    ABIERTO = "ABIERTO"
    CONFIRMADO = "CONFIRMADO"


class Pedido:
    """Raíz del agregado: protege los invariantes de todo el conjunto."""

    LIMITE = Dinero(50000)

    def __init__(self, id_: str) -> None:
        self._id = id_
        self._lineas: list[Linea] = []
        self._estado = Estado.ABIERTO

    def anadir(self, articulo: str, unidades: int, precio: Dinero) -> None:
        if self._estado is not Estado.ABIERTO:
            raise RuntimeError(f"el pedido {self._id} ya está confirmado")
        if unidades <= 0:
            raise ValueError("unidades no válidas")
        if self.total().mas(precio.por(unidades)).centimos > Pedido.LIMITE.centimos:
            raise RuntimeError(f"superaría el límite de {Pedido.LIMITE.centimos}")
        for linea in self._lineas:
            if linea.articulo == articulo:  # mismo artículo: se suma a su línea
                linea.sumar(unidades)
                return
        self._lineas.append(Linea(articulo, unidades, precio))

    def confirmar(self) -> None:
        if not self._lineas:
            raise RuntimeError("no se puede confirmar un pedido vacío")
        self._estado = Estado.CONFIRMADO

    def total(self) -> Dinero:
        t = Dinero(0)
        for linea in self._lineas:
            t = t.mas(linea.importe())
        return t

    def resumen(self) -> str:
        return f"{self._id} {self._estado.value}: {len(self._lineas)} líneas, total {self.total().centimos}"


def intentar(accion: Callable[[], None]) -> None:
    try:
        accion()
    except (RuntimeError, ValueError) as e:
        print("Rechazado:", e)


p = Pedido("P-1")
intentar(p.confirmar)
p.anadir("taza", 2, Dinero(450))
p.anadir("taza", 1, Dinero(450))
intentar(lambda: p.anadir("cafetera", 1, Dinero(49000)))
p.confirmar()
intentar(lambda: p.anadir("té", 1, Dinero(300)))
print(p.resumen())
```

Salida (la misma en los dos lenguajes):

```text
Rechazado: no se puede confirmar un pedido vacío
Rechazado: superaría el límite de 50000
Rechazado: el pedido P-1 ya está confirmado
P-1 CONFIRMADO: 1 líneas, total 1350
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Una sola línea para las tres tazas:** la raíz detecta el artículo repetido.
2. **La cafetera se rechaza antes de añadirse:** el pedido comprueba el límite con el total que tendría.
3. **`Linea` no se usa desde fuera:** el programa principal solo habla con el pedido.

## Ejercicios

1. Añade la regla «como mucho 10 líneas» y una prueba que la compruebe.
2. Añade `quitar(articulo)`, que solo se pueda en un pedido abierto.
3. Escribe a propósito una versión anémica (getters y setters, reglas en un `ServicioPedidos`) y busca en cuántos sitios podrías saltarte el límite.

### Preguntas de reflexión

- **¿Por qué el pedido guardaría el id del cliente y no el objeto `Cliente`?** Porque el cliente es otro agregado con su propio ciclo de vida.
- **¿Dónde iría el cobro con la pasarela de pago?** En un servicio de aplicación que pide al pedido confirmarse y habla con la pasarela; la regla de confirmación sigue en el pedido.
