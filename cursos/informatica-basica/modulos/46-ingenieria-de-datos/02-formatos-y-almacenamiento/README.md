# Formatos y almacenamiento: CSV frente a Parquet

## Objetivos de aprendizaje

- **2.1** Explicar por qué el almacenamiento por columnas ocupa menos y lee menos en consultas analíticas.
- **2.2** Describir la estructura de un fichero Parquet: grupos de filas, columnas, páginas y estadísticas.
- **2.3** Aprovechar la poda de columnas, el filtrado por estadísticas y el particionado.
- **2.4** Explicar qué se pierde al guardar datos en CSV: tipos y esquema.

Todas las cifras de esta lección salen de un mismo conjunto de **5 000 000 de ventas** generado con DuckDB 2.0.1 (siete columnas: `venta_id`, `fecha`, `cliente_id`, `producto_id`, `tienda`, `cantidad` y `precio`, de todo 2025 y ordenadas por fecha), leído con DuckDB 2.0.1, Polars 2.1.0 y pyarrow 26.0.1. Las consultas usaron 4 hilos y se da la mediana de 5 a 7 ejecuciones. Los tiempos absolutos dependen de la máquina; las proporciones, mucho menos.

## Filas o columnas

Un CSV guarda la tabla **por filas**: todos los campos de la venta 1, luego todos los de la venta 2… Para sumar el importe por tienda hay que leer y analizar **el fichero entero**, aunque solo hagan falta tres columnas de siete.

Un formato **columnar** guarda juntos todos los valores de cada columna. Eso tiene dos efectos:

- **Se lee solo lo que se usa.** Una consulta que toca tres columnas lee tres columnas.
- **Se comprime mucho mejor.** Los valores de una columna se parecen entre sí (ocho tiendas que se repiten, fechas consecutivas), y las técnicas como el **diccionario** (guardar cada valor distinto una vez y luego solo su número) o la codificación de repeticiones funcionan muy bien.

| Fichero | Tamaño |
|---|---|
| CSV | 232,9 MB |
| Parquet con compresión Snappy | 70,9 MB |
| Parquet con compresión ZSTD | 49,3 MB |
| Parquet ZSTD con las filas desordenadas | 62,3 MB |

El mismo contenido ocupa **4,7 veces menos** en Parquet con ZSTD. La última fila enseña algo menos obvio: **el orden importa**. Con los mismos datos barajados, el Parquet crece un 26 %, porque las columnas ordenadas (sobre todo `fecha`) se comprimen casi a nada.

| Situación | Opción |
|---|---|
| Intercambiar unos pocos datos con una persona o con una hoja de cálculo | CSV |
| Guardar datos para analizarlos, sobre todo si son muchos | Parquet |
| Una aplicación que lee y escribe filas sueltas por clave | Ninguno de los dos: una base OLTP |

## Dentro de un fichero Parquet

Un fichero Parquet no es un bloque de columnas sin más: se divide en **grupos de filas** (*row groups*; DuckDB trabaja mejor con grupos de 100 000 a 1 millón de filas, porque paraleliza por grupo), y dentro de cada grupo, en un **fragmento por columna** (*column chunk*) partido en **páginas**. Al final va el **pie** (*footer*) con el esquema y los metadatos de cada fragmento, entre ellos el **mínimo y el máximo** de sus valores.

```mermaid
flowchart TB
    subgraph F["<b>ventas.parquet</b><br/>49,3 MB"]
        subgraph RG["<b>Grupo de filas 0</b><br/>122 880 filas"]
            C1["<b>Fragmento fecha</b><br/>min 2025-01-01, max 2025-01-09"]
            C2["<b>Fragmento precio</b><br/>páginas comprimidas"]
            C3["<b>Fragmento tienda</b><br/>diccionario de 8 valores"]
        end
        RGN["<b>Grupos 1 a 40</b><br/>misma estructura"]
        P["<b>Pie</b><br/>esquema, estadísticas, posiciones"]
    end
    class F capa
    class RG,RGN componente
    class C1,C2,C3 dato
    class P idea
    class P,C1 foco
```

```nodos
F:
  concepto: parquet
RG:
  titulo: Grupo de filas
  texto: Un bloque de filas que se guarda columna a columna. DuckDB 2.0.1 escribió 41 grupos de 122 880 filas para los 5 millones de ventas.
  seccion: 46-ingenieria-de-datos/02-formatos-y-almacenamiento#dentro-de-un-fichero-parquet
RGN:
  titulo: El resto de grupos
  texto: Cada uno con su fragmento por columna y sus estadísticas, lo que permite saltar grupos enteros.
C1:
  titulo: Estadísticas mínimo y máximo
  texto: Como los datos están ordenados por fecha, cada grupo cubre unos pocos días. Una consulta de marzo puede descartar los grupos cuyo rango no la toca.
  seccion: 46-ingenieria-de-datos/02-formatos-y-almacenamiento#leer-menos
C2:
  concepto: almacenamiento-columnar
C3:
  titulo: Codificación por diccionario
  texto: Los 5 millones de valores de tienda ocupan 1,9 MB porque cada uno se guarda como un número pequeño que apunta a uno de ocho nombres.
P:
  titulo: Pie del fichero
  texto: El lector lee primero el pie y, con el esquema y las estadísticas, decide qué fragmentos leer. Contar las filas del fichero leyó 65,5 kB, porque el recuento ya está en los metadatos.
```

Con pyarrow se ve la estructura real del fichero del laboratorio:

```python
import pyarrow.parquet as pq

m = pq.ParquetFile("ventas.parquet").metadata
print(m.num_row_groups, m.row_group(0).num_rows)    # 41 122880
c = m.row_group(0).column(1)                        # fecha
print(c.compression, c.statistics.min, c.statistics.max)
# ZSTD 2025-01-01 2025-01-09
```

Lo que ocupa cada columna en todo el fichero también es revelador: `cliente_id` (14,1 MB), `precio` (11,0 MB) y `venta_id` (10,3 MB) son casi la mitad, porque tienen muchos valores distintos. `tienda` ocupa 1,9 MB y `fecha`, ordenada, apenas unos kilobytes.

## Leer menos

Un motor de consultas sobre Parquet aplica tres técnicas para no leer lo que no necesita. DuckDB lo muestra con `EXPLAIN ANALYZE`, que indica los datos leídos y los grupos recorridos:

| Consulta | Fichero | Datos leídos | Grupos o ficheros | Tiempo |
|---|---|---|---|---|
| Importe por tienda | CSV | 232,9 MB | todo | 161 ms |
| Importe por tienda | Parquet | 14,6 MB | 41 de 41 grupos | 8 ms |
| `SELECT *` | Parquet | 47,6 MB | 41 de 41 grupos | — |
| Ventas de marzo | CSV | 232,9 MB | todo | 148 ms |
| Ventas de marzo | Parquet ordenado por fecha | 1,6 MB | 5 de 41 grupos | 2,0 ms |
| Ventas de marzo | Parquet desordenado | 18,4 MB | 41 de 41 grupos | 8,1 ms |
| Ventas de marzo | Parquet particionado por mes | 1,1 MB | 1 de 12 ficheros | 2 ms |

- **Poda de columnas** (*projection pushdown*): la consulta por tienda solo usa `tienda`, `cantidad` y `precio`, así que lee 14,6 MB de 49,3. Un `SELECT *` lee 47,6 MB: pedir columnas que no se usan tiene un coste real.
- **Filtrado por estadísticas** (*predicate pushdown*): con el filtro de marzo, DuckDB mira el mínimo y el máximo de `fecha` de cada grupo y solo lee **5 de 41**. Con las filas barajadas, cada grupo contiene fechas de todo el año, ningún grupo se puede descartar y se leen los 41. **El orden de escritura decide cuánto sirven las estadísticas.**
- **Particionado** (*partitioning*): se escribe un directorio por valor de una columna, al estilo de Hive (`ventas_part/mes=3/data_0.parquet`). El filtro `mes = 3` descarta 11 de los 12 ficheros sin abrirlos. Ojo: cada mes ocupa aquí unos 4 MB, muy por debajo de los 100 MB por partición que recomienda la documentación de DuckDB; con este volumen, el particionado es más didáctico que necesario, y el fichero ordenado da casi lo mismo.

```sql
COPY (SELECT *, month(fecha) AS mes FROM ventas)
  TO 'ventas_part' (FORMAT parquet, COMPRESSION zstd, PARTITION_BY (mes));

SELECT count(*), sum(cantidad * precio)
FROM read_parquet('ventas_part/*/*.parquet', hive_partitioning = true)
WHERE mes = 3;
-- EXPLAIN ANALYZE: File Filters: mes = 3 · Scanning Files: 1/12
```

Polars aplica las mismas ideas con su API perezosa (*lazy*): `scan_parquet` no lee nada hasta `collect()`, y el plan optimizado muestra la poda (`PROJECT 4/7 COLUMNS`) y el filtro empujado al lector (`SELECTION`). La consulta de marzo tardó 4,3 ms sobre Parquet y 120,2 ms sobre el CSV.

| Situación | Opción |
|---|---|
| Casi todas las consultas filtran por fecha | Escribir ordenado por fecha, o particionar por mes o día |
| La columna de partición tiene miles de valores (por ejemplo, `cliente_id`) | No particionar por ella: saldrían miles de ficheros pequeños; mejor ordenar |
| Pocos datos (unos cientos de MB) | Un solo fichero bien ordenado suele bastar; DuckDB recomienda al menos 100 MB por partición |
| Se consulta por varias columnas sin un patrón dominante | Ordenar por la más filtrada y confiar en la poda de columnas |

## El esquema viaja con el fichero

Un CSV es texto: no dice qué tipo tiene cada columna, y quien lo lee lo **adivina**. Con el mismo contenido:

| Columna | Tipo en Parquet | Tipo inferido del CSV por DuckDB | Tipo inferido del CSV por Polars |
|---|---|---|---|
| `fecha` | `date32` | `DATE` | `String` (sin `try_parse_dates`) |
| `cliente_id` | `int32` | `BIGINT` | `Int64` |
| `precio` | `decimal128(10, 2)` | `DOUBLE` | `Float64` |

El precio ilustra el problema. Sumando el importe de Barcelona, el Parquet da exactamente **189 467 169,53** (decimal), y el CSV, **189467169.53000158**: al inferir `DOUBLE`, el dinero pasa a coma flotante y arrastra error de redondeo. Parquet guarda el esquema en el pie, con sus tipos, su precisión y si admite nulos, así que todos los lectores ven lo mismo.

Si hay que leer CSV, conviene **declarar el esquema** en lugar de dejar que se infiera (`read_csv(..., columns = {...})` en DuckDB, `schema=` en Polars).

## Puntos clave

- Un formato columnar lee solo las columnas que usa la consulta y comprime mejor, porque los valores de una columna se parecen.
- Los 5 millones de ventas ocupan 232,9 MB en CSV y 49,3 MB en Parquet con ZSTD.
- Parquet se divide en grupos de filas y fragmentos por columna; el pie guarda el esquema y el mínimo y el máximo de cada fragmento.
- La poda de columnas, el filtrado por estadísticas y el particionado permiten no leer la mayor parte del fichero: 1,6 MB de 49,3 para las ventas de marzo.
- El filtrado por estadísticas depende del orden de escritura: con las filas barajadas se leyeron los 41 grupos en lugar de 5.
- Particionar por una columna con muchos valores produce miles de ficheros pequeños; se particiona por columnas de pocos valores muy filtradas, como el mes.
- CSV no guarda tipos: el precio inferido como `DOUBLE` sumó con error de redondeo. Parquet lleva el esquema en el fichero.

## Referencias

- Apache Parquet, [File Format](https://parquet.apache.org/docs/file-format/), [Concepts](https://parquet.apache.org/docs/concepts/) y [Metadata](https://parquet.apache.org/docs/file-format/metadata/).
- DuckDB, [Reading and Writing Parquet Files](https://duckdb.org/docs/current/data/parquet/overview), [Hive Partitioning](https://duckdb.org/docs/current/data/partitioning/hive_partitioning), [Partitioned Writes](https://duckdb.org/docs/current/data/partitioning/partitioned_writes) y [File Formats](https://duckdb.org/docs/current/guides/performance/file_formats).
- Polars, [Optimizations](https://docs.pola.rs/user-guide/lazy/optimizations/) y [Parquet](https://docs.pola.rs/user-guide/io/parquet/).
- Apache Arrow, [pyarrow.parquet.ParquetFile](https://arrow.apache.org/docs/python/generated/pyarrow.parquet.ParquetFile.html).
- Wikipedia, [Column-oriented DBMS](https://en.wikipedia.org/wiki/Column-oriented_DBMS).
