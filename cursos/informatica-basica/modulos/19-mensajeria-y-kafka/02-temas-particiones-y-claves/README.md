# Temas, particiones y claves

## Objetivos de aprendizaje

- **2.1** Describir un tema de Kafka como un registro particionado.
- **2.2** Explicar cómo la clave del mensaje decide la partición y qué orden se garantiza.
- **2.3** Configurar la retención y entender que consumir no borra.

Todo lo de este tema se ha probado con **Apache Kafka 4.1** en un contenedor, con las herramientas de línea de comandos que trae.

## Un tema es un registro particionado

Un **tema** (*topic*) es un flujo de eventos con nombre, como `pedidos`. Se divide en **particiones**: registros **ordenados** a los que solo se añade al final. Cada evento recibe un **offset**, su posición dentro de la partición (0, 1, 2…).

```bash
kafka-topics.sh --bootstrap-server localhost:9092 \
  --create --topic pedidos --partitions 3 --replication-factor 1
```

Las particiones permiten **repartir** el tema entre varios brokers y **leerlo en paralelo**. En producción, cada partición se **replica** en varios brokers (`--replication-factor 3` es lo habitual) para no perder datos si uno cae.

Desde la versión 4.0, Kafka funciona solo en modo **KRaft**, gestionando sus metadatos sin ZooKeeper.

## La clave decide la partición

Cada evento puede llevar una **clave**. Los eventos con la **misma clave van a la misma partición**, y Kafka garantiza que quien lee una partición recibe sus eventos **en el mismo orden en que se escribieron**.

Se enviaron seis pedidos con el cliente como clave y se leyeron indicando partición y offset:

| Partición | Offset | Clave | Valor |
|---|---|---|---|
| 0 | 0 | cliente-3 | pedido-C1 |
| 1 | 0 | cliente-1 | pedido-A1 |
| 1 | 1 | cliente-2 | pedido-B1 |
| 1 | 2 | cliente-1 | pedido-A2 |
| 1 | 3 | cliente-1 | pedido-A3 |
| 1 | 4 | cliente-2 | pedido-B2 |

Los tres pedidos de `cliente-1` están en la misma partición y en orden (A1, A2, A3). En la partición 1 hay además pedidos de `cliente-2`: varias claves pueden compartir partición, y la partición 2 se quedó vacía, porque el reparto depende del *hash* de cada clave.

```mermaid
flowchart LR
    PROD["<b>Productor</b><br/>clave = cliente"]
    subgraph TEMA["<b>Tema pedidos</b><br/>3 particiones"]
        P0["<b>Partición 0</b><br/>0: C1"]
        P1["<b>Partición 1</b><br/>0: A1 · 1: B1 · 2: A2 · 3: A3 · 4: B2"]
        P2["<b>Partición 2</b><br/>vacía"]
    end
    PROD -->|"cliente-3"| P0
    PROD -->|"cliente-1, cliente-2"| P1
    class PROD actor
    class P0,P1,P2 dato
    class P1 foco
```

```nodos
PROD:
  titulo: Productor
  texto: Envía cada pedido con el cliente como clave. El hash de la clave decide la partición.
TEMA:
  concepto: tema-kafka
P0:
  concepto: particion-de-red
P1:
  titulo: Partición 1
  texto: Aquí acaban cliente-1 y cliente-2. Los pedidos de cliente-1 (A1, A2, A3) quedan en orden, intercalados con los de cliente-2. El número antes de cada evento es su offset.
  seccion: 19-mensajeria-y-kafka/02-temas-particiones-y-claves#la-clave-decide-la-partición
P2:
  titulo: Partición 2
  texto: Ninguna de las tres claves cayó aquí. El reparto depende del hash, no de que las particiones se llenen por igual.
```

Consecuencias:

- **El orden solo se garantiza dentro de una partición.** Entre particiones, no hay orden global.
- Si el orden importa **por entidad** (los eventos de un pedido, de una cuenta), usa su identificador como clave.
- Sin clave, los eventos se reparten entre particiones y se pierde ese orden.
- Aumentar después el número de particiones cambia a qué partición va cada clave, y rompe el orden para los eventos nuevos frente a los antiguos. Conviene elegir bien el número desde el principio.

## Consumir no borra

A diferencia de una cola tradicional, en Kafka **los eventos no se borran al consumirlos**. Se conservan según la **retención** del tema, y cada grupo de consumidores lee a su ritmo y puede volver atrás. En la prueba, el tema `pedidos` tenía `cleanup.policy=delete` y, por defecto, el broker guarda los eventos **168 horas** (7 días, `log.retention.hours`), aunque ya se hayan leído.

| Configuración | Efecto |
|---|---|
| `retention.ms` (o `log.retention.hours` en el broker) | Cuánto tiempo se conservan los eventos |
| `retention.bytes` | Tamaño máximo por partición |
| `cleanup.policy=compact` | Conserva solo el **último** evento de cada clave: útil para guardar el estado actual de cada entidad |

## Puntos clave

- Un tema se divide en particiones: registros ordenados donde solo se añade; cada evento tiene un offset.
- Misma clave, misma partición; el orden solo se garantiza dentro de cada partición.
- Usa como clave el identificador de la entidad cuyo orden importa.
- Kafka 4.0 y posteriores funcionan solo con KRaft, sin ZooKeeper.
- Consumir no borra: los eventos se conservan según la retención (por defecto, 7 días); la compactación guarda el último por clave.

## Referencias

- Apache Kafka, [Introduction](https://kafka.apache.org/41/getting-started/introduction/).
- Apache Kafka, [Design](https://kafka.apache.org/41/design/design/).
- Apache Kafka, [Broker configs](https://kafka.apache.org/41/configuration/broker-configs/).
- Apache Kafka, [Upgrading](https://kafka.apache.org/41/getting-started/upgrade/) (KRaft en Kafka 4.0).
