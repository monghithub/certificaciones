# Anomalías y niveles de aislamiento

## Objetivos de aprendizaje

- **2.1** Reconocer las anomalías de concurrencia.
- **2.2** Relacionar cada nivel de aislamiento con las anomalías que evita.
- **2.3** Explicar las particularidades de PostgreSQL.
- **2.4** Elegir un nivel de aislamiento y gestionar sus errores.

## Las anomalías

| Anomalía | Qué pasa |
|---|---|
| **Lectura sucia** | Lees datos que otra transacción aún no ha confirmado |
| **Lectura no repetible** | Lees dos veces la misma fila y cambia, porque otra transacción la modificó y confirmó entre medias |
| **Lectura fantasma** | Repites una consulta y aparecen o desaparecen filas |
| **Actualización perdida** | Dos transacciones leen, calculan en la aplicación y escriben; una escritura borra la otra |
| **Write skew** (anomalía de serialización) | Cada transacción lee lo mismo, decide y escribe filas distintas; juntas incumplen una regla |

## Niveles de aislamiento

El estándar SQL define cuatro niveles. En **PostgreSQL** hay **tres efectivos**: READ UNCOMMITTED se comporta como READ COMMITTED. El predeterminado es **READ COMMITTED**.

| Nivel | Lectura sucia | No repetible | Fantasma | Write skew |
|---|---|---|---|---|
| READ COMMITTED | No | **Sí** | **Sí** | **Sí** |
| REPEATABLE READ | No | No | No (en PostgreSQL) | **Sí** |
| SERIALIZABLE | No | No | No | No |

PostgreSQL da en REPEATABLE READ más de lo que exige el estándar: no permite lecturas fantasma.

## Lo que se vio con dos sesiones

**Lectura no repetible.** La transacción A lee el saldo de Luis (50); B lo cambia a 999 y confirma; A vuelve a leer.

| Nivel de A | Primera lectura | Segunda lectura |
|---|---|---|
| READ COMMITTED | 50 | **999** |
| REPEATABLE READ | 50 | 50 |

En READ COMMITTED, **cada orden** ve lo confirmado hasta ese momento. En REPEATABLE READ, toda la transacción ve una **instantánea** tomada al empezar.

**Actualización concurrente en REPEATABLE READ.** A y B leen el saldo de Ana; A lo actualiza y confirma; B intenta actualizarlo después:

```text
SerializationFailure: could not serialize access due to concurrent update
```

En lugar de pisar el cambio de A, PostgreSQL aborta B. La aplicación **debe repetir la transacción**: la documentación advierte de que quien use este nivel tiene que estar preparado para reintentar.

**Write skew: los médicos de guardia.** Regla: siempre debe haber al menos un médico de guardia. Alicia y Bruno lo están. Cada uno, en su transacción, comprueba que hay 2 de guardia y se quita:

| Nivel | Lo que ve cada uno | Resultado | Médicos de guardia al final |
|---|---|---|---|
| REPEATABLE READ | 2 | Las dos transacciones confirman | **0** (regla rota) |
| SERIALIZABLE | 2 | Alicia confirma; Bruno recibe **SerializationFailure** | 1 |

REPEATABLE READ no detecta este caso porque **cada transacción escribe una fila distinta**. SERIALIZABLE garantiza que el resultado equivale a ejecutar las transacciones una detrás de otra, y aborta la que lo impediría.

## Elegir

- **READ COMMITTED** (por defecto) basta para la mayoría de las operaciones, **si** se escriben de forma segura (lección 4).
- **REPEATABLE READ** para informes y lecturas que deben ser coherentes en el tiempo.
- **SERIALIZABLE** cuando hay reglas que dependen de varias filas y no se pueden expresar como restricciones, con **reintentos** en la aplicación.

## Puntos clave

- Anomalías: lectura sucia, no repetible, fantasma, actualización perdida y write skew.
- PostgreSQL tiene tres niveles efectivos; READ COMMITTED es el predeterminado y no evita lecturas no repetibles.
- REPEATABLE READ usa una instantánea de toda la transacción; en PostgreSQL evita los fantasmas pero no el write skew.
- SERIALIZABLE evita todas las anomalías a cambio de errores de serialización.
- En REPEATABLE READ y SERIALIZABLE, la aplicación debe reintentar al recibir un error de serialización.

## Referencias

- PostgreSQL, [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html).
- Wikipedia, [Isolation (database systems)](https://en.wikipedia.org/wiki/Isolation_(database_systems)).
