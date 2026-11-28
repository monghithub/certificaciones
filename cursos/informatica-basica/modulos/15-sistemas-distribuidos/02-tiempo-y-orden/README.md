# Tiempo y orden

## Objetivos de aprendizaje

- **2.1** Distinguir el reloj de pared del reloj monótono y usar cada uno para lo suyo.
- **2.2** Explicar por qué «gana la última escritura» puede perder la escritura posterior.
- **2.3** Ordenar eventos con relojes de Lamport.
- **2.4** Reconocer cuándo hace falta algo más que un reloj lógico: relojes vectoriales o un único ordenador.

Las pruebas son de Python 3.12 en Linux, con simulaciones de varios procesos.

## Dos relojes

Python, como Java o Go, ofrece dos relojes muy distintos:

```text
time      implementation='clock_gettime(CLOCK_REALTIME)',  monotonic=False, adjustable=True
monotonic implementation='clock_gettime(CLOCK_MONOTONIC)', monotonic=True,  adjustable=False
```

| Reloj | Qué da | Para qué |
|---|---|---|
| **De pared** (`time.time()`, `Instant.now()`) | La hora del día | Mostrar fechas, registros |
| **Monótono** (`time.monotonic()`, `System.nanoTime()`) | Un contador que solo avanza | Medir duraciones y timeouts |

La documentación de Python avisa: `time()` puede devolver un valor **menor** que una llamada anterior si se atrasa el reloj del sistema, por ejemplo cuando NTP lo corrige. Un timeout calculado con el reloj de pared puede no vencer nunca, o vencer al instante. El monótono «no se ve afectado por los cambios del reloj del sistema», pero su origen no está definido: solo sirve para restar dos lecturas de la misma máquina.

## Relojes desajustados

Cada máquina tiene su reloj, y NTP los acerca, pero no los iguala: unos milisegundos de diferencia son normales, y más tras un problema de red. Muchas bases de datos resuelven las escrituras en conflicto con **«gana la última escritura»** (*last write wins*): se queda la de marca de tiempo mayor. Cassandra lo hace así, y su documentación pide sincronizar los relojes con NTP porque su corrección depende de ello.

Con el reloj de B atrasado 120 ms respecto al de A:

```text
A escribe precio=10; 50 ms después B escribe precio=12. Con «gana la marca más reciente» queda: precio=10
```

La escritura que de verdad fue posterior **se pierde sin error**: la marca de B (70 ms por detrás de la de A) parece más antigua.

## Relojes de Lamport

Leslie Lamport propuso en 1978 un reloj **lógico** que no mide tiempo, sino causalidad:

1. Cada proceso suma 1 a su contador en cada evento.
2. Al enviar un mensaje, adjunta su contador.
3. Al recibir, pone su contador en el máximo entre el suyo y el recibido, más 1.

```mermaid
sequenceDiagram
    participant A as Pedidos
    participant B as Pagos
    participant C as Envíos
    Note over A: crea pedido · L=1
    A->>B: pedido creado · L=2
    Note over B: recibe · L=3
    Note over C: actualiza catálogo · L=1
    B->>C: pago hecho · L=4
    Note over C: recibe · L=5
```

```nodos
A:
  concepto: reloj-de-lamport
B:
  titulo: Salta al recibir
  texto: Su contador estaba en 0; al recibir L=2 pasa a 3, por encima de lo recibido.
C:
  titulo: Eventos concurrentes
  texto: «Actualiza catálogo» (L=1) no tiene relación con el pedido. Su número menor no significa que ocurriera antes en el tiempo real.
```

La salida de la simulación:

```text
A: crea pedido                  L=1
A: envía «pedido creado»        L=2
B: recibe «pedido creado»       L=3
B: envía «pago hecho»           L=4
C: actualiza catálogo           L=1
C: recibe «pago hecho»          L=5
```

La garantía va en un solo sentido: **si un evento causa otro, el primero tiene un número menor**. Al revés no: que C tenga L=1 en «actualiza catálogo» no dice si fue antes o después de «crea pedido»; son **concurrentes**.

## Cuando hace falta más

| Necesidad | Herramienta |
|---|---|
| Orden compatible con la causalidad | Reloj de Lamport |
| Saber si dos eventos son concurrentes, para detectar conflictos | **Reloj vectorial**: un contador por proceso. Lo usaba el Dynamo original |
| Un orden total que todos acepten | Un único **líder** que numera las operaciones, o consenso (lección 4) |
| Hora real con margen de error acotado | Relojes con incertidumbre explícita, como TrueTime de Google Spanner |

## Puntos clave

- Mide duraciones y timeouts con el reloj monótono; el de pared puede ir hacia atrás.
- Los relojes de distintas máquinas nunca coinciden del todo.
- «Gana la última escritura» con relojes desajustados puede perder la escritura posterior, sin error.
- Un reloj de Lamport garantiza que la causa tiene un número menor que el efecto.
- Un número de Lamport menor no implica que el evento fuera antes: puede ser concurrente.
- Para detectar conflictos hacen falta relojes vectoriales; para un orden total, un líder o consenso.

## Referencias

- Leslie Lamport, [Time, Clocks, and the Ordering of Events in a Distributed System](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) (1978).
- Python, [time](https://docs.python.org/3/library/time.html).
- Apache Cassandra, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html).
