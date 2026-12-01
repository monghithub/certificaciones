# Eventos, servicios y repositorios

## Objetivos de aprendizaje

- **4.1** Emitir eventos de dominio desde un agregado.
- **4.2** Decidir cuándo una operación es un servicio de dominio.
- **4.3** Diseñar un repositorio por agregado.

## Eventos de dominio

Un **evento de dominio** es un **hecho del negocio que ya ha ocurrido**, con nombre en pasado y en el lenguaje ubicuo: `PedidoConfirmado`, `PagoRechazado`. El agregado lo **registra** al cambiar de estado, y la aplicación lo publica después de guardar:

```java
record PedidoConfirmado(PedidoId pedido, String cliente, Dinero total) implements EventoPedido {}

void confirmar() {
    if (lineas.isEmpty()) throw new IllegalStateException("Pedido vacío");
    if (estado == Estado.CONFIRMADO) return;          // idempotente
    estado = Estado.CONFIRMADO;
    eventos.add(new PedidoConfirmado(id, clienteId, total()));
}
```

```text
confirmar: ok
confirmar otra vez: ok
eventos: [PedidoConfirmado[pedido=PedidoId[valor=…], cliente=cliente-7, total=Dinero[importe=640]]]
```

Confirmar dos veces generó **un solo** evento. Para qué sirven:

- **Entre agregados** del mismo contexto: actualizar los puntos del cliente (consistencia eventual, lección 3).
- **Entre contextos**: Envíos prepara el paquete, Facturación emite la factura (lección 5).
- Como **registro** de lo que ha pasado en el negocio.

Para publicarlos sin perderlos si el proceso cae entre guardar y enviar, se usa el patrón **outbox** (tema de arquitectura dirigida por eventos).

## Servicios de dominio

Algunas operaciones del dominio no pertenecen de forma natural a ninguna entidad: transferir dinero entre dos cuentas, calcular el precio con reglas que dependen del cliente, del producto y de la campaña. Un **servicio de dominio** las aloja, con nombre del lenguaje ubicuo (`CalculadoraDePrecios`), **sin estado** y en la capa de dominio.

No confundir con los **servicios de aplicación** (casos de uso del tema de hexagonal): estos orquestan (cargar el agregado, llamar al dominio, guardar, publicar eventos), pero **no contienen reglas de negocio**. Si un servicio de aplicación tiene un `if` sobre el importe máximo, esa regla se ha escapado del dominio.

## Repositorios

Un **repositorio** da acceso a los agregados como si fueran una colección en memoria:

```java
interface Pedidos {
    Optional<Pedido> porId(PedidoId id);
    void guardar(Pedido pedido);
}
```

- **Uno por agregado**, y solo para raíces: no hay repositorio de `Linea`.
- Carga y guarda el **agregado entero**, con su versión (lección 3).
- La interfaz es del dominio (un puerto, en términos hexagonales); la implementación con JPA o SQL es infraestructura.
- Métodos con significado de negocio (`pendientesDeEnvio()`), no un `findBy` genérico para todo.

Las **fábricas** completan el conjunto: cuando crear un agregado válido es complejo, un método de fábrica o una clase lo encapsula.

## Puntos clave

- Un evento de dominio es un hecho pasado del negocio; el agregado lo registra y la aplicación lo publica tras guardar.
- Confirmar dos veces generó un solo evento: las operaciones idempotentes evitan duplicados.
- Servicio de dominio: lógica del negocio que no encaja en una entidad. Servicio de aplicación: orquesta, sin reglas.
- Un repositorio por agregado, que carga y guarda el agregado entero.

## Referencias

- Martin Fowler, [Domain Event](https://martinfowler.com/eaaDev/DomainEvent.html).
- Microsoft, [Domain events: design and implementation](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/domain-events-design-implementation).
- Eric Evans, [DDD Reference](https://www.domainlanguage.com/ddd/reference/).
