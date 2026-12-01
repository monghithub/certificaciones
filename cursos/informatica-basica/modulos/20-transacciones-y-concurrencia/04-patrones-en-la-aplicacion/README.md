# Patrones en la aplicación

## Objetivos de aprendizaje

- **4.1** Evitar la actualización perdida con escrituras relativas en SQL.
- **4.2** Aplicar el bloqueo pesimista o el optimista según el caso.
- **4.3** Reintentar transacciones ante errores de serialización e interbloqueos.
- **4.4** Combinar transacciones con llamadas externas sin perder coherencia.

## El fallo clásico: leer, calcular y escribir

```python
saldo = db.execute("SELECT saldo FROM cuentas WHERE id = 1").fetchone()[0]
db.execute("UPDATE cuentas SET saldo = %s WHERE id = 1", (saldo - 30,))
```

Con dos procesos haciendo esto a la vez en READ COMMITTED (uno resta 30 y otro 20, con un saldo inicial de 100), el resultado en la prueba fue **80**, no 50: la segunda escritura **borró** la primera. Es la **actualización perdida**, y READ COMMITTED no la evita porque la base de datos no sabe que el valor escrito dependía de una lectura anterior.

```mermaid
sequenceDiagram
    participant A as Proceso A
    participant BD as PostgreSQL
    participant B as Proceso B
    A->>BD: SELECT saldo → 100
    B->>BD: SELECT saldo → 100
    A->>BD: UPDATE saldo = 70
    B->>BD: UPDATE saldo = 80
    Note over A,B: saldo final 80, no 50: la resta de A se ha perdido
```

```nodos
A:
  titulo: Proceso A
  texto: Lee 100, resta 30 en la aplicación y escribe 70.
BD:
  concepto: nivel-de-aislamiento
B:
  concepto: actualizacion-perdida
```

## Las soluciones

| Solución | Cómo | Cuándo |
|---|---|---|
| **Escritura relativa** | `UPDATE cuentas SET saldo = saldo - 30 WHERE id = 1`, con la regla como restricción (`CHECK (saldo >= 0)`) | Siempre que el cálculo se pueda expresar en SQL. Es la más simple: dio 50 en la prueba |
| **Bloqueo pesimista** | `SELECT … FOR UPDATE` y después escribir | La decisión necesita lógica de la aplicación y los conflictos son frecuentes |
| **Bloqueo optimista** | Columna `version`: `UPDATE … SET …, version = version + 1 WHERE id = 1 AND version = :leida` | Conflictos poco frecuentes, o lecturas y escrituras separadas por la interacción del usuario |
| **SERIALIZABLE** con reintentos | La base de datos detecta cualquier anomalía | Reglas sobre varias filas que no caben en una restricción |

### Bloqueo optimista

No bloquea al leer: detecta el conflicto al escribir. Cada fila lleva un número de versión, y el `UPDATE` solo se aplica si la versión no ha cambiado desde que se leyó:

```sql
UPDATE cuentas SET saldo = 70, version = version + 1
WHERE id = 1 AND version = 0;
```

En la prueba, dos procesos leyeron la versión 0 y escribieron con esta condición: el primero actualizó **1 fila** y el segundo **0 filas**. Cero filas significa «alguien cambió esto antes que tú»: la aplicación vuelve a leer y decide, o avisa al usuario. JPA lo implementa con la anotación `@Version`.

Es el patrón natural cuando entre la lectura y la escritura pasa el tiempo de un usuario editando un formulario: no se puede tener una transacción abierta y una fila bloqueada mientras tanto.

## Reintentar

Los errores de serialización (`SerializationFailure`) y los interbloqueos (`DeadlockDetected`) **no son fallos del programa**: son la forma en que la base de datos protege la coherencia. La respuesta correcta es **repetir la transacción entera** desde el principio, releyendo los datos:

```python
for intento in range(3):
    try:
        with conexion.transaction():
            reservar(conexion, ...)
        break
    except (psycopg.errors.SerializationFailure, psycopg.errors.DeadlockDetected):
        if intento == 2:
            raise
```

Solo es seguro reintentar si la transacción **no ha hecho nada fuera de la base de datos** (enviar un correo, cobrar).

## Transacciones y efectos externos

La base de datos no puede deshacer un correo enviado ni un cobro hecho. Patrones habituales:

- **Primero la base de datos, después el efecto externo**, y que el efecto sea **idempotente** (repetirlo no cambia nada; por ejemplo, con una clave de idempotencia en la pasarela de pago).
- **Patrón *outbox***: en la misma transacción que cambia los datos, se inserta una fila en una tabla de mensajes pendientes; otro proceso la lee y envía el mensaje. Se estudia en el tema de arquitectura dirigida por eventos.

## Puntos clave

- Leer, calcular en la aplicación y escribir pierde actualizaciones en READ COMMITTED.
- Lo más simple es la escritura relativa en SQL, con la regla como restricción.
- Pesimista (`FOR UPDATE`) cuando hay conflictos frecuentes; optimista (columna de versión) cuando son raros o hay usuarios de por medio.
- Ante errores de serialización o interbloqueos, repite la transacción entera.
- Los efectos externos van después de confirmar, de forma idempotente, o con el patrón *outbox*.

## Referencias

- PostgreSQL, [Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html).
- PostgreSQL, [Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html).
- Wikipedia, [Optimistic concurrency control](https://en.wikipedia.org/wiki/Optimistic_concurrency_control).
