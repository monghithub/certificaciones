# Cerrojos y atómicos

## Objetivos de aprendizaje

- **2.1** Proteger una sección crítica con `synchronized` o `ReentrantLock`.
- **2.2** Usar las variables atómicas y saber cuándo compensa `LongAdder`.
- **2.3** Explicar cómo se produce un interbloqueo y cómo evitarlo.
- **2.4** Elegir entre cerrojo, atómico o no compartir el estado.

Ejecutado con JDK 25.0.5, cuatro hilos haciendo un millón de incrementos cada uno.

## synchronized y ReentrantLock

Un **cerrojo** deja entrar a un solo hilo a la vez en la sección que protege, y además crea la relación «ocurre antes» de la lección 1:

```java
static final Object cerrojo = new Object();
synchronized (cerrojo) { conLock++; }
```

| | `synchronized` | `ReentrantLock` |
|---|---|---|
| Liberación | Automática al salir del bloque, también con excepción | Manual, en un `finally` |
| Intentar con plazo | No | `tryLock(1, SECONDS)` |
| Interrumpir la espera | No | `lockInterruptibly()` |
| Equidad (por orden de llegada) | No | Opcional |
| Condiciones de espera | `wait`/`notify` | Varias `Condition` |

Usa `synchronized` por defecto y `ReentrantLock` cuando necesites esperar con plazo o poder interrumpir. Con `ReentrantLock`, el patrón es siempre:

```java
cerrojo.lock();
try {
    // sección crítica
} finally {
    cerrojo.unlock();
}
```

Protege siempre el mismo dato con el **mismo** cerrojo, y mantén la sección crítica corta: nada de llamadas de red dentro.

## Atómicos

Para un contador, un cerrojo es demasiado. Las clases de `java.util.concurrent.atomic` hacen la operación en un paso indivisible:

```text
synchronized:  4,000,000 en 195 ms
AtomicLong:    4,000,000 en 52 ms
LongAdder:     4,000,000 en 67 ms
```

Los tres dan el total exacto. `AtomicLong` usa una instrucción de comparar e intercambiar del procesador. `LongAdder` reparte la suma en varias celdas para que los hilos no compitan por la misma, y está pensado para **mucha contención**; con solo cuatro hilos, en la prueba fue algo más lento que `AtomicLong`. Úsalo para contadores muy disputados (métricas) que se leen poco, porque `sum()` recorre todas las celdas y no es una instantánea exacta mientras se escribe.

## Interbloqueos

Dos transferencias, una de A a B y otra de B a A, toman los cerrojos de las cuentas en orden contrario:

```java
// transferencia-A-a-B                // transferencia-B-a-A
synchronized (cuentaA) {              synchronized (cuentaB) {
    synchronized (cuentaB) { … }          synchronized (cuentaA) { … }
}                                     }
```

```text
transferencia-A-a-B espera java.lang.Object@2a5c8d3f, que tiene transferencia-B-a-A
transferencia-B-a-A espera java.lang.Object@b3ca52e, que tiene transferencia-A-a-B
```

```mermaid
flowchart LR
    T1["<b>transferencia-A-a-B</b><br/>tiene la cuenta A"]
    T2["<b>transferencia-B-a-A</b><br/>tiene la cuenta B"]
    T1 -->|"espera la cuenta B"| T2
    T2 -->|"espera la cuenta A"| T1
    class T1,T2 aviso
    class T1 foco
```

```nodos
T1:
  concepto: interbloqueo-java
T2:
  titulo: El otro hilo
  texto: Tiene la cuenta B y espera la A. Ninguno de los dos avanzará nunca, y Java no lo resuelve solo.
```

Java **no deshace** un interbloqueo: los dos hilos quedan parados para siempre. Se detecta con `ThreadMXBean.findDeadlockedThreads()`, que dio el resultado anterior, o con `jstack` (lección 5). Formas de evitarlo:

- **Orden global de cerrojos:** tomarlos siempre en el mismo orden, por ejemplo por número de cuenta, sea origen o destino.
- **`tryLock` con plazo:** si no se consigue el segundo cerrojo a tiempo, soltar el primero y reintentar.
- **Menos cerrojos anidados:** cada cerrojo dentro de otro es una oportunidad de interbloqueo.

## Elegir

| Situación | Herramienta |
|---|---|
| Un contador o una referencia que cambia sola | `AtomicLong`, `AtomicReference` |
| Contador muy disputado, de lectura ocasional | `LongAdder` |
| Varios datos que deben cambiar juntos | `synchronized` o `ReentrantLock` |
| Esperar el cerrojo con plazo | `ReentrantLock.tryLock` |
| Datos que se pueden no compartir | Objetos inmutables o confinados a un hilo: no necesitan nada |

La mejor sincronización es la que no hace falta: los `record` inmutables y el estado local de cada tarea eliminan el problema de raíz.

## Puntos clave

- Un cerrojo da exclusión mutua y visibilidad; usa `synchronized` por defecto y `ReentrantLock` para plazos e interrupciones.
- Con `ReentrantLock`, `unlock()` siempre en un `finally`.
- Los atómicos hacen operaciones indivisibles sin cerrojo; en la prueba, `AtomicLong` tardó 52 ms frente a 195 de `synchronized`.
- `LongAdder` compensa con mucha contención; con poca, `AtomicLong` basta.
- Un interbloqueo no se resuelve solo; evítalo con un orden global de cerrojos o con `tryLock` y plazo.
- Lo inmutable y lo no compartido no necesitan sincronización.

## Referencias

- Oracle, [The Java Language Specification, capítulo 17](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html).
- Oracle, [LongAdder](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/LongAdder.html) y [ThreadMXBean](https://docs.oracle.com/en/java/javase/25/docs/api/java.management/java/lang/management/ThreadMXBean.html).
