# Publicar eventos de forma fiable

## Objetivos de aprendizaje

- **2.1** Explicar el problema de la doble escritura.
- **2.2** Implementar el patrón outbox con una tabla y un proceso de reenvío.
- **2.3** Comparar el reenvío por consulta con la captura de cambios (CDC).
- **2.4** Combinar outbox con consumidores idempotentes.

Lo que se describe aquí se ha probado con PostgreSQL 17, Kafka 4.1 y Python (psycopg y confluent-kafka).

## El problema de la doble escritura

Un servicio guarda un pedido y publica `PedidoCreado`:

```python
db.guardar(pedido)          # 1. base de datos
broker.publicar(evento)     # 2. broker
```

Son dos sistemas distintos y no hay una transacción que los cubra a la vez:

- Si el paso 2 falla (el broker está caído), el pedido existe pero **nadie se entera**.
- Si se publica primero y luego falla la base de datos, se anuncia un pedido **que no existe**.

Las transacciones distribuidas (*two-phase commit*) no suelen ser una opción: muchos brokers no las soportan y acoplan el servicio a ambos sistemas.

## El patrón outbox

La solución de microservices.io: el servicio **guarda el mensaje en la base de datos, dentro de la misma transacción** que el cambio de negocio, en una tabla *outbox*. Un **proceso aparte** lee esa tabla y publica en el broker.

```mermaid
flowchart LR
    SRV["<b>Servicio de pedidos</b>"]
    subgraph BD["<b>PostgreSQL</b><br/>una sola transacción"]
        P[("<b>pedidos</b>")]
        O[("<b>outbox</b>")]
    end
    REL["<b>Reenviador</b><br/>proceso aparte"]
    K["<b>Kafka</b><br/>pedidos-eventos"]
    CON["<b>Consumidores</b>"]
    SRV -->|"INSERT"| P
    SRV -->|"INSERT"| O
    O -->|"SELECT … SKIP LOCKED"| REL
    REL -->|"produce"| K
    K --> CON
    class SRV servicio
    class P,O dato
    class REL proceso
    class K componente
    class CON actor
    class O foco
```

```nodos
SRV:
  titulo: Servicio de pedidos
  texto: Hace el cambio de negocio y guarda el evento en la misma transacción. No habla con el broker.
BD:
  titulo: Una sola transacción
  texto: El pedido y su evento se confirman juntos o ninguno. Así desaparece el problema de la doble escritura.
  seccion: 09-arquitectura-dirigida-por-eventos/02-publicar-de-forma-fiable#el-problema-de-la-doble-escritura
P:
  titulo: Tabla pedidos
  texto: El estado de negocio que se quiere cambiar.
O:
  concepto: outbox
REL:
  titulo: Reenviador (relay)
  texto: Lee las filas pendientes en orden, las publica y las marca como enviadas. Con FOR UPDATE SKIP LOCKED pueden correr varias instancias sin publicar lo mismo.
K:
  titulo: Kafka
  texto: Recibe los eventos con la clave del agregado, que mantiene el orden por pedido.
CON:
  titulo: Consumidores
  texto: Pueden recibir un evento más de una vez (si el reenviador cae entre publicar y marcar), así que deben ser idempotentes.
  seccion: 09-arquitectura-dirigida-por-eventos/02-publicar-de-forma-fiable#al-menos-una-vez-otra-vez
```

```python
def crear_pedido(cliente, total):
    pid = uuid.uuid4()
    with psycopg.connect(DSN) as c, c.transaction():
        c.execute("INSERT INTO pedidos VALUES (%s, %s, %s)", (pid, cliente, total))
        c.execute("INSERT INTO outbox (agregado, tipo, carga) VALUES (%s, 'PedidoCreado', %s)",
                  (pid, json.dumps({"pedido": str(pid), "cliente": cliente, "total": str(total)})))
    return pid
```

El pedido y su evento se confirman **juntos o ninguno**. En la prueba, un pedido con total negativo violó la restricción `CHECK` y **no dejó ni pedido ni evento**.

El proceso de reenvío (*relay*):

```python
filas = c.execute("SELECT id, agregado, tipo, carga FROM outbox "
                  "WHERE NOT enviado ORDER BY id FOR UPDATE SKIP LOCKED").fetchall()
for oid, agregado, tipo, carga in filas:
    productor.produce("pedidos-eventos", key=str(agregado), value=json.dumps(carga),
                      headers={"tipo": tipo, "id-evento": str(oid)})
productor.flush(10)
c.execute("UPDATE outbox SET enviado = true WHERE id = ANY(%s)", ([f[0] for f in filas],))
```

- `ORDER BY id` publica en el orden en que se crearon; la clave del agregado mantiene el orden por pedido en Kafka.
- `FOR UPDATE SKIP LOCKED` permite tener varias instancias del reenviador sin que publiquen las mismas filas.

## Al menos una vez, otra vez

En la prueba se simuló que el reenviador se caía **después de publicar y antes de marcar** las filas como enviadas. La siguiente ejecución volvió a publicar el mismo evento: el consumidor recibió **2 mensajes** del mismo pedido. El outbox garantiza **al menos una vez**, no exactamente una vez.

Por eso el consumidor debe ser **idempotente**. El de la prueba crea la factura con `INSERT … ON CONFLICT (pedido) DO NOTHING`: recibió 2 mensajes y creó **1 factura**. Incluir un identificador de evento (aquí, la cabecera `id-evento`) facilita descartar duplicados.

## Consultar la tabla o leer el registro de la base de datos

| Forma de reenviar | Cómo | A favor | En contra |
|---|---|---|---|
| **Consulta periódica** (*polling*) | Un proceso consulta la tabla cada poco | Sencillo, solo SQL | Latencia del intervalo y carga de consultas |
| **Captura de cambios** (CDC) | Una herramienta como Debezium lee el registro de transacciones de la base de datos y publica cada fila nueva de la outbox | Latencia baja, sin consultas | Otra pieza de infraestructura que operar |

Debezium incluye un enrutador específico para tablas outbox.

## Puntos clave

- Escribir en la base de datos y publicar en el broker por separado deja datos incoherentes si falla uno de los dos.
- Outbox: el evento se guarda en una tabla en la misma transacción que el cambio; otro proceso lo publica.
- Si la transacción se deshace, no queda evento.
- El reenvío puede repetir mensajes: el consumidor debe ser idempotente.
- El reenvío puede ser por consulta periódica o con captura de cambios (Debezium).

## Referencias

- microservices.io, [Pattern: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html).
- Debezium, [Outbox Event Router](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html).
