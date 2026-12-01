# SQL avanzado

## Objetivos de aprendizaje

- **5.1** Simplificar consultas complejas con CTE (WITH).
- **5.2** Calcular acumulados y rankings con funciones de ventana.
- **5.3** Insertar o actualizar en una sola orden (upsert).
- **5.4** Elegir entre JOIN, subconsultas y EXISTS.

Las consultas de esta lección se han ejecutado en PostgreSQL 17 con los datos de la lección de consultas.

## CTE: consultas con nombre

Una **CTE** (*Common Table Expression*) define con `WITH` una consulta auxiliar con nombre que se usa como una tabla:

```sql
WITH gasto AS (
    SELECT cliente_id, sum(total) AS total
    FROM pedidos
    GROUP BY cliente_id
)
SELECT c.nombre, g.total
FROM gasto g
JOIN clientes c ON c.id = g.cliente_id
WHERE g.total > (SELECT avg(total) FROM gasto);
-- Ana   | 200.00
-- Pablo | 300.00      (la media de gasto es 181,83)
```

Las CTE hacen legible lo que con subconsultas anidadas sería difícil de seguir. Con `WITH RECURSIVE` permiten recorrer jerarquías (categorías, organigramas).

## Funciones de ventana

Una **función de ventana** calcula un valor para cada fila a partir de un grupo de filas relacionadas, **sin agruparlas** (a diferencia de `GROUP BY`, que devuelve una fila por grupo):

```sql
SELECT c.nombre, p.fecha, p.total,
       sum(p.total) OVER (PARTITION BY c.id ORDER BY p.fecha) AS acumulado,
       rank()       OVER (ORDER BY p.total DESC)               AS puesto
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
ORDER BY puesto;
```

| nombre | fecha | total | acumulado | puesto |
|---|---|---|---|---|
| Pablo | 2026-11-02 | 300.00 | 300.00 | 1 |
| Ana | 2026-10-01 | 120.00 | 120.00 | 2 |
| Ana | 2026-10-15 | 80.00 | 200.00 | 3 |
| Luis | 2026-10-03 | 45.50 | 45.50 | 4 |

- `PARTITION BY` divide las filas en grupos (por cliente) sin juntarlas.
- `ORDER BY` dentro de `OVER` define el orden: con `sum`, da un **total acumulado**.
- Otras funciones útiles: `row_number()`, `rank()`, `lag()` y `lead()` (fila anterior y siguiente).

## Upsert

Insertar, o actualizar si ya existe, en una sola orden **atómica**:

```sql
INSERT INTO stock (producto, unidades) VALUES ('libro', 3)
ON CONFLICT (producto)
DO UPDATE SET unidades = stock.unidades + EXCLUDED.unidades;
-- si había 5, queda 8
```

`EXCLUDED` es la fila que se intentaba insertar. Hacerlo en dos pasos (consultar y luego insertar o actualizar) tiene una **condición de carrera**: dos peticiones simultáneas pueden ver «no existe» e intentar insertar las dos.

## JOIN, subconsulta o EXISTS

| Pregunta | Forma natural |
|---|---|
| Datos de las dos tablas | `JOIN` |
| «Clientes que tienen algún pedido» | `WHERE EXISTS (SELECT 1 FROM pedidos p WHERE p.cliente_id = c.id)` |
| «Clientes que no tienen pedidos» | `NOT EXISTS (…)` o `LEFT JOIN … IS NULL` |
| Comparar con un valor calculado | Subconsulta escalar: `total > (SELECT avg(total) FROM pedidos)` |

Cuidado con `NOT IN` y los NULL: si la subconsulta devuelve algún NULL, `x NOT IN (…)` nunca es verdadero, por la lógica de tres valores. `NOT EXISTS` no tiene ese problema.

## Puntos clave

- `WITH` da nombre a consultas auxiliares y hace legibles las complejas; `WITH RECURSIVE` recorre jerarquías.
- Las funciones de ventana calculan por fila sobre un grupo, sin agrupar: acumulados, rankings, fila anterior.
- `INSERT … ON CONFLICT DO UPDATE` es un upsert atómico, sin condiciones de carrera.
- `EXISTS` responde «¿tiene alguno?»; prefiere `NOT EXISTS` a `NOT IN` cuando puede haber NULL.

## Referencias

- PostgreSQL, [WITH queries](https://www.postgresql.org/docs/current/queries-with.html).
- PostgreSQL, [Window functions](https://www.postgresql.org/docs/current/tutorial-window.html).
- PostgreSQL, [INSERT](https://www.postgresql.org/docs/current/sql-insert.html) (`ON CONFLICT`).
- PostgreSQL, [Subquery expressions](https://www.postgresql.org/docs/current/functions-subquery.html).
