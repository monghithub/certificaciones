# Integrar contextos

## Objetivos de aprendizaje

- **5.1** Proteger el modelo propio con una capa anticorrupción.
- **5.2** Integrar contextos mediante eventos y APIs publicadas.
- **5.3** Elegir cómo desplegar los contextos.

## Capa anticorrupción

Un proveedor de pagos externo envía sus confirmaciones con **su** modelo:

```java
record PagoExterno(String txn_ref, int amt_cents, String st, String ord) {}
// PagoExterno[txn_ref=TX-99812, amt_cents=64000, st=00, ord=6f1c…]
```

Códigos de estado `"00"`, `"05"`, `"51"`, importes en céntimos, nombres crípticos. Si ese modelo se usa tal cual en Pedidos, los `"00"` y los `amt_cents` acaban repartidos por el dominio, y un cambio del proveedor obliga a tocarlo todo. La **capa anticorrupción** traduce en el borde:

```java
enum EstadoPago { COBRADO, RECHAZADO, PENDIENTE }
record Pago(PedidoId pedido, Dinero importe, EstadoPago estado) {}

static Pago traducir(PagoExterno e) {
    EstadoPago estado = switch (e.st()) {
        case "00", "APPROVED" -> EstadoPago.COBRADO;
        case "05", "51", "DECLINED" -> EstadoPago.RECHAZADO;
        default -> EstadoPago.PENDIENTE;
    };
    return new Pago(new PedidoId(UUID.fromString(e.ord())),
                    new Dinero(BigDecimal.valueOf(e.amt_cents(), 2)), estado);
}
```

```text
traducido: Pago[pedido=PedidoId[valor=6f1c…], importe=Dinero[importe=640.00], estado=COBRADO]
rechazo '51': RECHAZADO
```

El dominio solo conoce `Pago`, `Dinero` y `EstadoPago`, en su lenguaje. Si mañana se cambia de proveedor, se escribe otra traducción. En hexagonal, la capa anticorrupción vive en el **adaptador**. Un estado desconocido se trata como `PENDIENTE`, no como cobrado: ante la duda, el lado seguro.

## Eventos entre contextos

Entre contextos, los eventos son **contratos públicos**:

- Publica un **evento de integración** pensado para otros (con los datos que necesitan y versionado), no el objeto interno del agregado, para poder cambiar el modelo sin romper a nadie.
- Los consumidores lo traducen a su modelo: `PedidoConfirmado` es, para Envíos, «hay un paquete que preparar».
- Es la forma natural de mantener los contextos **desacoplados en el tiempo**: si Facturación está caído, procesará los eventos al volver (tema de mensajería).

## Cómo desplegar los contextos

Un contexto delimitado **no exige** un microservicio:

| Opción | Ventajas | Coste |
|---|---|---|
| **Monolito modular**: un módulo por contexto, con límites comprobados | Despliegue y transacciones sencillos; refactorizar límites es barato | Un solo despliegue y escala conjunta |
| **Servicios separados**: uno o varios por contexto | Despliegue y escala independientes por equipo | Red, consistencia eventual, observabilidad y operación |

Empezar con un monolito modular bien delimitado y separar un contexto cuando haya una razón concreta (escala distinta, equipo independiente, ritmo de despliegue) es lo más prudente. Equivocarse en un límite dentro de un monolito se corrige con una refactorización; entre servicios, con una migración.

## Puntos clave

- La capa anticorrupción traduce el modelo ajeno (`st="00"`, `amt_cents`) al propio (`COBRADO`, `Dinero`) en el borde.
- Ante un estado desconocido, el lado seguro: `PENDIENTE`, no `COBRADO`.
- Entre contextos, eventos de integración versionados, no los objetos internos.
- Un contexto delimitado no es necesariamente un microservicio; el monolito modular es un buen punto de partida.

## Referencias

- Microsoft, [Anti-corruption layer pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer).
- Microsoft, [Using domain analysis to model microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis).
- DDD Crew, [Context Mapping](https://github.com/ddd-crew/context-mapping).
