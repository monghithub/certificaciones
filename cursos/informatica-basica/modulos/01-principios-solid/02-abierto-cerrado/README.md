# Abierto/cerrado

## Objetivos de aprendizaje

- **2.1** Enunciar el principio abierto/cerrado y su origen.
- **2.2** Usar el polimorfismo para añadir comportamiento sin modificar el código existente.
- **2.3** Reconocer cuándo merece la pena abrir un punto de extensión.

## El principio

Bertrand Meyer lo formuló en 1988, en *Object-Oriented Software Construction*: un módulo debe estar **abierto a la extensión** (se le puede añadir comportamiento) y **cerrado a la modificación** (lo que ya funciona no se toca). Meyer lo planteaba con la herencia; la lectura actual, la de Martin, usa **interfaces y polimorfismo**.

La motivación: cada vez que se modifica código que funciona, se puede romper. Si el comportamiento nuevo se añade escribiendo **código nuevo**, el riesgo se concentra en lo nuevo.

## El síntoma: un switch que no para de crecer

```java
BigDecimal aplicarDescuento(String tipo, BigDecimal importe) {
    switch (tipo) {
        case "NINGUNO":    return importe;
        case "PORCENTAJE": return importe.multiply(new BigDecimal("0.90"));
        case "FIJO":       return importe.subtract(new BigDecimal("15"));
        // cada descuento nuevo añade un case aquí… y en el informe, y en la validación
        default: throw new IllegalArgumentException(tipo);
    }
}
```

Cada tipo de descuento nuevo obliga a modificar esta función y, normalmente, otros `switch` repartidos por el código que preguntan por el mismo `tipo`. Ese `switch` repetido es un *code smell* clásico.

## La solución: un punto de extensión

```java
interface Descuento {
    BigDecimal aplicar(BigDecimal importe);
}

record SinDescuento() implements Descuento {
    public BigDecimal aplicar(BigDecimal i) { return i; }
}

record Porcentaje(int pct) implements Descuento {
    public BigDecimal aplicar(BigDecimal i) {
        return i.subtract(i.multiply(BigDecimal.valueOf(pct)).divide(BigDecimal.valueOf(100)));
    }
}

record Fijo(BigDecimal cantidad) implements Descuento {
    public BigDecimal aplicar(BigDecimal i) { return i.subtract(cantidad).max(BigDecimal.ZERO); }
}

static BigDecimal total(List<BigDecimal> lineas, Descuento d) {
    return d.aplicar(lineas.stream().reduce(BigDecimal.ZERO, BigDecimal::add));
}
```

`total` está **cerrado**: no cambia cuando aparece un descuento nuevo. El sistema está **abierto**: un «2×1» es una clase nueva que implementa `Descuento`. Con líneas de 40 y 60 euros, `total` devuelve 100 sin descuento, 90 con un 10 % y 0 con un descuento fijo de 150 (el `max` evita totales negativos).

```mermaid
classDiagram
    direction LR
    class total {
        <<cerrado>>
        total(lineas, descuento)
    }
    class Descuento {
        <<interface>>
        +aplicar(importe) BigDecimal
    }
    class SinDescuento
    class Porcentaje {
        -int pct
    }
    class Fijo {
        -BigDecimal cantidad
    }
    class DosPorUno {
        <<nuevo>>
    }
    total --> Descuento : usa
    SinDescuento ..|> Descuento
    Porcentaje ..|> Descuento
    Fijo ..|> Descuento
    DosPorUno ..|> Descuento
```

```nodos
total:
  titulo: total()
  texto: Cerrado a la modificación. No cambia aunque aparezcan descuentos nuevos.
Descuento:
  concepto: ocp
SinDescuento:
  titulo: SinDescuento
  texto: Devuelve el importe tal cual. Con líneas de 40 y 60 euros, 100.
Porcentaje:
  titulo: Porcentaje
  texto: Con un 10 %, el total de 100 pasa a 90.
Fijo:
  titulo: Fijo
  texto: Resta una cantidad sin bajar de cero. Con 150 de descuento, el total es 0.
DosPorUno:
  titulo: Un descuento nuevo
  texto: Abierto a la extensión. El 2×1 es una clase nueva que implementa Descuento.
```

En Python, la misma idea se expresa con una clase abstracta o con un protocolo:

```python
from typing import Protocol
from decimal import Decimal


class Descuento(Protocol):
    def aplicar(self, importe: Decimal) -> Decimal: ...
```

## Cuándo abrir un punto de extensión

Ningún código está cerrado a **todos** los cambios: hay que elegir contra cuáles protegerse. Martin lo llama cierre **estratégico**.

| Situación | ¿Abrir? |
|---|---|
| Ya hay tres variantes y el negocio pide otra cada mes | Sí |
| Hay un `switch` sobre el mismo tipo en varios sitios | Sí |
| Solo hay una variante y nadie ha pedido otra | No: aplica YAGNI y espera a la segunda |
| Las variantes cambian la estructura de datos, no solo el comportamiento | Con cuidado: quizá el modelo no es el adecuado |

Una regla práctica: **la primera vez, escríbelo directo; cuando llegue la segunda o tercera variante, extrae el punto de extensión**.

## Puntos clave

- Abierto a la extensión, cerrado a la modificación: lo formuló Bertrand Meyer en 1988.
- Hoy se aplica con interfaces y polimorfismo, no solo con herencia.
- Un `switch` sobre un tipo repetido en varios sitios es la señal clásica.
- El comportamiento nuevo va en código nuevo (una clase más), sin tocar el que funciona.
- El cierre es estratégico: se abre donde la variación es real, no en todas partes.

## Referencias

- Robert C. Martin, [The Open Closed Principle](https://blog.cleancoder.com/uncle-bob/2014/05/12/TheOpenClosedPrinciple.html) (2014).
- Wikipedia, [Open–closed principle](https://en.wikipedia.org/wiki/Open%E2%80%93closed_principle).
- Martin Fowler, [Yagni](https://martinfowler.com/bliki/Yagni.html).
