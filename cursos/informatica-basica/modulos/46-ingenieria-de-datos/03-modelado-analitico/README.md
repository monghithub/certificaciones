# Modelado analítico: estrella y dimensiones lentas

## Objetivos de aprendizaje

- **3.1** Diseñar un modelo en estrella a partir de su grano, con tablas de hechos y de dimensiones.
- **3.2** Distinguir medidas aditivas, semiaditivas y no aditivas.
- **3.3** Elegir cómo tratar los cambios en una dimensión: dimensiones lentas de tipo 1, 2 y 3.
- **3.4** Unir cada hecho con la versión de la dimensión vigente en su fecha.

El modelo de esta lección es el del laboratorio: 100 000 pedidos de 1000 clientes y 200 productos del 1 al 10 de marzo de 2025, construido con dbt-core 1.12.7 y dbt-duckdb 1.11.1 sobre DuckDB 2.0.1 (lección 4).

## El modelo en estrella

El tema *SQL y modelado relacional* normaliza para que cada dato esté en un solo sitio y las escrituras no creen anomalías. Para analizar se hace lo contrario, a propósito: se **desnormaliza** en un **modelo en estrella** (*star schema*), la propuesta de Ralph Kimball para los almacenes de datos.

- Una **tabla de hechos** (*fact table*) en el centro: una fila por cada suceso medible, con **medidas** numéricas (cantidad, importe) y **claves** hacia las dimensiones.
- Varias **tablas de dimensiones** alrededor: el contexto descriptivo por el que se filtra y se agrupa (quién, qué, cuándo, dónde).

```mermaid
erDiagram
    FCT_VENTAS }o--|| DIM_CLIENTES : "cliente_sk"
    FCT_VENTAS }o--|| DIM_PRODUCTOS : "producto_id"
    FCT_VENTAS }o--|| DIM_FECHA : "fecha"
    FCT_VENTAS {
        bigint pedido_id "grano: una fila por pedido"
        date fecha FK
        varchar cliente_sk FK
        bigint producto_id FK
        int cantidad "medida aditiva"
        decimal importe "medida aditiva"
    }
    DIM_CLIENTES {
        varchar cliente_sk PK "clave subrogada"
        bigint cliente_id "clave natural"
        varchar ciudad
        varchar segmento
        timestamp valido_desde
        timestamp valido_hasta
    }
    DIM_PRODUCTOS {
        bigint producto_id PK
        varchar nombre
        varchar categoria
    }
    DIM_FECHA {
        date fecha PK
        int mes
        varchar dia_semana
        boolean festivo
    }
```

```nodos
FCT_VENTAS:
  concepto: tabla-de-hechos
DIM_CLIENTES:
  concepto: dimension-lenta
  seccion: 46-ingenieria-de-datos/03-modelado-analitico#dimensiones-lentas
DIM_PRODUCTOS:
  concepto: dimension
DIM_FECHA:
  titulo: Dimensión de fecha
  texto: Una fila por día con sus atributos de calendario (mes, día de la semana, festivo). Evita repetir funciones de fecha en cada consulta. En el laboratorio no se construyó; es la cuarta punta habitual de la estrella.
```

Una consulta típica une los hechos con las dimensiones que necesita y agrupa:

```sql
SELECT p.categoria, c.ciudad, sum(f.importe) AS ventas
FROM fct_ventas f
JOIN dim_productos p USING (producto_id)
JOIN dim_clientes  c USING (cliente_sk)
GROUP BY ALL;
```

Si las dimensiones se normalizan a su vez (la categoría en su propia tabla, colgando de productos), el modelo se llama **en copo de nieve** (*snowflake schema*). Ahorra algo de espacio en las dimensiones, que suelen ser pequeñas, a cambio de más uniones en cada consulta.

### El grano, primero

El **grano** es lo que representa **una fila** de la tabla de hechos, y se decide antes que nada: «una fila por pedido», «una fila por línea de pedido», «una fila por producto y día». Todo lo demás depende de él: qué dimensiones encajan y qué medidas tienen sentido.

Mezclar granos en una misma tabla es el error clásico. Si en una tabla con una fila por **línea** de pedido se guarda también el **gasto de envío del pedido**, ese importe se repite en cada línea y `sum(envio)` lo cuenta varias veces.

| Situación | Opción |
|---|---|
| Consultas que agregan por atributos descriptivos | Estrella: hechos más dimensiones |
| Medidas que existen a niveles distintos (línea y pedido) | Dos tablas de hechos, una por grano |
| Dimensiones muy grandes con jerarquías que cambian a menudo | Valorar normalizar esa dimensión (copo de nieve) |
| La base de la aplicación | No: ahí sigue mandando la normalización |

## Medidas aditivas y las que no lo son

No todas las medidas se pueden sumar en cualquier dirección:

| Tipo | Ejemplo | Se puede sumar… |
|---|---|---|
| **Aditiva** | importe, cantidad | por cualquier dimensión |
| **Semiaditiva** | saldo de una cuenta, existencias en almacén | por algunas dimensiones (cuentas, almacenes), pero no a lo largo del tiempo: el saldo de enero más el de febrero no significa nada |
| **No aditiva** | precio unitario, porcentaje de margen | por ninguna: hay que recalcularla a partir de medidas aditivas |

Por eso la tabla de hechos guarda `cantidad` e `importe`, y el precio medio se calcula como `sum(importe) / sum(cantidad)`, no como `avg(precio)`, que pondera igual un pedido de una unidad que uno de cuatro.

## Dimensiones lentas

Los atributos de una dimensión cambian poco, pero cambian: el cliente 42 vivía en Valencia y el 6 de marzo a las 10:00 se muda a Bilbao. ¿En qué ciudad deben contar sus compras de febrero? Kimball llama a esto **dimensiones lentas** (*slowly changing dimensions*, SCD) y numera las respuestas:

| Tipo | Qué hace al cambiar | Historia | Ejemplo de uso |
|---|---|---|---|
| **Tipo 1** | Sobrescribe el valor | Se pierde: todo pasa a contar en Bilbao | Corregir una errata en el nombre |
| **Tipo 2** | Cierra la fila actual e inserta una nueva versión | Completa: cada venta cuenta donde vivía el cliente | Ciudad, segmento, cualquier atributo por el que se analiza |
| **Tipo 3** | Añade una columna con el valor anterior | Solo el último cambio | Una reorganización de zonas comerciales |

En el tipo 2, la clave natural (`cliente_id`) ya no identifica una fila, porque hay varias versiones del mismo cliente. Cada versión necesita su propia **clave subrogada** (*surrogate key*), y unas columnas de vigencia:

```mermaid
flowchart LR
    V1["<b>Versión 1</b><br/>cliente 42, Valencia<br/>desde 2025-01-01 hasta 2025-03-06 10:00"]
    CAMBIO["<b>Cambio en el origen</b><br/>ciudad = Bilbao<br/>actualizado_en 2025-03-06 10:00"]
    V2["<b>Versión 2</b><br/>cliente 42, Bilbao<br/>desde 2025-03-06 10:00, vigente"]
    V1 --> CAMBIO --> V2
    class V1 dato
    class CAMBIO accion
    class V2 dato
    class V2 foco
```

```nodos
V1:
  titulo: Versión cerrada
  texto: Al detectar el cambio, la fila antigua no se borra ni se sobrescribe; se le pone fecha de fin (valido_hasta). Las ventas anteriores siguen apuntando a su clave subrogada.
V2:
  titulo: Versión vigente
  texto: Nueva fila con otra clave subrogada y valido_hasta nulo. Las ventas nuevas se unen con ella.
CAMBIO:
  concepto: dimension-lenta
```

En el laboratorio, el *snapshot* de dbt (lección 4) generó exactamente eso. Tras el cambio, la dimensión pasó de 1000 a 1001 filas:

| cliente_id | ciudad | valido_desde | valido_hasta | es_actual |
|---|---|---|---|---|
| 42 | Valencia | 2025-01-01 00:00 | 2025-03-06 10:00 | false |
| 42 | Bilbao | 2025-03-06 10:00 | (nulo) | true |

| Situación | Opción |
|---|---|
| Un atributo por el que se analiza y cuya historia importa | Tipo 2 |
| Corrección de un error: el valor antiguo nunca fue verdad | Tipo 1 |
| Se quiere comparar «antes y después» de un único cambio | Tipo 3 |
| Atributos que cambian muchísimo (saldo, última conexión) | No van en la dimensión: son hechos o una tabla aparte |

## La versión vigente en cada fecha

Con una dimensión de tipo 2, cada venta tiene que unirse con la versión **vigente en la fecha de la venta**, no con la actual. Es una unión por rango:

```sql
SELECT p.pedido_id, p.fecha, c.cliente_sk, p.importe
FROM stg_pedidos p
LEFT JOIN dim_clientes c
  ON c.cliente_id = p.cliente_id
 AND p.fecha >= c.valido_desde
 AND (p.fecha < c.valido_hasta OR c.valido_hasta IS NULL);
```

El intervalo es **cerrado por la izquierda y abierto por la derecha** (`>=` y `<`): así un instante cae en una sola versión. Con `<=` en los dos lados, una venta justo en el instante del cambio se uniría con dos versiones y se contaría dos veces.

El cliente 42 tiene 96 pedidos entre el 1 y el 11 de marzo. Con la unión por rango, 42 cuentan en Valencia (del 1 al 6) y 54 en Bilbao (del 7 al 11). Con una dimensión de tipo 1, los 96 contarían en Bilbao.

Un detalle del laboratorio: las ventas del 6 de marzo cuentan en Valencia, aunque el cliente se mudó ese día. La venta tiene grano de **día** (`fecha` es `DATE`, que se compara como medianoche) y el cambio ocurrió a las 10:00. Si importa la hora, el hecho necesita una marca de tiempo, no solo la fecha.

## Puntos clave

- Para analizar se desnormaliza en estrella: hechos con medidas y claves en el centro, dimensiones descriptivas alrededor.
- El grano (qué es una fila de hechos) se decide primero; mezclar granos hace que las sumas cuenten de más.
- Las medidas aditivas se suman por cualquier dimensión; las semiaditivas, como un saldo, no a lo largo del tiempo; las no aditivas se recalculan desde medidas aditivas.
- Una dimensión lenta de tipo 1 sobrescribe, la de tipo 2 versiona con fechas de vigencia y la de tipo 3 guarda el valor anterior en otra columna.
- En el tipo 2, cada versión tiene su clave subrogada; la clave natural ya no es única.
- Los hechos se unen con la versión vigente en su fecha, con un intervalo cerrado por la izquierda y abierto por la derecha.
- Con tipo 2, las compras del cliente 42 se repartieron entre Valencia (42) y Bilbao (54); con tipo 1, las 96 habrían contado en Bilbao.

## Referencias

- Wikipedia, [Star schema](https://en.wikipedia.org/wiki/Star_schema), [Snowflake schema](https://en.wikipedia.org/wiki/Snowflake_schema), [Fact table](https://en.wikipedia.org/wiki/Fact_table) y [Dimension (data warehouse)](https://en.wikipedia.org/wiki/Dimension_(data_warehouse)).
- Wikipedia, [Slowly changing dimension](https://en.wikipedia.org/wiki/Slowly_changing_dimension).
- dbt, [Add snapshots to your DAG](https://docs.getdbt.com/docs/build/snapshots).
