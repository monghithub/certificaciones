# Garantías de entrega

## Objetivos de aprendizaje

- **4.1** Distinguir las entregas como máximo una vez, al menos una vez y exactamente una vez.
- **4.2** Configurar el productor para no perder ni duplicar mensajes al escribir.
- **4.3** Confirmar los offsets en el momento correcto y escribir consumidores idempotentes.
- **4.4** Tratar los mensajes que no se pueden procesar.

## Tres garantías

La documentación de Kafka las define así:

| Garantía | Qué pasa |
|---|---|
| **Como máximo una vez** | Los mensajes pueden perderse, pero nunca se entregan dos veces |
| **Al menos una vez** | Nunca se pierden, pero pueden entregarse más de una vez |
| **Exactamente una vez** | Cada mensaje se procesa una sola vez |

Y añade que el problema tiene **dos mitades**: la durabilidad al **publicar** y la garantía al **consumir**.

## Al publicar

Dos opciones del productor, con sus valores por defecto en Kafka 4.1:

| Opción | Por defecto | Qué hace |
|---|---|---|
| `acks` | `all` | El líder espera a que las réplicas sincronizadas tengan el mensaje antes de confirmarlo. Con `0` no espera nada y se pueden perder mensajes |
| `enable.idempotence` | `true` | Los reintentos por fallos del broker no escriben copias duplicadas del mensaje |

Con los valores por defecto, un productor ni pierde mensajes confirmados por las réplicas ni los duplica al reintentar. Las **transacciones** de Kafka amplían esto para escribir en varios temas y particiones de forma atómica, que es la base de su modo exactamente una vez en flujos que leen y escriben en Kafka.

## Al consumir: cuándo confirmar el offset

El consumidor confirma (*commit*) el offset para indicar «hasta aquí he procesado». El momento decide la garantía:

| Momento | Si el consumidor cae entre medias | Garantía |
|---|---|---|
| Confirmar **antes** de procesar | El mensaje se da por leído sin haberse procesado: se pierde | Como máximo una vez |
| Confirmar **después** de procesar | El mensaje se vuelve a entregar al reiniciar | Al menos una vez |

Lo habitual es **al menos una vez**, y por tanto el consumidor tiene que soportar **duplicados**.

```mermaid
sequenceDiagram
    participant K as Kafka
    participant C as Consumidor
    participant BD as Base de datos
    K->>C: mensaje (offset 41)
    C->>BD: procesa y guarda
    C--xK: cae antes de confirmar
    Note over C: se reinicia
    K->>C: mensaje (offset 41) otra vez
    C->>BD: procesa de nuevo: duplicado
    C->>K: commit offset 42
```

```nodos
K:
  concepto: kafka
C:
  concepto: al-menos-una-vez
BD:
  titulo: Efectos del consumidor
  texto: Como el mensaje llega dos veces, el procesamiento debe ser idempotente (por ejemplo, guardando el id del mensaje procesado).
  seccion: 19-mensajeria-y-kafka/04-garantias-de-entrega#consumidores-idempotentes
```

## Consumidores idempotentes

Un **receptor idempotente** (patrón de *Enterprise Integration Patterns*) puede recibir el mismo mensaje varias veces sin efectos repetidos. Técnicas:

- Guardar el **identificador de cada mensaje procesado** (en la misma transacción que el efecto) y descartar los repetidos.
- Diseñar operaciones que no cambian al repetirse: «fijar el estado del pedido a ENVIADO» en lugar de «sumar uno al contador de envíos».
- Usar la clave natural con una restricción `UNIQUE`: un segundo `INSERT` de la misma factura falla y se ignora.

Fuera de Kafka (una base de datos, una API), el exactamente una vez de Kafka no llega: la combinación que funciona es **al menos una vez más un consumidor idempotente**.

## Mensajes que no se pueden procesar

Un mensaje con datos corruptos que falla siempre puede **bloquear** su partición si el consumidor lo reintenta sin fin. El patrón **canal de mensajes muertos** (*dead letter channel*) lo saca del camino: tras varios intentos, se envía a un tema aparte (por ejemplo, `pedidos.dlq`) con la información del error, el consumidor sigue con el resto, y alguien revisa ese tema después.

## Puntos clave

- Como máximo una vez puede perder; al menos una vez puede duplicar; exactamente una vez requiere cooperación de todo el sistema.
- En Kafka 4.1, el productor usa por defecto `acks=all` y `enable.idempotence=true`.
- Confirmar el offset después de procesar da al menos una vez.
- Con al menos una vez, el consumidor debe ser idempotente.
- Los mensajes que fallan siempre van a un canal de mensajes muertos para no bloquear la partición.

## Referencias

- Apache Kafka, [Design](https://kafka.apache.org/41/design/design/) (semántica de entrega).
- Apache Kafka, [Producer configs](https://kafka.apache.org/41/configuration/producer-configs/).
- Enterprise Integration Patterns, [Idempotent Receiver](https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html) y [Dead Letter Channel](https://www.enterpriseintegrationpatterns.com/patterns/messaging/DeadLetterChannel.html).
