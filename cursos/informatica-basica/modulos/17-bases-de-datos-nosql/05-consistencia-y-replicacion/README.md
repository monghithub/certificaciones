# Consistencia y replicación

## Objetivos de aprendizaje

- **5.1** Explicar cómo funciona un conjunto de réplicas.
- **5.2** Elegir el nivel de confirmación de las escrituras y el origen de las lecturas.
- **5.3** Razonar sobre consistencia eventual y el teorema CAP.

## Conjuntos de réplicas

En MongoDB, un **conjunto de réplicas** son varios servidores con los mismos datos:

- Un **primario** recibe todas las escrituras.
- Los **secundarios** copian sus operaciones de forma **asíncrona**.
- Si el primario deja de comunicarse más de `electionTimeoutMillis` (**10 s** por defecto), un secundario convoca una elección. Según la documentación, la mediana hasta tener un nuevo primario no suele superar los 12 s.

El laboratorio usó un conjunto de un solo miembro (`--replSet rs0`), suficiente para las transacciones y los flujos de cambios; en producción se usan al menos **tres**, para que haya mayoría tras perder uno.

```mermaid
flowchart LR
    CLI["<b>Aplicación</b>"]
    subgraph RS["<b>Conjunto de réplicas</b><br/>al menos 3 miembros"]
        PRI[("<b>Primario</b><br/>recibe las escrituras")]
        S1[("<b>Secundario</b>")]
        S2[("<b>Secundario</b>")]
    end
    CLI -->|"escritura, w: majority"| PRI
    PRI -.->|"replica de forma asíncrona"| S1
    PRI -.->|"replica de forma asíncrona"| S2
    class CLI actor
    class PRI,S1,S2 dato
    class PRI foco
```

```nodos
CLI:
  titulo: Aplicación
  texto: Con w majority, la escritura se confirma cuando la mayoría de miembros la tiene en su diario. Con w 1 bastaría el primario, y podría perderse si cae antes de replicarla.
  seccion: 17-bases-de-datos-nosql/05-consistencia-y-replicacion#confirmación-de-escrituras
RS:
  concepto: replica-set
PRI:
  titulo: Primario
  texto: El único que acepta escrituras. Si deja de comunicarse más de 10 s (electionTimeoutMillis), los secundarios eligen otro.
S1:
  titulo: Secundario
  texto: Copia las operaciones del primario con algo de retraso. Leer de él puede devolver datos algo antiguos.
  seccion: 17-bases-de-datos-nosql/05-consistencia-y-replicacion#origen-de-las-lecturas
S2:
  titulo: Secundario
  texto: Con tres miembros, perder uno aún deja mayoría para elegir primario y confirmar escrituras.
```

## Confirmación de escrituras

El **write concern** indica cuándo se considera hecha una escritura:

| Valor | Confirmación | Riesgo |
|---|---|---|
| `w: 1` | Cuando la escribe el primario | Si el primario cae antes de replicarla, puede perderse |
| `w: "majority"` | Cuando la mayoría de miembros la tiene en su diario | Más latencia; no se pierde tras un cambio de primario |

Según la documentación, el valor **implícito por defecto** es `w: "majority"` en la mayoría de despliegues.

## Origen de las lecturas

La **read preference** decide a qué miembro se lee. Por defecto, `primary`. Leer de los secundarios reparte la carga, pero la documentación advierte que **todos los modos salvo `primary` pueden devolver datos antiguos**, porque la replicación es asíncrona.

Ejemplo del problema: un usuario cambia su dirección (escritura en el primario) y la página siguiente la lee de un secundario que aún no la tiene: ve la dirección antigua. Para estos casos se lee del primario o se usan **sesiones causalmente consistentes**, que garantizan leer lo propio.

## Consistencia eventual y CAP

Muchas bases distribuidas ofrecen **consistencia eventual**: si dejan de llegar escrituras, todas las réplicas acabarán iguales, pero mientras tanto una lectura puede devolver un valor antiguo (Werner Vogels, 2008).

El **teorema CAP** dice que, ante una **partición de red**, un sistema distribuido debe elegir entre **consistencia** (rechazar operaciones para no dar datos incoherentes) y **disponibilidad** (responder aunque los datos puedan no estar al día). No es una elección para siempre: muchas bases permiten elegir **por operación**, como MongoDB con el write concern, la read preference y el read concern, o Cassandra con su nivel de consistencia.

Preguntas para decidir:

- ¿Qué pasa si el usuario ve un dato de hace dos segundos? Un contador de «me gusta», nada; un saldo bancario, mucho.
- ¿Qué es peor, una respuesta antigua o un error?

## Puntos clave

- Primario para escrituras, secundarios que replican de forma asíncrona y elección automática si el primario cae.
- `w: "majority"` (por defecto) evita perder escrituras confirmadas tras un cambio de primario.
- Leer de secundarios puede devolver datos antiguos; para leer lo propio, primario o sesiones causales.
- Consistencia eventual: las réplicas convergen, pero no al instante.
- CAP: ante una partición, consistencia o disponibilidad; muchas bases permiten elegir por operación.

## Referencias

- MongoDB, [Replication](https://www.mongodb.com/docs/manual/replication/).
- MongoDB, [Write concern](https://www.mongodb.com/docs/manual/reference/write-concern/) y [Read concern](https://www.mongodb.com/docs/manual/reference/read-concern/).
- MongoDB, [Read preference](https://www.mongodb.com/docs/manual/core/read-preference/).
- Werner Vogels, [Eventually Consistent](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html).
