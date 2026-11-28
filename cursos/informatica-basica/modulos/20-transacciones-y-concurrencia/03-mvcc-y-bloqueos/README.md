# MVCC y bloqueos

## Objetivos de aprendizaje

- **3.1** Explicar cómo MVCC permite leer sin bloquear.
- **3.2** Identificar cuándo una escritura espera a otra.
- **3.3** Bloquear filas al leer con SELECT … FOR UPDATE.
- **3.4** Reconocer y evitar los interbloqueos.

## MVCC: varias versiones de cada fila

PostgreSQL usa **control de concurrencia multiversión** (MVCC): al modificar una fila no la sobrescribe, sino que crea una **versión nueva**. Cada transacción lee la versión que corresponde a su **instantánea**. Consecuencia práctica:

- **Las lecturas no bloquean a las escrituras** y **las escrituras no bloquean a las lecturas**.
- Lo que sí se bloquea es **escribir la misma fila**: dos transacciones no pueden modificar la misma fila a la vez.

Las versiones antiguas que ya nadie necesita las limpia el proceso **VACUUM** (normalmente, *autovacuum*).

## Escrituras que esperan

En la prueba, A ejecutó `UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1` sin confirmar. B intentó `UPDATE cuentas SET saldo = saldo - 20 WHERE id = 1`:

- B **quedó esperando** (el hilo seguía vivo medio segundo después).
- Al confirmar A, B continuó. En READ COMMITTED, B **vuelve a leer la fila ya modificada** antes de aplicar su cambio, así que el saldo final fue **50** (100 − 30 − 20): ninguna resta se perdió.

## SELECT … FOR UPDATE

Cuando la aplicación necesita **leer un valor, decidir y luego escribir**, puede bloquear la fila al leerla:

```sql
BEGIN;
SELECT saldo FROM cuentas WHERE id = 1 FOR UPDATE;   -- bloquea la fila
-- la aplicación decide con el saldo leído
UPDATE cuentas SET saldo = :nuevo WHERE id = 1;
COMMIT;
```

En la prueba, A hizo el `SELECT … FOR UPDATE` y B intentó lo mismo: B esperó hasta que A confirmó y entonces **leyó 70** (el valor ya actualizado por A), no 100. El saldo final fue 50. Sin `FOR UPDATE`, B habría leído 100 y su escritura habría borrado la de A (lección siguiente).

Variantes útiles: `FOR SHARE` (bloqueo compartido, para leer impidiendo cambios), `NOWAIT` (falla en lugar de esperar) y `SKIP LOCKED` (salta las filas bloqueadas, útil para colas de trabajo).

## Interbloqueos

A actualiza la cuenta 1 y B la cuenta 2. Después, A intenta actualizar la 2 (bloqueada por B) y B la 1 (bloqueada por A). Ninguna puede avanzar: es un **interbloqueo**. PostgreSQL lo detecta (comprueba si hay ciclo tras esperar `deadlock_timeout`, 1 segundo por defecto) y **aborta una de las transacciones**:

```mermaid
sequenceDiagram
    participant A as Transacción A
    participant BD as PostgreSQL
    participant B as Transacción B
    A->>BD: UPDATE cuenta 1 (la bloquea)
    B->>BD: UPDATE cuenta 2 (la bloquea)
    A->>BD: UPDATE cuenta 2: espera a B
    B->>BD: UPDATE cuenta 1: espera a A
    Note over BD: ciclo detectado tras deadlock_timeout
    BD--xA: DeadlockDetected, se aborta
    BD-->>B: continúa
```

```nodos
A:
  titulo: Transacción A
  texto: La abortada. La aplicación debe tratar el error como uno de serialización y reintentarla.
  seccion: 20-transacciones-y-concurrencia/04-patrones-en-la-aplicacion#reintentar
BD:
  concepto: interbloqueo-java
B:
  titulo: Transacción B
  texto: Sigue adelante cuando PostgreSQL aborta a A. Si las dos hubieran bloqueado las cuentas en el mismo orden (id ascendente), no habría ciclo.
```

```text
interbloqueo: {'a': 'DeadlockDetected', 'b': 'ok'}
```

Cómo evitarlos:

- **Acceder a las filas siempre en el mismo orden** (por ejemplo, por id ascendente). En una transferencia, bloquear primero la cuenta de id menor, sea origen o destino.
- Transacciones cortas.
- Tratar el error como uno de serialización: **reintentar** la transacción abortada.

## Puntos clave

- MVCC guarda versiones: leer no bloquea escribir, ni al revés.
- Dos escrituras sobre la misma fila se serializan: la segunda espera.
- En READ COMMITTED, un `UPDATE` que esperó vuelve a leer la fila actualizada.
- `SELECT … FOR UPDATE` bloquea la fila al leerla; `SKIP LOCKED` y `NOWAIT` cambian la espera.
- PostgreSQL detecta los interbloqueos y aborta una transacción; evítalos accediendo en el mismo orden.

## Referencias

- PostgreSQL, [Introduction to MVCC](https://www.postgresql.org/docs/current/mvcc-intro.html).
- PostgreSQL, [Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html).
- PostgreSQL, [SELECT](https://www.postgresql.org/docs/current/sql-select.html) (cláusula de bloqueo).
- PostgreSQL, [Lock management](https://www.postgresql.org/docs/current/runtime-config-locks.html) (`deadlock_timeout`).
