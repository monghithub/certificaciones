# Errores y diagnóstico

## Objetivos de aprendizaje

- **5.1** Evitar que las excepciones de las tareas se pierdan.
- **5.2** Reconocer el agotamiento de un pool cuyas tareas esperan a otras del mismo pool.
- **5.3** Diagnosticar interbloqueos y bloqueos con un volcado de hilos.
- **5.4** Aplicar una lista de comprobación al revisar código concurrente.

Ejecutado con JDK 25.0.5 en Docker; los volcados se obtuvieron con `jstack`.

## Excepciones que nadie ve

Con `submit`, la excepción de una tarea se guarda en su `Future` y **no aparece en ningún sitio** hasta que alguien llama a `get()`:

```java
Future<?> f = ex.submit(() -> { throw new IllegalStateException("falló el cálculo"); });
```

```text
con submit no se ve nada hasta llamar a get()
get(): java.lang.IllegalStateException: falló el cálculo
```

Si nadie llama a `get()`, el fallo pasa inadvertido: ni traza, ni registro. Formas de evitarlo:

- Llamar siempre a `get()` o `join()` y tratar la excepción.
- Con `CompletableFuture`, terminar la cadena con `exceptionally` o `whenComplete` que registre el error.
- Con concurrencia estructurada, el fallo se propaga solo al ámbito (lección 4).
- Con `execute` en lugar de `submit`, la excepción llega al manejador de excepciones no capturadas del hilo, que por defecto la imprime.

## Un pool que se espera a sí mismo

Un pool fijo de 2 hilos. Dos tareas lanzan subtareas en el **mismo pool** y esperan su resultado con `get()`:

```text
tras 2 s, sin resultado: los 2 hilos del pool esperan subtareas que no tienen hilo donde ejecutarse
```

```mermaid
flowchart LR
    subgraph POOL["<b>Pool fijo de 2 hilos</b>"]
        H1["<b>Hilo 1</b><br/>tarea f: espera A y B"]
        H2["<b>Hilo 2</b><br/>tarea g: espera C"]
    end
    COLA[("<b>Cola del pool</b><br/>A, B, C sin hilo")]
    H1 -.->|"get()"| COLA
    H2 -.->|"get()"| COLA
    class H1,H2 aviso
    class COLA dato
    class COLA foco
```

```nodos
POOL:
  concepto: executor
H1:
  titulo: Hilo 1
  texto: Ocupado esperando el resultado de A y B, que están en la cola.
H2:
  titulo: Hilo 2
  texto: Ocupado esperando el resultado de C.
COLA:
  titulo: Subtareas en cola
  texto: Necesitan un hilo libre del mismo pool, y no lo habrá nunca. No es un interbloqueo de cerrojos, así que jstack no lo detecta como tal.
```

Es un **agotamiento del pool** (*thread starvation deadlock*): no hay cerrojos, así que `jstack` no lo marca como interbloqueo, pero nada avanza. Se evita **no bloqueando** dentro de un pool en espera de tareas del mismo pool: componiendo con `thenCompose`, usando otro ejecutor para las subtareas o, con hilos virtuales, un hilo por tarea.

## Volcados de hilos

Un **volcado de hilos** (*thread dump*) muestra qué hace cada hilo y qué cerrojos tiene o espera. `jstack PID` lo obtiene, y detecta los interbloqueos de cerrojos:

```text
Found one Java-level deadlock:
=============================
"transferencia-A-a-B":
  waiting to lock monitor 0x000071bbd0001810 (object 0x000000029fc0fed8, a java.lang.Object),
  which is held by "transferencia-B-a-A"
"transferencia-B-a-A":
  waiting to lock monitor 0x000071bbc4000f40 (object 0x000000029fc0fec8, a java.lang.Object),
  which is held by "transferencia-A-a-B"
```

| Herramienta | Para qué |
|---|---|
| `jstack PID` | Volcado de los hilos de plataforma, con detección de interbloqueos |
| `jcmd PID Thread.dump_to_file -format=json fichero` | Volcado que incluye los hilos virtuales |
| `ThreadMXBean.findDeadlockedThreads()` | Detectar interbloqueos desde la propia aplicación, por ejemplo en una comprobación de salud |

Pon **nombre** a los hilos (`new Thread(r, "transferencia-A-a-B")`, `Thread.ofVirtual().name(…)`): en un volcado con cientos de hilos, `Thread-17` no dice nada. Haz dos o tres volcados separados unos segundos: un hilo que aparece siempre en el mismo sitio está atascado ahí.

## Lista de comprobación

| Pregunta | Si la respuesta es no |
|---|---|
| ¿Cada dato compartido está protegido por un cerrojo, es atómico, es inmutable o está confinado a un hilo? | Condición de carrera |
| ¿Las secuencias «comprobar y luego actuar» son una sola operación (`merge`, `compute`)? | Actualizaciones perdidas |
| ¿Los cerrojos anidados se toman siempre en el mismo orden? | Interbloqueo |
| ¿Hay alguna espera de red o de disco dentro de un cerrojo? | Todo el servicio en cola |
| ¿Alguien lee el resultado o la excepción de cada tarea? | Fallos silenciosos |
| ¿Las tareas de un pool esperan a otras del mismo pool? | Agotamiento del pool |
| ¿Las colas tienen límite? | Memoria agotada |
| ¿Los hilos tienen nombre? | Volcados ilegibles |

## Puntos clave

- Con `submit`, una excepción queda en el `Future` y nadie la ve si no se llama a `get()`.
- Termina las cadenas de `CompletableFuture` tratando el error, o usa concurrencia estructurada.
- Una tarea que espera a otra del mismo pool fijo puede bloquear el pool entero sin que `jstack` lo marque como interbloqueo.
- `jstack` muestra los interbloqueos de cerrojos; `jcmd … Thread.dump_to_file` incluye los hilos virtuales.
- Pon nombre a los hilos y haz varios volcados seguidos para ver qué está atascado.
- Revisa el código concurrente con la lista de comprobación, porque las pruebas no garantizan nada.

## Referencias

- Oracle, [jstack](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jstack.html) y [ThreadMXBean](https://docs.oracle.com/en/java/javase/25/docs/api/java.management/java/lang/management/ThreadMXBean.html).
- Oracle, [ExecutorService](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html).
- Oracle, [Virtual Threads](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html), sección sobre volcados de hilos.
