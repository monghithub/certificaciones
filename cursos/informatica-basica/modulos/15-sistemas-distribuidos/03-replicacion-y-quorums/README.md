# Replicación y quórums

## Objetivos de aprendizaje

- **3.1** Comparar la replicación con líder y la replicación sin líder.
- **3.2** Reconocer las anomalías del retraso de réplica: leer lo que no has escrito y lecturas que retroceden.
- **3.3** Calcular cuándo un quórum R + W > N evita las lecturas antiguas.
- **3.4** Distinguir una lectura linealizable de una serializable en etcd.

Las pruebas usan una simulación en Python de 3 réplicas y un clúster real de etcd 3.6 con 3 nodos. El tema de NoSQL trata los conjuntos de réplicas de MongoDB y CAP; aquí se ven los mecanismos de fondo.

## Con líder o sin líder

| Modelo | Cómo escribe | Ejemplos |
|---|---|---|
| **Con líder** (primario y seguidores) | Todas las escrituras van al líder, que las copia a los seguidores | PostgreSQL, MySQL, MongoDB, etcd |
| **Sin líder** | El cliente, o un coordinador, escribe en varias réplicas a la vez y lee de varias | Cassandra, el Dynamo de Amazon |

Con líder hay un único orden de escrituras, pero el líder es un punto que hay que sustituir si cae (lección 4). Sin líder, cualquier réplica acepta escrituras, y los conflictos se resuelven con marcas de tiempo o relojes vectoriales (lección 2).

## El retraso de réplica

Si los seguidores reciben los cambios **después** de confirmar la escritura (replicación asíncrona), leer de un seguidor puede devolver datos antiguos:

```mermaid
flowchart LR
    U(["<b>Usuario</b>"])
    L[("<b>Líder</b><br/>nombre = Ana")]
    S1[("<b>Seguidor 1</b><br/>nombre = Ana")]
    S2[("<b>Seguidor 2</b><br/>nombre = Anna")]
    U -->|"1 · cambia el nombre"| L
    L -->|"copiado"| S1
    L -.->|"aún no ha llegado"| S2
    U -->|"2 · recarga la página"| S2
    class U actor
    class L,S1 dato
    class S2 aviso
    class S2 foco
```

```nodos
U:
  titulo: Usuario
  texto: Corrige su nombre y, al recargar, ve el antiguo, aunque la escritura se confirmó.
L:
  titulo: Líder
  texto: Confirmó la escritura sin esperar a todos los seguidores.
S1:
  titulo: Seguidor al día
  texto: Ya tiene el cambio.
S2:
  titulo: Seguidor retrasado
  texto: Todavía no le ha llegado el cambio. Si el balanceador manda aquí la lectura, el usuario no ve lo que acaba de escribir.
```

| Anomalía | Qué ve el usuario | Remedio habitual |
|---|---|---|
| **No leer lo propio** | Escribe y, al recargar, no ve su cambio | Leer del líder durante un rato tras escribir, o lo que el propio usuario modifica |
| **Lecturas que retroceden** | Recarga dos veces y el dato va hacia atrás, porque cada lectura tocó un seguidor distinto | Que cada usuario lea siempre de la misma réplica |

## Quórums

En los sistemas sin líder, con **N** réplicas, cada escritura espera la confirmación de **W** y cada lectura consulta **R** y se queda con la versión más reciente. Simulando 10 000 escrituras con N = 3 y una lectura inmediata, antes de que la escritura llegue a las demás réplicas:

```text
W=1 R=1 W+R≤N → lecturas antiguas: 66.7%
W=2 R=1 W+R≤N → lecturas antiguas: 33.2%
W=1 R=2 W+R≤N → lecturas antiguas: 33.9%
W=2 R=2 W+R>N → lecturas antiguas: 0.0%
W=3 R=1 W+R>N → lecturas antiguas: 0.0%
```

Con **R + W > N**, las réplicas leídas y las escritas siempre comparten al menos una, así que la lectura ve la última versión. Es la regla del Dynamo de Amazon, y los niveles `QUORUM` de Cassandra son su versión: mayoría de escritura más mayoría de lectura. Elegir W y R reparte el coste: W = 3 hace lentas las escrituras y las bloquea si cae una réplica; R = 3 hace lo mismo con las lecturas.

Incluso con quórum hay casos límite, como una escritura que falla a medias o relojes desajustados con «gana la última escritura». Jepsen ha documentado muchos.

## Linealizable o serializable en etcd

etcd replica con líder y ofrece dos tipos de lectura. En un clúster de 3, se aísla un seguidor, se cambia `stock` de 5 a 0 en la mayoría y se lee del seguidor aislado:

```text
lectura serializable en el seguidor aislado:
5
lectura linealizable (por defecto) en el seguidor aislado:
Error: context deadline exceeded
```

| Lectura | Qué hace | Resultado en la prueba |
|---|---|---|
| **Linealizable** (por defecto) | Confirma con la mayoría que tiene lo último antes de responder | Falla: el nodo aislado no puede confirmarlo |
| **Serializable** (`--consistency=s`) | Responde con lo que tiene, sin preguntar | Responde rápido, pero un **dato antiguo**: 5 en lugar de 0 |

Al reconectar el seguidor, se puso al día en unos 3 segundos. La elección es la de CAP en pequeño: durante la partición, la lectura linealizable prefiere fallar a mentir, y la serializable prefiere responder aunque sea con algo antiguo.

## Puntos clave

- Con líder hay un orden único de escrituras; sin líder, cualquier réplica escribe y hay que resolver conflictos.
- La replicación asíncrona permite leer datos antiguos de un seguidor, aunque la escritura se confirmara.
- Para que un usuario vea lo que escribe, se lee del líder lo que acaba de modificar.
- Con R + W > N, toda lectura toca al menos una réplica con la última escritura; en la simulación, 0 % de lecturas antiguas.
- En etcd, la lectura linealizable consulta a la mayoría y falla si no puede; la serializable responde con lo que tiene, aunque sea antiguo.

## Referencias

- DeCandia y otros, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) (2007).
- Apache Cassandra, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html).
- etcd, [KV API guarantees](https://etcd.io/docs/v3.6/learning/api_guarantees/).
- Jepsen, [Consistency Models](https://jepsen.io/consistency).
