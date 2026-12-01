# Agregados

## Objetivos de aprendizaje

- **3.1** Explicar qué es un agregado y su raíz.
- **3.2** Proteger las invariantes sin exponer el estado interno.
- **3.3** Diseñar agregados pequeños que se referencian por identificador.
- **3.4** Detectar modificaciones concurrentes con versiones.

El código de esta lección y de las siguientes se ha ejecutado con **Java 25**.

## Qué es un agregado

Un **agregado** es un grupo de objetos que se trata como **una unidad**: un pedido con sus líneas. Uno de ellos es la **raíz** (`Pedido`), el único punto de acceso desde fuera: nadie modifica una línea sin pasar por el pedido. Así, la raíz puede garantizar las **invariantes**: reglas que se cumplen siempre.

Según Fowler, los agregados son la unidad de carga y guardado (se leen y se guardan enteros) y las transacciones no deberían cruzar sus límites.

```java
static final class Pedido {
    static final int MAX_LINEAS = 3;
    static final Dinero LIMITE = new Dinero(new BigDecimal("1000"));
    private final PedidoId id;
    private final String clienteId;              // otro agregado: solo su identificador
    private final List<Linea> lineas = new ArrayList<>();
    private Estado estado = Estado.BORRADOR;

    void anadir(ProductoId p, int cantidad, Dinero precio) {
        if (estado != Estado.BORRADOR) throw new IllegalStateException("Pedido ya confirmado");
        if (lineas.size() == MAX_LINEAS) throw new IllegalStateException("Máximo " + MAX_LINEAS + " líneas");
        Linea nueva = new Linea(p, cantidad, precio);
        if (total().mas(nueva.subtotal()).importe().compareTo(LIMITE.importe()) > 0)
            throw new IllegalStateException("Supera el límite de " + LIMITE.importe() + " €");
        lineas.add(nueva);
    }
}
```

```text
añadir 2 x 300 €: ok
añadir 1 x 500 € (total 1100): IllegalStateException - Supera el límite de 1000 €
añadir cantidad 0: IllegalArgumentException - Cantidad no positiva
añadir 1 x 40 €: ok
total: 640 €, líneas: 2
añadir tras confirmar: IllegalStateException - Pedido ya confirmado
```

Las reglas viven **en el agregado**, no en un servicio externo: es imposible crear un pedido que las incumpla. Lo contrario, objetos con solo getters y setters y la lógica fuera, es el **modelo anémico**.

```mermaid
classDiagram
    class Pedido {
        <<raíz del agregado>>
        -PedidoId id
        -String clienteId
        -Estado estado
        +anadir(producto, cantidad, precio)
        +confirmar()
        +total() Dinero
    }
    class Linea {
        -ProductoId producto
        -int cantidad
        -Dinero precio
        +subtotal() Dinero
    }
    class Cliente {
        <<otro agregado>>
    }
    Pedido "1" *-- "1..3" Linea : contiene
    Pedido ..> Cliente : solo su id
```

```nodos
Pedido:
  concepto: agregado
Linea:
  titulo: Línea
  texto: Solo se crea o cambia a través del pedido. Por eso el pedido puede vigilar el máximo de 3 líneas y el límite de 1000 €.
Cliente:
  titulo: Otro agregado
  texto: El pedido guarda solo el identificador del cliente, no el objeto. Las transacciones no cruzan los límites de un agregado.
```

## No exponer el estado

Una fuga habitual: devolver la lista interna.

```java
List<Linea> lineas()    { return List.copyOf(lineas); }   // copia inmutable
List<Linea> lineasMal() { return lineas; }                // ¡la lista interna!
```

```text
modificar la copia de lineas(): UnsupportedOperationException
tras usar la lista expuesta: total 5640 € (límite 1000 saltado)
```

Con la lista interna, cualquiera añade líneas **sin pasar por `anadir`**, y la invariante de 1000 € se rompe. La raíz solo protege lo que no deja tocar directamente.

## Agregados pequeños

Las reglas de Vaughn Vernon (*Effective Aggregate Design*) resumen el consenso:

- **Modela invariantes reales**: el límite del agregado es lo que debe ser consistente **en la misma transacción**.
- **Diseña agregados pequeños**: un `Cliente` con todos sus pedidos dentro sería enorme, lento de cargar y fuente de conflictos.
- **Referencia otros agregados por identificador**: `Pedido` guarda `clienteId`, no un objeto `Cliente`.
- **Consistencia eventual entre agregados**: si al confirmar un pedido hay que actualizar los puntos del cliente, se hace en otra transacción, con un evento (lección 4).

## Concurrencia

Dos personas editan el mismo pedido a la vez. Con una **versión** que se comprueba al guardar (concurrencia optimista):

```text
usuario A guarda con versión 1: ok
usuario B guarda con versión 1: ConcurrentModificationException - El pedido cambió (versión 2, leída 1)
```

B leyó la versión 1, pero A ya la había convertido en la 2: B debe recargar y repetir. JPA lo hace con `@Version`. Como el agregado es la unidad de consistencia, la versión va en la raíz.

## Puntos clave

- Un agregado es una unidad de consistencia con una raíz que protege sus invariantes.
- Las reglas viven en el agregado: el límite de 1000 € y el estado confirmado se comprobaron dentro.
- No expongas el estado interno: la lista devuelta tal cual permitió llegar a 5640 €.
- Agregados pequeños, referencias por identificador y consistencia eventual entre ellos.
- Una versión en la raíz detecta las modificaciones concurrentes.

## Referencias

- Martin Fowler, [DDD Aggregate](https://martinfowler.com/bliki/DDD_Aggregate.html).
- Vaughn Vernon, [Effective Aggregate Design](https://www.dddcommunity.org/library/vernon_2011/).
- Martin Fowler, [Anemic Domain Model](https://martinfowler.com/bliki/AnemicDomainModel.html).
