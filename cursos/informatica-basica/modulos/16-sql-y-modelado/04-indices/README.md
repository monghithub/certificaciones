# Índices

## Objetivos de aprendizaje

- **4.1** Explicar qué es un índice y qué coste tiene.
- **4.2** Leer un plan de ejecución con EXPLAIN.
- **4.3** Diseñar índices de varias columnas según las consultas.
- **4.4** Reconocer cuándo un índice no se aprovecha.

## Qué es un índice

Sin índice, para encontrar los pedidos de un cliente la base de datos **recorre toda la tabla** (*sequential scan*). Un **índice**, normalmente un **árbol B** (*B-tree*), mantiene los valores de una o varias columnas ordenados y con un puntero a cada fila, de modo que la búsqueda es logarítmica en lugar de lineal.

No sale gratis:

- Ocupa espacio.
- Cada `INSERT`, `UPDATE` o `DELETE` tiene que actualizar **todos** los índices de la tabla.

Por eso no se indexan todas las columnas: se indexan las que usan las consultas importantes. Las claves primarias y las restricciones `UNIQUE` crean su índice automáticamente; las **claves foráneas no** en PostgreSQL, y suele convenir indexarlas.

## EXPLAIN

`EXPLAIN` muestra cómo piensa ejecutar el motor una consulta. Con una tabla `ventas` de 200 000 filas, en PostgreSQL 17:

```sql
EXPLAIN SELECT * FROM ventas WHERE cliente_id = 42;
-- Seq Scan on ventas  (cost=0.00..3780.00 rows=199 width=17)
--   Filter: (cliente_id = 42)

CREATE INDEX ventas_cliente_fecha ON ventas (cliente_id, fecha);

EXPLAIN SELECT * FROM ventas WHERE cliente_id = 42;
-- Bitmap Heap Scan on ventas  (cost=5.84..537.33 rows=199 width=17)
--   ->  Bitmap Index Scan on ventas_cliente_fecha  (cost=0.00..5.79 rows=199 width=0)
--         Index Cond: (cliente_id = 42)
```

El coste estimado baja de 3780 a unos 537. `EXPLAIN ANALYZE` además ejecuta la consulta y muestra los tiempos reales.

## Índices de varias columnas

El orden de las columnas importa. La documentación de PostgreSQL lo resume así: un índice de árbol B de varias columnas puede usarse con condiciones sobre cualquier subconjunto de ellas, pero **es más eficiente cuando hay condiciones sobre las primeras columnas (las de la izquierda)**.

En la prueba, con el índice `(cliente_id, fecha)` y una consulta que filtra **solo por `fecha`**, PostgreSQL 17 usó el índice, pero recorriéndolo entero: el coste de esa parte pasó de unos 6 a unos 2176. Algunas versiones y motores aplican además una optimización de **salto** (*skip scan*) que reduce ese recorrido. Pero la regla práctica se mantiene: **pon primero las columnas que filtras por igualdad en las consultas más frecuentes**.

| Consulta | ¿Aprovecha bien `(cliente_id, fecha)`? |
|---|---|
| `WHERE cliente_id = 42` | Sí |
| `WHERE cliente_id = 42 AND fecha >= '2026-03-01'` | Sí, las dos columnas |
| `WHERE fecha = '2026-03-01'` | Peor: recorre el índice entero (o depende del *skip scan*) |

## Cuándo no se usa un índice

- **Funciones u operaciones sobre la columna.** `WHERE cliente_id + 0 = 42` o `WHERE lower(email) = …` no pueden usar un índice normal sobre la columna: en la prueba, PostgreSQL volvió a recorrer la tabla. La solución es reescribir la condición o crear un **índice sobre la expresión** (`CREATE INDEX ON usuarios (lower(email))`).
- **Condiciones poco selectivas.** `WHERE cliente_id > 10` devuelve casi todas las filas (198 026 de 200 000), y recorrer la tabla es más barato que saltar del índice a cada fila: el planificador eligió *Seq Scan*. La **selectividad** decide.
- **Tipos que no coinciden**, o patrones como `LIKE '%texto'` con el comodín al principio.

## Puntos clave

- Un índice (normalmente un árbol B) evita recorrer la tabla, pero ocupa espacio y encarece las escrituras.
- Las claves primarias y los `UNIQUE` crean índice; en PostgreSQL, las claves foráneas no.
- `EXPLAIN` muestra el plan; `EXPLAIN ANALYZE` lo ejecuta y mide.
- En un índice de varias columnas, el orden importa: primero las columnas filtradas por igualdad.
- Las funciones sobre la columna y las condiciones poco selectivas suelen impedir que se use el índice.

## Referencias

- PostgreSQL, [Index types](https://www.postgresql.org/docs/current/indexes-types.html).
- PostgreSQL, [Multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html).
- PostgreSQL, [Indexes on expressions](https://www.postgresql.org/docs/current/indexes-expressional.html).
- PostgreSQL, [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html).
