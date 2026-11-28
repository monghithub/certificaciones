# Consenso

## Objetivos de aprendizaje

- **4.1** Explicar cómo Raft elige un líder y confirma operaciones por mayoría.
- **4.2** Calcular cuántos fallos tolera un clúster según su tamaño.
- **4.3** Predecir qué hace un clúster de etcd ante la caída del líder, una partición o la pérdida de la mayoría.
- **4.4** Usar leases y tokens de fencing para que solo una instancia haga un trabajo.

Todas las pruebas son con un clúster de tres nodos de etcd 3.6.6 en Docker, provocando los fallos con `docker kill` y `docker network disconnect`.

## Para qué sirve el consenso

Muchos problemas se reducen a que varios nodos **acuerden algo** aunque alguno falle: quién es el líder, qué configuración está vigente, quién tiene un cerrojo, en qué orden van las operaciones. etcd, que guarda el estado de Kubernetes, resuelve eso con **Raft**.

## Raft en pocas reglas

1. Cada nodo es **seguidor**, **candidato** o **líder**. El tiempo se divide en **términos** numerados, con un líder como mucho por término.
2. El líder manda latidos (cada 100 ms en etcd). Si un seguidor no oye ninguno en el **election timeout** (1000 ms por defecto en etcd), se presenta como candidato en un término nuevo.
3. Gana quien obtiene los votos de la **mayoría**. Un nodo vota a un solo candidato por término.
4. El líder añade cada escritura a su registro y la copia a los seguidores. La escritura se **confirma** cuando la tiene la mayoría.

```mermaid
stateDiagram-v2
    Seguidor --> Candidato: sin latidos en el election timeout
    Candidato --> Lider: votos de la mayoría
    Candidato --> Seguidor: otro gana o hay término mayor
    Candidato --> Candidato: empate, nuevo término
    Lider --> Seguidor: ve un término mayor
    state "Líder" as Lider
```

```nodos
Seguidor:
  titulo: Seguidor
  texto: Recibe el registro del líder y vota en las elecciones.
Candidato:
  titulo: Candidato
  texto: Sube el término y pide votos. Necesita la mayoría del clúster, no de los nodos que ve.
Lider:
  concepto: raft
```

## Mayoría y tamaño del clúster

La mayoría de N nodos es N/2 + 1 (división entera):

| Nodos | Mayoría | Fallos tolerados |
|---|---|---|
| 1 | 1 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 2 |

Un cuarto nodo **no tolera más fallos** que tres, y hay un nodo más que puede fallar. Por eso etcd recomienda un número impar de miembros.

## Tres fallos provocados

**La caída del líder.** Matando el líder con SIGKILL, las escrituras volvieron a aceptarse a los **1188 ms**: el election timeout más la elección. Con `docker stop`, que manda SIGTERM, fueron **411 ms**, porque etcd traspasa el liderazgo antes de apagarse. Durante la elección no se aceptan escrituras.

**Una partición que aísla al líder.** Con el líder `e2` desconectado de la red:

```text
  e1:2379  líder=false  term=3
  e3:2379  líder=true   term=3
--- escribir en el antiguo líder aislado:
Error: context deadline exceeded
--- escribir en la mayoría:
OK
--- reconecto
saldo
200
```

Los dos nodos con mayoría eligieron a `e3` en el término 3. El antiguo líder no pudo confirmar nada, porque solo se tenía a sí mismo: **no hay dos líderes que acepten escrituras** (*split brain*). Al reconectar, recibió el valor escrito en la mayoría.

**La pérdida de la mayoría.** Con dos de tres nodos parados:

```text
put pedido:3 creado                    → Error: etcdserver: request timed out
get pedido:1                           → Error: context deadline exceeded
get pedido:1 --consistency=s           → creado
```

El nodo superviviente no acepta escrituras ni lecturas linealizables; solo responde lecturas serializables, posiblemente antiguas (lección 3). Elige consistencia: prefiere no responder a responder algo que la mayoría podría contradecir.

## Leases y tokens de fencing

Una aplicación con varias instancias que debe facturar **una sola vez** puede usar etcd para elegir quién lo hace. Se concede un **lease** con caducidad y se escribe una clave asociada a él:

```text
lease 625fa1fbe36baf05 de 5 s
create_revision (token): 3
tras 7 s sin renovar, líneas de get: 0
put lider/facturacion instancia-B → nuevo create_revision: 5
```

Si la instancia A deja de renovar el lease, porque cayó o se quedó aislada, la clave desaparece y B la toma. Pero queda un problema, que Martin Kleppmann describe: A pudo quedarse **congelada**, por ejemplo en una pausa larga del recolector de basura, y al despertar **cree que sigue siendo la dueña**.

La solución es el **token de fencing**: un número que crece con cada concesión. La `create_revision` de etcd sirve: 3 para A, 5 para B. El recurso protegido (la base de datos de facturas) recuerda el último token que ha visto y **rechaza los menores**. Cuando A despierta y escribe con el 3, se rechaza, porque ya vio el 5.

## Puntos clave

- Raft elige un líder por mayoría en cada término, y una escritura se confirma cuando la tiene la mayoría.
- Un clúster de N nodos tolera la caída de la minoría: 3 nodos toleran 1, y 5 toleran 2.
- Un número par de nodos no tolera más fallos que el impar anterior.
- Al matar el líder de etcd, las escrituras volvieron en unos 1,2 s, el election timeout de 1 s más la elección.
- En una partición solo el lado con mayoría escribe; el antiguo líder aislado no puede confirmar nada.
- Sin mayoría, etcd no acepta escrituras ni lecturas linealizables.
- Un lease caduca si no se renueva; un token de fencing impide que un antiguo dueño congelado escriba.

## Referencias

- Diego Ongaro y John Ousterhout, [In Search of an Understandable Consensus Algorithm](https://raft.github.io/raft.pdf), y [raft.github.io](https://raft.github.io/).
- etcd, [Failure modes](https://etcd.io/docs/v3.6/op-guide/failures/), [FAQ](https://etcd.io/docs/v3.6/faq/) y [Tuning](https://etcd.io/docs/v3.6/tuning/).
- Martin Kleppmann, [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html).
