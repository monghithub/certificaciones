# java.util.concurrent

## Objetivos de aprendizaje

- **3.1** Ejecutar tareas con un `ExecutorService` y cerrarlo correctamente.
- **3.2** Componer operaciones asíncronas con `CompletableFuture`, con plazos y valores por defecto.
- **3.3** Usar `ConcurrentHashMap` sin caer en «comprobar y luego actuar».
- **3.4** Coordinar productores y consumidores con una cola bloqueante acotada.

Ejecutado con JDK 25.0.5.

## Ejecutores

Crear un `Thread` por tarea a mano no escala ni se controla bien. Un **`ExecutorService`** recibe tareas y las reparte entre hilos:

| Ejecutor | Para qué |
|---|---|
| `Executors.newFixedThreadPool(n)` | Tareas de cálculo: tantos hilos como núcleos, más o menos |
| `Executors.newVirtualThreadPerTaskExecutor()` | Tareas que esperan E/S: un hilo virtual por tarea (lección 4) |
| `Executors.newScheduledThreadPool(n)` | Tareas periódicas o con retraso |

Desde JDK 19, `ExecutorService` es `AutoCloseable`: con `try` con recursos, al salir del bloque espera a que terminen las tareas.

```java
try (var ex = Executors.newFixedThreadPool(4)) {
    for (int h = 0; h < 4; h++) ex.submit(tarea);
}   // aquí ya han terminado todas
```

## CompletableFuture

**`CompletableFuture`** representa un resultado que llegará, y permite combinarlo sin bloquear. Tres llamadas a la vez, una de ellas demasiado lenta:

```java
var usuario = CompletableFuture.supplyAsync(() -> lento("ana", 200), ex);
var pedidos = CompletableFuture.supplyAsync(() -> lento("3 pedidos", 300), ex);
var stock   = CompletableFuture.supplyAsync(() -> lento("stock", 5000), ex)
        .completeOnTimeout("stock desconocido", 500, TimeUnit.MILLISECONDS);

String r = usuario.thenCombine(pedidos, (u, p) -> u + ", " + p)
                  .thenCombine(stock, (x, s) -> x + ", " + s)
                  .join();
```

```text
ana, 3 pedidos, stock desconocido en 509 ms
```

Las tres corrieron en paralelo: el total fue el del plazo (500 ms), no la suma. `completeOnTimeout` dio un valor por defecto al servicio lento en lugar de esperar cinco segundos.

| Método | Para qué |
|---|---|
| `thenApply` | Transformar el resultado |
| `thenCompose` | Encadenar otra operación asíncrona que depende del resultado |
| `thenCombine` | Combinar dos resultados independientes |
| `allOf` / `anyOf` | Esperar a todos o al primero |
| `completeOnTimeout` / `orTimeout` | Valor por defecto o error si tarda demasiado |
| `exceptionally` / `handle` | Recuperarse de un error |

`exceptionally` convirtió un fallo en un valor por defecto: `valor por defecto (caído)`.

## ConcurrentHashMap: comprobar y luego actuar

Cada operación de `ConcurrentHashMap` es atómica, pero **una secuencia de operaciones no**. Ocho hilos cuentan visitas, cien mil veces cada uno:

```java
Integer v = m.get("visitas"); m.put("visitas", v == null ? 1 : v + 1);   // get + put
b.merge("visitas", 1, Integer::sum);                                        // merge
```

```text
get + put: 659,004   merge: 800,000   (esperado 800.000)
get + put: 618,918   merge: 800,000
get + put: 570,188   merge: 800,000
```

Entre el `get` y el `put`, otro hilo puede escribir, y su valor se pierde. Es la misma condición de carrera de la lección 1, en otra forma. Las operaciones compuestas atómicas son `merge`, `compute`, `computeIfAbsent` y `putIfAbsent`.

## Productor y consumidor

Una **cola bloqueante** acotada desacopla a quien produce trabajo de quien lo consume y frena al productor si el consumidor no da abasto:

```mermaid
flowchart LR
    P["<b>Productor</b><br/>put()"]
    Q[("<b>ArrayBlockingQueue</b><br/>capacidad 5")]
    C["<b>Consumidor</b><br/>take() / poll()"]
    P -->|"bloquea si está llena"| Q
    Q -->|"bloquea si está vacía"| C
    class P,C proceso
    class Q dato
    class Q foco
```

```nodos
P:
  titulo: Productor
  texto: Con la cola llena, put espera. En la prueba quedó en estado WAITING con 5 elementos en la cola.
Q:
  concepto: cola-bloqueante
C:
  titulo: Consumidor
  texto: Cuando retira elementos, el productor sigue. Al vaciar la cola, el productor terminó.
```

```text
con el consumidor parado, la cola tiene 5 y el productor está WAITING
consumidos todos; productor TERMINATED
```

Una cola **sin límite** (`LinkedBlockingQueue` sin capacidad) no frena nada: si el consumidor es más lento, crece hasta agotar la memoria.

## Puntos clave

- Usa ejecutores en lugar de hilos a mano; con `try` con recursos, se espera a que terminen las tareas.
- `CompletableFuture` combina resultados sin bloquear; con `completeOnTimeout` y `exceptionally`, el servicio lento o caído no arrastra al resto.
- En `ConcurrentHashMap`, `get` y después `put` pierde actualizaciones; usa `merge`, `compute` o `putIfAbsent`.
- Una cola bloqueante acotada frena al productor; una sin límite puede agotar la memoria.

## Referencias

- Oracle, [java.util.concurrent](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html).
- Oracle, [CompletableFuture](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html), [ConcurrentHashMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) y [ExecutorService](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html).
