# El modelo relacional

## Objetivos de aprendizaje

- **1.1** Explicar el modelo relacional y sus elementos: tablas, filas, columnas y claves.
- **1.2** Definir claves primarias y foráneas, y entender la integridad referencial.
- **1.3** Usar restricciones para que la base de datos proteja los datos.
- **1.4** Elegir tipos de datos adecuados, en especial para importes.

## Codd y el modelo relacional

En 1970, Edgar F. Codd, investigador de IBM, publicó *A Relational Model of Data for Large Shared Data Banks*. Su propuesta: organizar los datos en **relaciones** (lo que hoy llamamos tablas) y consultarlos con operaciones sobre conjuntos, **sin** que el programa tenga que saber cómo se guardan físicamente. SQL nació poco después como lenguaje para ese modelo, y hoy lo hablan PostgreSQL, MySQL, Oracle, SQL Server o SQLite.

| Término del modelo | Término habitual |
|---|---|
| Relación | Tabla |
| Tupla | Fila |
| Atributo | Columna |
| Dominio | Tipo de dato |

## Claves

```sql
CREATE TABLE clientes (
    id     integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre text NOT NULL,
    ciudad text
);

CREATE TABLE pedidos (
    id         integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cliente_id integer NOT NULL REFERENCES clientes(id),
    fecha      date NOT NULL,
    total      numeric(10,2) NOT NULL CHECK (total >= 0)
);
```

- La **clave primaria** (`PRIMARY KEY`) identifica cada fila de forma única y no admite NULL. Aquí es un número generado por la base de datos (`GENERATED ALWAYS AS IDENTITY`): una **clave subrogada**, sin significado de negocio, que no cambia aunque cambien los datos.
- La **clave foránea** (`REFERENCES`) relaciona cada pedido con su cliente. La base de datos garantiza la **integridad referencial**: no deja guardar un pedido de un cliente inexistente.

## Restricciones: la base de datos como última línea de defensa

Las validaciones de la aplicación se pueden saltar (un *script*, otra aplicación, un error). Las **restricciones** las aplica la base de datos a cualquier escritura:

| Restricción | Garantiza |
|---|---|
| `NOT NULL` | Que el valor existe |
| `UNIQUE` | Que no hay duplicados (por ejemplo, el correo de un usuario) |
| `CHECK (total >= 0)` | Una condición sobre la fila |
| `PRIMARY KEY` | `UNIQUE` + `NOT NULL` |
| `REFERENCES` | Que el valor existe en la tabla referenciada |

Comprobado en PostgreSQL 17: insertar un pedido con `cliente_id = 99` falla con `violates foreign key constraint`, y uno con `total = -5` falla con `violates check constraint`.

Un detalle curioso de esa prueba: el pedido rechazado **consumió** un número de la secuencia, y el siguiente pedido recibió un `id` saltándose uno. Las claves generadas **no garantizan números consecutivos**: no las uses como número de factura si la ley exige numeración correlativa.

## Tipos de datos

| Dato | Tipo recomendado | Evitar |
|---|---|---|
| Importes de dinero | `numeric(10,2)` (decimal exacto) | `real` o `double precision`: son binarios y no representan exactamente 0,10 |
| Fechas | `date`; con hora, `timestamptz` | Texto |
| Textos | `text` o `varchar(n)` si hay un máximo de negocio | — |
| Verdadero/falso | `boolean` | Enteros 0/1 o textos «S»/«N» |

## Puntos clave

- Codd propuso el modelo relacional en 1970: tablas, filas y columnas consultadas como conjuntos.
- La clave primaria identifica cada fila; una clave subrogada no tiene significado de negocio y no cambia.
- La clave foránea mantiene la integridad referencial entre tablas.
- Las restricciones protegen los datos frente a cualquier escritura, no solo las de tu aplicación.
- Las secuencias pueden tener huecos.
- Usa `numeric` para el dinero, nunca tipos de coma flotante.

## Referencias

- Wikipedia, [Relational model](https://en.wikipedia.org/wiki/Relational_model) y [Edgar F. Codd](https://en.wikipedia.org/wiki/Edgar_F._Codd).
- PostgreSQL, [Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html).
- PostgreSQL, [Identity columns](https://www.postgresql.org/docs/current/ddl-identity-columns.html).
- PostgreSQL, [Numeric types](https://www.postgresql.org/docs/current/datatype-numeric.html).
