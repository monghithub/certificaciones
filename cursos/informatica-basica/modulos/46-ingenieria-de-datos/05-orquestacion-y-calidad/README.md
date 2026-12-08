# Orquestación y calidad de datos

## Objetivos de aprendizaje

- **5.1** Explicar qué aporta un orquestador (dependencias, planificación, reintentos, historial) y elegir uno.
- **5.2** Diseñar cargas idempotentes que se puedan reintentar sin duplicar ni perder datos.
- **5.3** Particionar un *pipeline* por fecha y recargar periodos pasados con un *backfill*.
- **5.4** Definir contratos de datos y vigilar la frescura, el volumen y los nulos.

Las cargas de esta lección se probaron en Python 3.15.2 con DuckDB 2.0.1 y **Dagster 1.13.31**, ejecutando los activos dentro del propio proceso (`dagster.materialize`), sin servidor web ni puertos abiertos. El contrato de datos se probó con dbt-core 1.12.7.

## Qué hace un orquestador

Un *pipeline* real son decenas de pasos: extraer de varias fuentes, ejecutar dbt, refrescar un cuadro de mando. Un `cron` que lanza un *script* no basta, porque no sabe qué paso depende de cuál, no reintenta, no recuerda qué días se cargaron bien y no avisa de lo que falla. Un **orquestador** se ocupa de eso:

- **Dependencias:** los pasos forman un **DAG** y cada uno se ejecuta cuando han terminado los que necesita.
- **Planificación:** cada día a las 6:00, o cuando llega un fichero.
- **Reintentos:** si un paso falla por un error transitorio (la fuente no responde), se repite tras una espera.
- **Historial y particiones:** qué se ejecutó, cuándo, con qué resultado y para qué día.

| Herramienta | Modelo | Encaja cuando |
|---|---|---|
| **Apache Airflow** | DAG de **tareas** definido en Python | Es el más extendido y tiene integraciones para casi todo; necesita varios servicios en marcha, como el planificador y una base de metadatos |
| **Dagster** | Grafo de **activos** (*assets*): las tablas que se producen | Se piensa en términos de datos, con particiones y comprobaciones de calidad integradas |
| **Prefect** | Funciones Python decoradas como *flows* y *tasks* | Se quiere orquestar código Python existente con poco cambio |

En el laboratorio se usó Dagster porque se puede ejecutar en un solo proceso de Python; Airflow habría exigido levantar sus servicios en un servidor compartido para demostrar lo mismo. Los conceptos (DAG, reintentos, particiones, *backfill*) son los mismos en los tres.

```mermaid
flowchart LR
    RAW["<b>raw.pedidos</b><br/>origen"]
    V["<b>ventas_dia</b><br/>partición diaria, reintentos"]
    CN{"<b>Sin clientes nulos</b><br/>comprobación bloqueante"}
    CV{"<b>Volumen razonable</b><br/>comprobación que avisa"}
    R["<b>resumen_dia</b><br/>activo derivado"]
    RAW --> V
    V --> CN
    V -.-> CV
    CN -->|pasa| R
    class RAW dato
    class V,R dato
    class CN,CV decision
    class V,CN foco
```

```nodos
RAW:
  titulo: Origen
  texto: Los pedidos del esquema raw de la lección 4, abiertos en solo lectura.
V:
  titulo: ventas_dia
  texto: Activo particionado por día. Cada ejecución carga un solo día con borrado e inserción en una transacción, y tiene RetryPolicy(max_retries=2, delay=1).
  seccion: 46-ingenieria-de-datos/05-orquestacion-y-calidad#cargas-idempotentes
CN:
  titulo: Comprobación bloqueante
  texto: Un asset_check con blocking=True. Si falla, Dagster no ejecuta los activos que dependen de ventas_dia.
  seccion: 46-ingenieria-de-datos/05-orquestacion-y-calidad#contratos-y-observabilidad
CV:
  titulo: Comprobación que avisa
  texto: Compara las filas de cada día con la media. Si falla, queda registrado, pero no detiene nada.
R:
  titulo: resumen_dia
  texto: Pedidos e importe por día. Solo se calcula si ventas_dia ha pasado la comprobación bloqueante.
```

## Cargas idempotentes

Los reintentos solo son seguros si la carga es **idempotente**: ejecutarla una o varias veces deja el mismo resultado. Se probó cargando un día de 10 000 pedidos (1 314 956,65 €) con tres estrategias:

| Estrategia | Primera ejecución | Reintento | Fallo a mitad y reintento |
|---|---|---|---|
| `INSERT` (*append*) | 10 000 filas | **20 000 filas**, importe doble | 5000 filas tras el fallo, **15 000** tras el reintento |
| `DELETE` del día + `INSERT`, en una transacción | 10 000 | 10 000 | 10 000 tras el fallo (*rollback*), 10 000 tras el reintento |
| `MERGE` por `pedido_id` | 10 000 | 10 000 | — |

El caso del fallo a mitad es el más traicionero: la carga insertaba en dos lotes, se cayó tras el primero, y el reintento volvió a insertarlo todo. Quedaron 15 000 filas con 10 000 pedidos distintos, y **ningún error**.

```mermaid
sequenceDiagram
    participant O as Orquestador
    participant C as Carga del día
    participant D as Tabla destino
    O->>C: ejecutar 2025-03-05
    C->>D: BEGIN y DELETE WHERE fecha = día
    C->>D: INSERT primer lote
    C--xO: falla la red
    Note over C,D: ROLLBACK: el día queda como estaba
    O->>C: reintento
    C->>D: BEGIN, DELETE, INSERT, INSERT, COMMIT
    Note over D: 10 000 filas, igual que con una sola ejecución
```

```nodos
O:
  titulo: Orquestador
  texto: Reintenta el paso que falla. No sabe qué ha escrito el paso antes de caerse; por eso la carga debe tolerar repetirse.
  seccion: 46-ingenieria-de-datos/05-orquestacion-y-calidad#qué-hace-un-orquestador
C:
  concepto: idempotencia
D:
  titulo: Tabla destino
  texto: Se sustituye la partición del día completa. Lo que hubiera de un intento anterior se borra dentro de la misma transacción.
```

`MERGE` también resistió el reintento, pero falló en otro caso. El origen corrigió el importe de un pedido y **anuló** otro (lo borró). Tras repetir el `MERGE`, la corrección llegó, pero el pedido anulado **siguió en el destino**: 10 000 filas en lugar de 9999. `MERGE` solo ve lo que viene en el origen; hace falta añadir `WHEN NOT MATCHED BY SOURCE … THEN DELETE` (que DuckDB 2.0.1 admite), acotado al día que se carga. El borrado e inserción de la partición, en cambio, dio 9999 filas sin más.

```sql
MERGE INTO destino USING (SELECT * FROM origen WHERE fecha = DATE '2025-03-05') AS o
ON destino.pedido_id = o.pedido_id
WHEN MATCHED THEN UPDATE SET importe = o.importe, fecha = o.fecha
WHEN NOT MATCHED THEN INSERT VALUES (o.pedido_id, o.fecha, o.importe)
WHEN NOT MATCHED BY SOURCE AND destino.fecha = DATE '2025-03-05' THEN DELETE;
```

| Situación | Opción |
|---|---|
| Se recarga un periodo completo (un día, un mes) | Borrar la partición e insertar, en una transacción |
| Llegan cambios sueltos con clave (actualizaciones de pedidos) | `MERGE` por clave; con borrado por origen si el origen puede anular |
| Solo llegan eventos nuevos e inmutables, con identificador | Insertar ignorando los identificadores ya presentes |
| Cualquier carga que un orquestador pueda reintentar | Nunca un `INSERT` a secas |

## Particiones y *backfill*

Particionar el *pipeline* por fecha (no solo los ficheros, como en la lección 2) significa que **cada ejecución procesa un día concreto**, que se recibe como parámetro, en lugar de «lo de ayer» según el reloj. En Dagster:

```python
DIAS = dg.DailyPartitionsDefinition(start_date="2025-03-01", end_date="2025-03-12")

@dg.asset(partitions_def=DIAS, retry_policy=dg.RetryPolicy(max_retries=2, delay=1))
def ventas_dia(context: dg.AssetExecutionContext):
    dia = context.partition_key          # "2025-03-02"
    ...  # BEGIN; DELETE WHERE fecha = dia; INSERT ...; COMMIT
```

Un ***backfill*** es ejecutar el *pipeline* para periodos pasados: el primer día de vida del *pipeline*, o tras corregir un error en la transformación. Con particiones e idempotencia, es tan simple como lanzar las particiones afectadas. En el laboratorio se cargaron del 1 al 3 de marzo:

```text
2025-03-01 ok reintentos 0
2025-03-02 ok reintentos 1     (el primer intento falló: «la fuente no responde»)
2025-03-03 ok reintentos 0
```

Cada día quedó con 10 000 filas. Relanzar el 1 de marzo lo volvió a cargar y siguió con 10 000: la partición se sustituye, no se acumula.

| Situación | Opción |
|---|---|
| Cargas diarias que pueden fallar o repetirse | Particionar por día y recibir la fecha como parámetro |
| Se corrige la lógica y hay que recalcular un año | *Backfill* de las particiones afectadas, en paralelo limitado |
| El paso depende de «ahora» (`current_date`) | Cambiarlo por la fecha de la partición; si no, un *backfill* cargaría hoy una y otra vez |

## Contratos y observabilidad

Las pruebas de la lección 4 comprueban reglas sobre los datos. Dos ideas lo completan.

**Contrato de datos.** Un acuerdo explícito entre quien produce un dato y quien lo consume: qué columnas, de qué tipo, qué restricciones. En dbt, un modelo con `contract: {enforced: true}` comprueba **antes de construirse** que su `SELECT` produce exactamente las columnas y los tipos declarados. En el laboratorio, `dim_productos` declaraba `producto_id` como `integer`, pero el origen generaba `BIGINT`, y dbt se negó a construirlo:

```text
This model has an enforced contract that failed.
| column_name | definition_type | contract_type | mismatch_reason    |
| producto_id | BIGINT          | INTEGER       | data type mismatch |
```

Una prueba detecta filas malas después de construir; un contrato impide que cambie la **forma** de la tabla sin que nadie lo decida.

**Observabilidad de datos.** Vigilar los datos en producción igual que se vigila un servicio. Las señales básicas son:

| Señal | Pregunta | Ejemplo de comprobación |
|---|---|---|
| **Frescura** | ¿Ha llegado el dato de hoy? | `max(fecha)` comparado con la fecha esperada |
| **Volumen** | ¿Llegan las filas de siempre? | Filas del día frente a la media de los anteriores |
| **Nulos y validez** | ¿Faltan valores o hay valores imposibles? | Recuento de `cliente_id` nulos |
| **Esquema** | ¿Ha cambiado la forma? | Contrato de datos |

En Dagster, cada una se escribe como un `asset_check` asociado al activo. Al cargar el 11 de marzo con los cinco pedidos sucios de la lección 4:

- **Nulos** (bloqueante): falló con 1 nulo, y `resumen_dia` **no se ejecutó**; la ejecución acabó en error.
- **Volumen** (no bloqueante): falló, porque el día tenía 5 filas frente a una media de 7501,25, pero no detuvo nada.

Un matiz importante: `ventas_dia` **sí se escribió** con las filas sucias; la comprobación se ejecuta sobre el activo ya materializado y protege a lo que viene después. Para que ni siquiera la tabla publicada reciba datos malos, se escribe primero en una tabla provisional, se comprueba y solo entonces se publica (el patrón *write-audit-publish*).

| Situación | Opción |
|---|---|
| Un error que haría inservible lo que viene después (nulos en una clave) | Comprobación bloqueante |
| Una señal que puede tener explicación (un festivo con pocas ventas) | Comprobación que avisa |
| Varios equipos consumen una tabla | Contrato de datos en ese modelo |
| Los consumidores no deben ver nunca datos sin validar | Escribir en provisional, comprobar y publicar |

## Puntos clave

- Un orquestador ejecuta los pasos según su DAG, los planifica, los reintenta y guarda el historial por partición.
- Reintentar solo es seguro con cargas idempotentes: un `INSERT` a secas pasó de 10 000 a 20 000 filas al reintentar, y a 15 000 tras un fallo a mitad.
- Borrar la partición e insertar en una transacción resistió el fallo a mitad y el reintento; `MERGE` resistió el reintento, pero sin `WHEN NOT MATCHED BY SOURCE` dejó un pedido anulado en el destino.
- Particionar por fecha y recibir el día como parámetro hace que un *backfill* sea relanzar particiones.
- Un contrato de datos impide que cambie la forma de una tabla: dbt rechazó construir un modelo con `BIGINT` donde el contrato decía `integer`.
- La observabilidad vigila frescura, volumen, nulos y esquema; una comprobación bloqueante detiene lo que viene después, pero no deshace lo ya escrito.

## Referencias

- Dagster, [Assets](https://docs.dagster.io/guides/build/assets), [Partitioning assets](https://docs.dagster.io/guides/build/partitions-and-backfills/partitioning-assets), [Backfilling data](https://docs.dagster.io/guides/build/partitions-and-backfills/backfilling-data), [Op retries](https://docs.dagster.io/guides/build/ops/op-retries) y [Asset checks](https://docs.dagster.io/guides/test/asset-checks).
- Apache Airflow, [DAGs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html), [DAG Runs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html) y [Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html).
- DuckDB, [MERGE INTO Statement](https://duckdb.org/docs/current/sql/statements/merge_into).
- dbt, [Model contracts](https://docs.getdbt.com/docs/collaborate/govern/model-contracts).
- Wikipedia, [Idempotence](https://en.wikipedia.org/wiki/Idempotence) y [Directed acyclic graph](https://en.wikipedia.org/wiki/Directed_acyclic_graph).
