# Grupos de consumidores

## Objetivos de aprendizaje

- **3.1** Explicar cómo se reparten las particiones dentro de un grupo de consumidores.
- **3.2** Usar grupos distintos para que varios sistemas lean el mismo tema.
- **3.3** Seguir el progreso con offsets y lag, y volver a procesar.
- **3.4** Dimensionar el número de consumidores según las particiones.

## Reparto dentro de un grupo

La documentación de Kafka lo resume: cada partición la consume **exactamente un consumidor** de cada grupo suscrito en cada momento. Así, el estado de un grupo es muy pequeño: un **offset por partición**, el del siguiente evento que debe leer.

En la prueba, dos consumidores del grupo `trabajadores` se unieron a un tema de 3 particiones y se enviaron 30 eventos con claves distintas:

| Consumidor | Particiones | Eventos |
|---|---|---|
| 1 | 0 y 1 | 9 + 12 |
| 2 | 2 | 9 |

Ningún evento se procesó dos veces: el grupo funciona como una **cola de trabajo**. Si un consumidor se va, sus particiones pasan a los demás (**reequilibrio**).

## Varios grupos, el mismo tema

Cada **grupo** lleva sus propios offsets. En la prueba:

| Lectura | Eventos recibidos |
|---|---|
| Grupo `facturacion`, primera vez desde el principio | 6 |
| Grupo `facturacion`, otra vez | 0 (ya había confirmado sus offsets) |
| Grupo `envios`, desde el principio | 6 |

Facturación y envíos leen **todo** el tema de forma independiente: entre grupos, Kafka funciona como **publicación-suscripción**.

```mermaid
flowchart LR
    subgraph TEMA["<b>Tema</b><br/>3 particiones"]
        P0["<b>P0</b>"]
        P1["<b>P1</b>"]
        P2["<b>P2</b>"]
    end
    subgraph GT["<b>Grupo trabajadores</b><br/>cola de trabajo"]
        C1["<b>Consumidor 1</b>"]
        C2["<b>Consumidor 2</b>"]
    end
    subgraph GE["<b>Grupo envios</b><br/>lee todo por su cuenta"]
        E1["<b>Consumidor</b>"]
    end
    P0 --> C1
    P1 --> C1
    P2 --> C2
    P0 -.-> E1
    P1 -.-> E1
    P2 -.-> E1
    class P0,P1,P2 dato
    class C1,C2,E1 proceso
    class C2 foco
```

```nodos
TEMA:
  concepto: tema-kafka
P0:
  concepto: particion-de-red
P1:
  concepto: particion-de-red
P2:
  concepto: particion-de-red
GT:
  concepto: grupo-de-consumidores
C1:
  titulo: Consumidor 1
  texto: Recibió las particiones 0 y 1. Con tres particiones y dos consumidores, el reparto no puede ser exacto.
C2:
  titulo: Consumidor 2
  texto: Recibió la partición 2. Ningún evento llega a los dos consumidores del mismo grupo. Si uno se va, el otro hereda sus particiones (reequilibrio).
  seccion: 19-mensajeria-y-kafka/03-grupos-de-consumidores#reparto-dentro-de-un-grupo
GE:
  titulo: Otro grupo
  texto: Cada grupo lleva sus propios offsets y lee todo el tema. Entre grupos, Kafka funciona como publicación-suscripción.
  seccion: 19-mensajeria-y-kafka/03-grupos-de-consumidores#varios-grupos-el-mismo-tema
E1:
  titulo: Consumidor de envíos
  texto: Único miembro de su grupo, así que recibe las tres particiones.
```

## Offsets, lag y reprocesar

```bash
kafka-consumer-groups.sh --bootstrap-server localhost:9092 --describe --group facturacion
```

| Partición | Offset actual | Offset final | Lag |
|---|---|---|---|
| 0 | 1 | 1 | 0 |
| 1 | 5 | 5 | 0 |
| 2 | 0 | 0 | 0 |

El **lag** (offset final menos offset del grupo) es lo que falta por procesar. Vigilarlo es la forma básica de saber si los consumidores dan abasto.

Para **volver a procesar** (corregir un error y repetir), se mueven los offsets del grupo:

```bash
kafka-consumer-groups.sh --bootstrap-server localhost:9092 --group facturacion \
  --topic pedidos --reset-offsets --to-earliest --execute
```

Tras el reinicio, el grupo volvió a recibir los 6 eventos. Se hace con el grupo parado.

## Cuántos consumidores

Como cada partición la lee un solo consumidor del grupo, **el número de particiones es el máximo de paralelismo**:

- Con 3 particiones y 2 consumidores, uno lee dos particiones.
- Con 3 particiones y 3 consumidores, cada uno lee una.
- Con 3 particiones y 5 consumidores, **dos se quedan sin trabajo**.

Para escalar el consumo, primero hacen falta particiones suficientes.

## Puntos clave

- En un grupo, cada partición la lee un solo consumidor: el grupo reparte el trabajo como una cola.
- Cada grupo tiene sus offsets: grupos distintos leen todo el tema, como en publicación-suscripción.
- El lag indica cuánto falta por procesar; vigílalo.
- `--reset-offsets` permite reprocesar, con el grupo parado.
- El número de particiones limita el paralelismo de un grupo.

## Referencias

- Apache Kafka, [Design](https://kafka.apache.org/41/design/design/) (posición del consumidor y grupos).
- Apache Kafka, [Introduction](https://kafka.apache.org/41/getting-started/introduction/).
