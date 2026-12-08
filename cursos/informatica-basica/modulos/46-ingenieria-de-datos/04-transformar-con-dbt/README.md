# Transformar con SQL y dbt

## Objetivos de aprendizaje

- **4.1** Organizar las transformaciones en modelos SQL enlazados con `source` y `ref`, que forman un grafo de dependencias.
- **4.2** Escribir pruebas de datos genéricas y singulares, y explicar por qué `dbt build` detiene lo que depende de una prueba fallida.
- **4.3** Construir modelos incrementales y elegir su estrategia: `append`, `delete+insert` o `merge`.
- **4.4** Versionar una dimensión con *snapshots* y reconocer el límite de la ventana incremental ante cambios tardíos.

Todo lo de esta lección se ejecutó con **dbt-core 1.12.7** y el adaptador **dbt-duckdb 1.11.1** sobre DuckDB 2.0.1, con un proyecto `tienda` de 6 modelos, 1 *snapshot* y 13 pruebas sobre 100 000 pedidos.

## Modelos, source y ref

**dbt** (*data build tool*) es la «T» de ELT: no extrae ni carga, sino que transforma datos que ya están en el almacén. Cada **modelo** es un fichero `.sql` con un `SELECT`; dbt lo envuelve en el `CREATE VIEW` o `CREATE TABLE` que toque según su **materialización** (`view`, `table`, `incremental`).

Los modelos no escriben nombres de tablas a mano. Leen el bruto con `source()` y otros modelos con `ref()`:

```sql
-- models/staging/stg_pedidos.sql
select pedido_id, fecha, cliente_id, producto_id, cantidad, precio,
       cantidad * precio as importe, estado
from {{ source('raw', 'pedidos') }}
```

```sql
-- models/marts/fct_ventas.sql (fragmento)
from {{ ref('stg_pedidos') }} p
left join {{ ref('dim_clientes') }} c on ...
```

Al compilar, `ref('stg_pedidos')` se convierte en `"lab"."main"."stg_pedidos"`. Pero `ref` hace algo más importante: **declara una dependencia**. Con todas ellas, dbt construye un **grafo dirigido acíclico** (DAG) y ejecuta cada modelo después de los que lee, en paralelo cuando puede (el proyecto usa 4 hilos).

```mermaid
flowchart LR
    subgraph RAW["<b>raw</b> · sources"]
        RP["<b>pedidos</b>"]
        RC["<b>clientes</b>"]
    end
    subgraph STG["<b>staging</b> · vistas"]
        SP["<b>stg_pedidos</b>"]
        SC["<b>stg_clientes</b>"]
    end
    SN["<b>clientes_snapshot</b><br/>SCD tipo 2"]
    subgraph MARTS["<b>marts</b> · tablas"]
        DC["<b>dim_clientes</b>"]
        FV["<b>fct_ventas</b><br/>incremental"]
    end
    RP --> SP
    RC --> SC
    SC --> SN --> DC
    SP --> FV
    DC --> FV
    class RAW,STG,MARTS capa
    class RP,RC dato
    class SP,SC,DC proceso
    class SN componente
    class FV dato
    class FV,SN foco
```

```nodos
RAW:
  titulo: Esquema raw
  texto: El dato tal como llega de la fuente, declarado en sources.yml. dbt no lo modifica; si una transformación estaba mal, se vuelve a construir desde aquí.
STG:
  titulo: Capa staging
  texto: Una vista por tabla de origen que renombra, tipa y calcula columnas sencillas (importe). Es donde se prueban los datos de entrada.
MARTS:
  titulo: Capa marts
  texto: Las tablas del modelo en estrella que consultan los usuarios.
  seccion: 46-ingenieria-de-datos/03-modelado-analitico
RP:
  titulo: raw.pedidos
  texto: 100 000 pedidos del 1 al 10 de marzo de 2025.
RC:
  titulo: raw.clientes
  texto: 1000 clientes con su ciudad y la marca de tiempo actualizado_en, que usa el snapshot.
SP:
  titulo: stg_pedidos
  texto: Vista sobre raw.pedidos con el importe calculado. Tiene las pruebas de unicidad, nulos, valores aceptados y relación con clientes.
SC:
  titulo: stg_clientes
  texto: Vista sobre raw.clientes. Su cliente_id debe ser único y no nulo.
SN:
  concepto: dimension-lenta
DC:
  concepto: dimension
FV:
  concepto: modelo-incremental
```

Las capas son una convención de la guía de estructura de dbt: ***staging*** limpia cada fuente una vez, y los ***marts*** combinan para el negocio. Así, si cambia una fuente, solo hay que tocar su modelo de *staging*.

| Situación | Opción |
|---|---|
| Modelo ligero que se lee poco o que sirve de capa intermedia | `view`: no ocupa espacio y siempre está al día |
| Tabla que consultan los usuarios o que es cara de calcular | `table`: se recalcula entera en cada ejecución |
| Tabla grande que crece con el tiempo | `incremental`: solo procesa lo nuevo |
| Un nombre de tabla escrito a mano en un modelo | Cambiarlo por `ref` o `source`; si no, dbt no conoce la dependencia |

## Pruebas de datos

Una **prueba de datos** es una consulta que devuelve las **filas que incumplen** una regla; si devuelve alguna, la prueba falla. dbt trae cuatro genéricas, que se declaran en YAML:

```yaml
models:
  - name: stg_pedidos
    columns:
      - name: pedido_id
        data_tests: [unique, not_null]
      - name: cliente_id
        data_tests:
          - not_null
          - relationships:
              arguments: {to: ref('stg_clientes'), field: cliente_id}
      - name: estado
        data_tests:
          - accepted_values:
              arguments: {values: ['pagado', 'enviado', 'entregado']}
```

`unique` se compila a un `GROUP BY pedido_id HAVING count(*) > 1`. Las reglas propias se escriben como **pruebas singulares**, un `SELECT` en la carpeta `tests/`:

```sql
-- tests/cantidad_positiva.sql
select pedido_id, cantidad from {{ ref('stg_pedidos') }} where cantidad <= 0
```

### Qué pasa al llegar datos sucios

Con todo en verde (`PASS=20`), se insertaron en `raw.pedidos` cinco filas con un error cada una: un `pedido_id` repetido, un cliente nulo, un cliente que no existe (9999), una cantidad de -2 y un estado `'PAGADO'` en mayúsculas.

```text
$ dbt build
FAIL 1 not_null_stg_pedidos_cliente_id
FAIL 1 cantidad_positiva
FAIL 1 accepted_values_stg_pedidos_estado__pagado__enviado__entregado
FAIL 1 unique_stg_pedidos_pedido_id
FAIL 1 relationships_stg_pedidos_cliente_id__cliente_id__ref_stg_clientes_
SKIP relation main.fct_ventas
Done. PASS=9 WARN=0 ERROR=5 SKIP=6 NO-OP=0 REUSED=0 TOTAL=20
$ echo $?
1
```

Cada prueba detectó su fila. Y lo importante: `dbt build` ejecuta las pruebas de un modelo **antes** que lo que depende de él, así que `fct_ventas` y sus 5 pruebas se **saltaron** (`SKIP=6`). La tabla que consultan los usuarios siguió con sus 100 000 filas buenas, y el código de salida 1 avisa al orquestador.

Con `dbt run`, que solo construye modelos y no ejecuta pruebas, el resultado fue muy distinto: salida 0, `fct_ventas` con **100 004 filas**, 2 sin cliente y 1 con cantidad negativa. Peor aún: el pedido 5 original, del 6 de marzo, **desapareció**, sustituido por el duplicado del 11 de marzo, porque la estrategia incremental borra por `pedido_id` antes de insertar (ver abajo). Ninguna prueba falló porque ninguna se ejecutó.

| Situación | Opción |
|---|---|
| Ejecución programada en producción | `dbt build`: modelos y pruebas en orden, y para lo que depende de un fallo |
| Desarrollo de un modelo concreto | `dbt run -s modelo` y `dbt test -s modelo` |
| Una regla de negocio propia | Prueba singular en `tests/` |
| Una regla que avisa pero no debe parar el proceso | `severity: warn` en la prueba |

## Modelos incrementales

Un modelo `table` se recalcula entero cada vez. Con millones de filas que crecen cada día, eso es caro. Un modelo **incremental** se construye entero la primera vez y, en las siguientes, procesa **solo lo nuevo** y lo mezcla con lo que ya hay:

```sql
{{ config(materialized='incremental',
          unique_key='pedido_id',
          incremental_strategy='delete+insert') }}

select ... from {{ ref('stg_pedidos') }} p ...
{% if is_incremental() %}
where p.fecha >= (select max(fecha) - interval 2 day from {{ this }})
{% endif %}
```

`is_incremental()` es cierto cuando la tabla ya existe; `{{ this }}` es la propia tabla. El filtro reprocesa una **ventana** de dos días hacia atrás, para recoger pedidos que lleguen con retraso. Ese solape es la razón de que la estrategia importe:

| Estrategia | Qué hace | Relanzar el modelo |
|---|---|---|
| `append` | Inserta las filas nuevas | Duplica la ventana: 100 000 → 130 000 → 160 000 filas |
| `delete+insert` | Borra las filas cuyo `unique_key` viene en el lote y luego inserta | 100 000 filas, suma 13 148 814,55, igual tras dos relanzamientos |
| `merge` | Genera un `MERGE INTO`: actualiza las que existen e inserta las nuevas | También 100 000 filas y la misma suma tras dos relanzamientos |

Con `delete+insert`, dbt-duckdb generó esto:

```sql
delete from "lab"."main"."fct_ventas"
where (pedido_id) in (select (pedido_id) from "fct_ventas__dbt_tmp...");
insert into "lab"."main"."fct_ventas" (...) (select ... from "fct_ventas__dbt_tmp...");
```

Una carga que da el mismo resultado se ejecute una o varias veces es **idempotente**, y es lo que permite reintentar sin miedo (lección 5).

## Snapshots y cambios tardíos

Un ***snapshot*** de dbt implementa una dimensión lenta de tipo 2. En cada ejecución compara el origen con lo guardado y, si una fila ha cambiado, cierra la versión anterior y abre otra:

```yaml
snapshots:
  - name: clientes_snapshot
    relation: ref('stg_clientes')
    config:
      unique_key: cliente_id
      strategy: timestamp
      updated_at: actualizado_en
```

Con la estrategia `timestamp`, una fila ha cambiado si su `actualizado_en` es más reciente; la alternativa `check` compara las columnas indicadas. dbt añade cuatro columnas: `dbt_scd_id` (la clave subrogada), `dbt_updated_at`, `dbt_valid_from` y `dbt_valid_to`. Es la tabla de la lección 3, con el cliente 42 en Valencia y luego en Bilbao.

El laboratorio destapó una trampa al combinar *snapshot* e incremental. El cambio de ciudad, con fecha del 6 de marzo a las 10:00, se cargó cuando los hechos ya llegaban al 10 de marzo. La ventana incremental de dos días reprocesó del 8 en adelante, así que los **13 pedidos del 7 de marzo siguieron asignados a Valencia**, aunque la dimensión decía que el cliente ya vivía en Bilbao. Solo `dbt build --full-refresh`, que reconstruye la tabla entera, los pasó a Bilbao.

| Situación | Opción |
|---|---|
| Cambios en la dimensión que llegan con poco retraso | Una ventana incremental que lo cubra |
| Cambios con fecha efectiva muy antigua | Reconstrucción completa (`--full-refresh`) programada, o reprocesar el periodo afectado |
| La tabla es pequeña | `table` en lugar de `incremental`: sin ventanas que vigilar |

## Puntos clave

- dbt transforma con SQL dentro del almacén: cada modelo es un `SELECT` y su materialización decide si es vista, tabla o incremental.
- `ref` y `source` declaran dependencias; con ellas dbt construye el DAG y ejecuta en orden y en paralelo.
- Una prueba de datos es una consulta que devuelve las filas que incumplen la regla; dbt trae `unique`, `not_null`, `accepted_values` y `relationships`, y las singulares se escriben en SQL.
- `dbt build` saltó `fct_ventas` al fallar las pruebas de *staging* y salió con código 1; `dbt run` cargó los datos sucios sin avisar.
- Un modelo incremental reprocesa una ventana; con `append`, relanzarlo duplicó 30 000 filas cada vez; con `delete+insert`, el resultado no cambió.
- Un *snapshot* implementa una dimensión de tipo 2 con `dbt_valid_from` y `dbt_valid_to`.
- La ventana incremental no corrige hechos antiguos cuando una dimensión cambia con fecha atrasada: hace falta un `--full-refresh` o reprocesar ese periodo.

## Referencias

- dbt, [About dbt models](https://docs.getdbt.com/docs/build/models), [ref](https://docs.getdbt.com/reference/dbt-jinja-functions/ref) y [Sources](https://docs.getdbt.com/docs/build/sources).
- dbt, [Add data tests to your DAG](https://docs.getdbt.com/docs/build/data-tests) y [About dbt build command](https://docs.getdbt.com/reference/commands/build).
- dbt, [Configure incremental models](https://docs.getdbt.com/docs/build/incremental-models) y [About incremental strategy](https://docs.getdbt.com/docs/build/incremental-strategy).
- dbt, [Add snapshots to your DAG](https://docs.getdbt.com/docs/build/snapshots).
- dbt, [How we structure our dbt projects](https://docs.getdbt.com/best-practices/how-we-structure/1-guide-overview).
