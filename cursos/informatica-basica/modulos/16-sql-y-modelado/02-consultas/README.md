# Consultas

## Objetivos de aprendizaje

- **2.1** Combinar tablas con INNER JOIN y LEFT JOIN.
- **2.2** Agregar con GROUP BY y filtrar grupos con HAVING.
- **2.3** Explicar el orden lógico en que se evalúa una consulta.
- **2.4** Manejar correctamente los valores NULL.

## Los datos del ejemplo

| clientes.id | nombre | ciudad |
|---|---|---|
| 1 | Ana | Madrid |
| 2 | Luis | Sevilla |
| 3 | Marta | NULL |
| 4 | Pablo | Madrid |

| pedidos.id | cliente_id | fecha | total |
|---|---|---|---|
| 1 | 1 | 2026-10-01 | 120.00 |
| 2 | 1 | 2026-10-15 | 80.00 |
| 3 | 2 | 2026-10-03 | 45.50 |
| 4 | 4 | 2026-11-02 | 300.00 |

Todos los resultados de esta lección se han obtenido ejecutando las consultas en PostgreSQL 17.

```mermaid
erDiagram
    CLIENTES ||--o{ PEDIDOS : hace
    CLIENTES {
        integer id PK
        text nombre
        text ciudad "puede ser NULL"
    }
    PEDIDOS {
        integer id PK
        integer cliente_id FK
        date fecha
        numeric total
    }
```

```nodos
CLIENTES:
  titulo: clientes
  texto: Cuatro filas. Marta no tiene ciudad (NULL) y no tiene pedidos, dos casos que cambian los resultados de los JOIN y de las agregaciones.
PEDIDOS:
  concepto: clave-foranea
```

## JOIN

```sql
SELECT c.nombre, p.total
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id;
```

`JOIN` (o `INNER JOIN`) devuelve solo las parejas que cumplen la condición: Ana aparece dos veces (dos pedidos), y **Marta no aparece**, porque no tiene pedidos.

`LEFT JOIN` conserva todas las filas de la tabla de la izquierda; si no hay pareja, las columnas de la derecha salen a NULL. Es la forma de encontrar «los que no tienen»:

```sql
SELECT c.nombre
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
WHERE p.id IS NULL;          -- Marta
```

## Agregar

```sql
SELECT c.nombre, count(*) AS n, sum(p.total) AS gastado
FROM clientes c
JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.nombre
HAVING sum(p.total) > 100
ORDER BY gastado DESC;
-- Pablo | 1 | 300.00
-- Ana   | 2 | 200.00
```

- `GROUP BY` forma un grupo por cliente; las funciones de agregado (`count`, `sum`, `avg`) resumen cada grupo.
- `WHERE` filtra **filas** antes de agrupar; `HAVING` filtra **grupos** después.

Para contar pedidos incluyendo a quien no tiene ninguno, combina `LEFT JOIN` con `count(p.id)`, no `count(*)`: `count(columna)` ignora los NULL, así que Marta sale con 0. Con `count(*)` saldría con 1, porque cuenta la fila de NULL que añade el LEFT JOIN.

## Orden lógico de evaluación

Se escribe en un orden, pero se evalúa en otro:

| Orden de escritura | Orden lógico |
|---|---|
| `SELECT` | 1. `FROM` y `JOIN` |
| `FROM` / `JOIN` | 2. `WHERE` |
| `WHERE` | 3. `GROUP BY` |
| `GROUP BY` | 4. `HAVING` |
| `HAVING` | 5. `SELECT` |
| `ORDER BY` | 6. `ORDER BY` |
| `LIMIT` | 7. `LIMIT` |

Esto explica errores habituales: no puedes usar en `WHERE` un alias definido en `SELECT` (todavía no existe), ni una función de agregado (todavía no hay grupos; para eso está `HAVING`). En cambio, `ORDER BY` sí ve los alias.

```mermaid
flowchart LR
    F["<b>1. FROM y JOIN</b><br/>filas de partida"]
    W["<b>2. WHERE</b><br/>filtra filas"]
    G["<b>3. GROUP BY</b><br/>forma grupos"]
    H["<b>4. HAVING</b><br/>filtra grupos"]
    S["<b>5. SELECT</b><br/>calcula y crea alias"]
    O["<b>6. ORDER BY</b><br/>ya ve los alias"]
    L["<b>7. LIMIT</b>"]
    F --> W --> G --> H --> S --> O --> L
    class F,W,G,H,O,L proceso
    class S componente
    class S foco
```

```nodos
F:
  concepto: join
W:
  titulo: WHERE
  texto: Aún no existen los alias del SELECT ni los grupos, así que aquí no se pueden usar ni alias ni funciones de agregado.
G:
  concepto: agregacion
H:
  titulo: HAVING
  texto: Filtra grupos ya formados. Es donde va una condición sobre COUNT o SUM.
S:
  titulo: SELECT
  texto: Se escribe primero, pero se evalúa en quinto lugar. Aquí nacen los alias.
O:
  titulo: ORDER BY
  texto: Va después del SELECT, por eso sí puede usar sus alias.
L:
  titulo: LIMIT
  texto: Lo último. Recorta el resultado ya ordenado.
```

## NULL: lógica de tres valores

NULL significa «desconocido». Cualquier comparación con NULL da **desconocido**, que `WHERE` trata como falso:

```sql
SELECT NULL = NULL;                         -- NULL (desconocido), no true
SELECT nombre FROM clientes WHERE ciudad <> 'Madrid';   -- solo Luis
```

La segunda consulta **no devuelve a Marta**, aunque su ciudad no es Madrid: `NULL <> 'Madrid'` es desconocido. Para incluirla hay que decirlo: `WHERE ciudad <> 'Madrid' OR ciudad IS NULL` (o `ciudad IS DISTINCT FROM 'Madrid'`).

| Expresión | Resultado |
|---|---|
| `count(*)` en clientes | 4 (cuenta filas) |
| `count(ciudad)` en clientes | 3 (ignora NULL) |
| `NULL IS NULL` | true |

## Puntos clave

- `INNER JOIN` devuelve solo las parejas; `LEFT JOIN` conserva las filas de la izquierda sin pareja.
- `LEFT JOIN … WHERE derecha.id IS NULL` encuentra lo que no tiene relación.
- `WHERE` filtra filas antes de agrupar; `HAVING` filtra grupos después.
- El orden lógico es FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.
- Toda comparación con NULL da desconocido: usa `IS NULL` o `IS DISTINCT FROM`.
- `count(*)` cuenta filas; `count(columna)` ignora los NULL.

## Referencias

- PostgreSQL, [Joins between tables](https://www.postgresql.org/docs/current/tutorial-join.html).
- PostgreSQL, [Table expressions](https://www.postgresql.org/docs/current/queries-table-expressions.html).
- PostgreSQL, [Comparison functions and operators](https://www.postgresql.org/docs/current/functions-comparison.html).
- PostgreSQL, [Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html).
