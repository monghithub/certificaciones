# Qué significa «dirigido por eventos»

## Objetivos de aprendizaje

- **1.1** Distinguir un evento de un comando.
- **1.2** Reconocer los cuatro patrones que suelen llamarse «dirigidos por eventos».
- **1.3** Elegir entre notificación y transferencia de estado según el caso.

## Eventos y comandos

| | Evento | Comando |
|---|---|---|
| Qué es | Un hecho que **ya ha ocurrido** | Una **petición** de que algo ocurra |
| Nombre | En pasado: `PedidoConfirmado`, `PagoRechazado` | En imperativo: `ReservarStock`, `CobrarPedido` |
| Destinatarios | Cualquiera que esté interesado; el emisor no los conoce | Un destinatario concreto |
| ¿Se puede rechazar? | No: ya pasó | Sí: el destinatario puede negarse |

Mezclarlos causa acoplamiento: un «evento» llamado `EnviarCorreoDeConfirmacion` es en realidad un comando disfrazado, y obliga al emisor a saber qué tiene que hacer otro.

## Cuatro patrones con el mismo nombre

Martin Fowler escribió en 2017 *What do you mean by "Event-Driven"?* tras ver que, en un taller de Thoughtworks, «dirigido por eventos» significaba cosas muy distintas para cada equipo. Distinguió cuatro patrones:

| Patrón | Idea | Ventaja | Riesgo |
|---|---|---|---|
| **Notificación de eventos** | El emisor avisa de un cambio con un evento pequeño y no espera respuesta | Desacopla mucho | Cuesta ver el flujo completo; si el receptor necesita datos, vuelve a llamar al emisor |
| **Transferencia de estado en el evento** | El evento lleva los datos que cambiaron; el receptor mantiene su copia | El receptor no depende de que el emisor esté disponible | Datos duplicados y consistencia eventual |
| **Event sourcing** | Cada cambio de estado se guarda como evento y el estado se reconstruye con ellos | Historial completo y auditable | Complejidad (lección 4) |
| **CQRS** | Modelos distintos para escribir y para leer | Optimizar cada lado | Fowler avisa de que en la mayoría de los sistemas añade complejidad arriesgada |

Fowler señala que CQRS ni siquiera requiere eventos, pero se suele combinar con los anteriores.

## Notificación o transferencia de estado

El servicio de clientes cambia la dirección de Ana. Envíos necesita la dirección para preparar paquetes.

- Con **notificación**, el evento es `ClienteModificado {id: 42}`. Envíos llama a clientes para obtener la dirección nueva. Si clientes está caído, envíos no puede seguir.
- Con **transferencia de estado**, el evento es `DireccionCambiada {id: 42, direccion: "…"}`. Envíos guarda su copia y no vuelve a llamar.

La segunda desacopla más en el tiempo; la primera evita copiar datos y es más simple si el receptor rara vez necesita los detalles.

## Puntos clave

- Un evento es un hecho pasado, sin destinatario concreto; un comando es una petición que se puede rechazar.
- Nombra los eventos en pasado y no disfraces comandos de eventos.
- «Dirigido por eventos» abarca cuatro patrones: notificación, transferencia de estado, event sourcing y CQRS (Fowler, 2017).
- La notificación desacopla, pero el receptor puede depender del emisor para los detalles; la transferencia de estado copia datos para no depender.

## Referencias

- Martin Fowler, [What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html) (2017).
- [CloudEvents](https://cloudevents.io/), especificación para describir eventos de forma común.
