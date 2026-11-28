# Normalización y modelado

## Objetivos de aprendizaje

- **3.1** Representar relaciones uno a muchos y muchos a muchos.
- **3.2** Identificar las anomalías que causa la redundancia.
- **3.3** Aplicar la primera, segunda y tercera forma normal.
- **3.4** Decidir cuándo desnormalizar.

## Cardinalidades

| Relación | Ejemplo | Cómo se modela |
|---|---|---|
| Uno a muchos | Un cliente tiene muchos pedidos | Clave foránea en el lado «muchos» (`pedidos.cliente_id`) |
| Muchos a muchos | Un pedido tiene muchos productos y un producto está en muchos pedidos | **Tabla intermedia** (`lineas_pedido`) con dos claves foráneas |
| Uno a uno | Un usuario y su perfil fiscal | Clave foránea única, o la misma clave primaria en ambas tablas |

```mermaid
flowchart LR
    C["<b>clientes</b>"] -->|"1 a N"| P["<b>pedidos</b>"]
    P -->|"1 a N"| L["<b>lineas_pedido</b><br/>pedido_id, producto_id, cantidad"]
    PR["<b>productos</b>"] -->|"1 a N"| L
    class C,P,PR dato
    class L componente
    class L foco
```

```nodos
C:
  titulo: clientes
  texto: Cada cliente aparece una sola vez.
P:
  titulo: pedidos
  texto: Cada pedido apunta a su cliente con una clave foránea.
L:
  titulo: Tabla intermedia
  texto: Resuelve la relación muchos a muchos entre pedidos y productos, y guarda los datos de la relación, como la cantidad o el precio aplicado.
PR:
  titulo: productos
  texto: El catálogo, con un solo registro por producto.
```

## El problema de la redundancia

Imagina una única tabla con todo:

| pedido | fecha | cliente | ciudad_cliente | producto | precio |
|---|---|---|---|---|---|
| 1 | 2026-10-01 | Ana | Madrid | Libro | 20 |
| 1 | 2026-10-01 | Ana | Madrid | Lámpara | 35 |
| 2 | 2026-10-15 | Ana | Madrid | Libro | 20 |

La ciudad de Ana y el precio del libro se repiten. Eso causa **anomalías**:

- **De actualización:** si Ana se muda, hay que cambiar varias filas; si se olvida una, los datos se contradicen.
- **De inserción:** no se puede dar de alta un producto que todavía no se ha vendido.
- **De borrado:** al borrar el último pedido de Ana, se pierde que existe Ana.

## Las tres primeras formas normales

Codd definió la primera forma normal en 1970, y la segunda y la tercera en 1971. Cada una exige la anterior:

| Forma normal | Regla | Se incumple si… |
|---|---|---|
| **1FN** | Cada celda tiene un valor atómico; no hay grupos repetidos | Una columna `telefonos` guarda «600…, 611…», o hay columnas `producto1`, `producto2`… |
| **2FN** | Cada columna depende de la clave **completa**, no de una parte | En `lineas_pedido(pedido_id, producto_id, cantidad, nombre_producto)`, `nombre_producto` depende solo de `producto_id` |
| **3FN** | Las columnas que no son clave no dependen de otras que no son clave | En `clientes(id, codigo_postal, ciudad)`, la ciudad depende del código postal, no del cliente |

Una forma de recordarlo: cada dato depende «de la clave, de toda la clave y de nada más que la clave».

## Desnormalizar con criterio

Normalizar elimina redundancia, pero puede obligar a muchos JOIN en las consultas más frecuentes. A veces se **desnormaliza** a propósito:

| Caso | Por qué está justificado |
|---|---|
| Guardar en la línea del pedido el **precio aplicado** | No es redundancia: es un dato histórico. Si mañana cambia el precio del catálogo, el pedido debe conservar el que se cobró |
| Guardar el total del pedido calculado | Evita sumar las líneas en cada listado, a cambio de mantenerlo coherente |
| Tablas de informes o vistas materializadas | Las lecturas analíticas no deben cargar la base de datos operativa |

La regla: **normaliza por defecto y desnormaliza cuando haya un motivo medido**, sabiendo quién mantiene la copia coherente.

## Puntos clave

- Uno a muchos: clave foránea en el lado «muchos». Muchos a muchos: tabla intermedia.
- La redundancia causa anomalías de actualización, inserción y borrado.
- 1FN: valores atómicos. 2FN: dependencia de la clave completa. 3FN: sin dependencias entre columnas que no son clave.
- Guardar el precio aplicado en el pedido no es redundancia, es historia.
- Se desnormaliza por un motivo medido y con un responsable de la coherencia.

## Referencias

- Wikipedia, [Database normalization](https://en.wikipedia.org/wiki/Database_normalization).
- PostgreSQL, [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) (claves foráneas).
