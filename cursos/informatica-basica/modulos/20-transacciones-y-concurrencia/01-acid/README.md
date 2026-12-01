# Transacciones y ACID

## Objetivos de aprendizaje

- **1.1** Delimitar una transacción con BEGIN, COMMIT y ROLLBACK.
- **1.2** Explicar las cuatro garantías ACID.
- **1.3** Comprobar la atomicidad ante un fallo a mitad de la transacción.

Todos los resultados de este tema se han obtenido en **PostgreSQL 17**, con dos conexiones simultáneas desde Python (psycopg) para reproducir cada situación.

## Qué es una transacción

Una **transacción** agrupa varias operaciones para que la base de datos las trate como una sola:

```sql
BEGIN;
UPDATE cuentas SET saldo = saldo + 200 WHERE id = 2;   -- abonar a Luis
UPDATE cuentas SET saldo = saldo - 200 WHERE id = 1;   -- cargar a Ana
COMMIT;                                                 -- o ROLLBACK para deshacer
```

Sin `BEGIN`, PostgreSQL ejecuta cada orden en su propia transacción (modo *autocommit*). Las bibliotecas y los frameworks suelen abrir la transacción por ti (en Spring, `@Transactional`).

## ACID

| Garantía | Qué significa | Cómo lo consigue PostgreSQL |
|---|---|---|
| **Atomicidad** | Todo o nada: si algo falla, no queda nada a medias | Si la transacción no se confirma, sus cambios no son visibles para nadie |
| **Consistencia** | Tras la transacción, los datos cumplen las reglas definidas (restricciones, claves) | Las restricciones se comprueban y una violación aborta la transacción |
| **Aislamiento** | Las transacciones concurrentes no ven estados intermedios de las demás | Niveles de aislamiento y MVCC (lecciones siguientes) |
| **Durabilidad** | Lo confirmado sobrevive a una caída | El registro de escritura anticipada (WAL) se guarda en disco antes de confirmar |

La **consistencia** de ACID es la de las reglas que la base de datos conoce. Si una regla de negocio no está expresada como restricción, la base de datos no puede protegerla: queda en manos de la aplicación y del nivel de aislamiento.

## La atomicidad, comprobada

La tabla tiene `CHECK (saldo >= 0)`. Ana tiene 100 € y Luis, 50 €. Se intenta transferir 200 €: primero se abona a Luis y después se carga a Ana, que se quedaría en negativo.

```text
transferencia fallida: CheckViolation
saldos tras fallo: [(1, 100), (2, 50)]
```

El abono a Luis **ya se había ejecutado**, pero al fallar el cargo la transacción entera se deshizo: Luis no recibió dinero que no salió de ningún sitio. Sin transacción, Luis tendría 250 € y Ana seguiría con 100 €.

## Transacciones cortas

Mientras una transacción está abierta, mantiene los bloqueos de las filas que ha modificado (lección 3). Una transacción que espera a un servicio externo o a que el usuario pulse un botón **bloquea a los demás** durante ese tiempo. La regla: **nada de llamadas de red ni esperas de usuario dentro de una transacción**.

## Puntos clave

- Una transacción es una unidad de trabajo: `COMMIT` la confirma y `ROLLBACK` la deshace.
- ACID: atomicidad, consistencia, aislamiento y durabilidad.
- La base de datos solo protege las reglas que conoce; exprésalas como restricciones.
- La durabilidad se apoya en el WAL.
- Mantén las transacciones cortas y sin esperas externas.

## Referencias

- PostgreSQL, [Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html).
- PostgreSQL, [Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html).
- Wikipedia, [ACID](https://en.wikipedia.org/wiki/ACID).
