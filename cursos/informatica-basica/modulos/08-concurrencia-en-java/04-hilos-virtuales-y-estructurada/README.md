# Hilos virtuales y concurrencia estructurada

## Objetivos de aprendizaje

- **4.1** Saber cuándo compensan los hilos virtuales y cuándo no.
- **4.2** Explicar el *pinning* y por qué JDK 24 cambió el consejo sobre `synchronized`.
- **4.3** Lanzar subtareas con concurrencia estructurada y entender qué pasa si una falla.
- **4.4** Compartir datos con un ámbito acotado con `ScopedValue` en lugar de `ThreadLocal`.

Las pruebas usan JDK 21 y JDK 25 en Docker, con 4 procesadores. Los hilos virtuales se presentan en el tema de Java moderno; aquí se ven sus límites y lo que ha cambiado desde Java 21.

## Cuándo compensan

Un **hilo virtual** se desmonta de su hilo portador (*carrier*) cuando espera E/S, y el portador queda libre para otro. Compensa cuando las tareas **esperan** (red, base de datos, disco), no cuando calculan.

| Tarea | ¿Hilos virtuales? |
|---|---|
| Servidor que atiende muchas peticiones que esperan a la base de datos | Sí |
| Llamar en paralelo a varias API | Sí |
| Calcular sobre la CPU (comprimir, cifrar mucho, procesar imágenes) | No: un pool fijo del tamaño de los núcleos |
| Limitar cuántas conexiones se abren a una base de datos | El pool de conexiones o un `Semaphore` lo limita, no el número de hilos |

No se reutilizan ni se meten en un pool: se crea uno por tarea.

## Pinning: de JDK 21 a JDK 25

Hasta JDK 23, un hilo virtual que esperaba **dentro de un bloque `synchronized`** no podía desmontarse: quedaba **fijado** (*pinned*) a su portador. Mil tareas que esperan 100 ms dentro de `synchronized`, cada una con su propio cerrojo, con 4 portadores:

```text
Java 21, 4 procesadores: 1000 tareas de 100 ms dentro de synchronized en 25053 ms
Java 25, 4 procesadores: 1000 tareas de 100 ms dentro de synchronized en 115 ms
```

```mermaid
flowchart LR
    subgraph J21["<b>JDK 21</b>"]
        V1["<b>1000 hilos virtuales</b><br/>sleep dentro de synchronized"] -->|"fijados"| C1["<b>4 portadores</b><br/>de 4 en 4: 25 s"]
    end
    subgraph J25["<b>JDK 25</b>"]
        V2["<b>1000 hilos virtuales</b><br/>sleep dentro de synchronized"] -->|"se desmontan"| C2["<b>4 portadores</b><br/>todas a la vez: 0,1 s"]
    end
    J21 ~~~ J25
    class V1,V2 proceso
    class C1 aviso
    class C2 servicio
    class C2 foco
```

```nodos
J21:
  titulo: JDK 21
  texto: El hilo virtual que espera dentro de synchronized ocupa su portador. Con 4 portadores, las 1000 esperas de 100 ms se hacen de 4 en 4.
V1:
  titulo: Tareas en JDK 21
  texto: El consejo era cambiar synchronized por ReentrantLock en el código que esperaba E/S.
C1:
  concepto: pinning
J25:
  titulo: JDK 24 en adelante
  texto: El JEP 491 permitió desmontar los hilos virtuales dentro de synchronized.
V2:
  titulo: Tareas en JDK 25
  texto: El mismo código, sin cambios.
C2:
  titulo: Portadores libres
  texto: Las 1000 esperas se solapan y el total es poco más de una.
```

El **JEP 491** (JDK 24) eliminó ese fijado. Con JDK 24 o posterior ya no hace falta cambiar `synchronized` por `ReentrantLock` para usar hilos virtuales. Quedan casos raros de fijado, como las llamadas a código nativo.

## Concurrencia estructurada

Con `CompletableFuture` o con un ejecutor, si una subtarea falla, las demás siguen corriendo aunque su resultado ya no sirva. La **concurrencia estructurada** agrupa las subtareas en un ámbito: empiezan y terminan juntas, y si una falla, se cancelan las demás.

A noviembre de 2026 sigue en **preview**: quinta en JDK 25 (JEP 505), sexta en JDK 26 y séptima en JDK 27. Hace falta `--enable-preview`, y la API puede cambiar.

```java
try (var scope = StructuredTaskScope.open()) {
    Subtask<String> u = scope.fork(() -> usuario());   // tarda 300 ms
    Subtask<String> p = scope.fork(() -> pedidos());   // falla a los 100 ms
    scope.join();
    return u.get() + " " + p.get();
} catch (StructuredTaskScope.FailedException e) {
    // …
}
```

```text
falló en 112 ms: pedidos no responde; la otra subtarea terminó=false
```

El ámbito no esperó a `usuario()`: al fallar `pedidos()`, la canceló y salió a los 112 ms. Además, al terminar el bloque no queda ninguna subtarea suelta, y en un volcado de hilos se ve qué subtareas pertenecen a qué tarea.

## Valores con ámbito

`ThreadLocal` guarda un valor por hilo, por ejemplo el usuario de la petición. Con millones de hilos virtuales es caro, es mutable y, en pools, se queda con valores de tareas anteriores si no se limpia. **`ScopedValue`**, definitivo desde **JDK 25** (JEP 506), comparte un valor inmutable con todo lo que se llama dentro de un ámbito, también con las subtareas de la concurrencia estructurada:

```java
static final ScopedValue<String> USUARIO = ScopedValue.newInstance();

ScopedValue.where(USUARIO, "ana").run(() -> servicio.procesar());
// dentro de procesar() y de lo que llame: USUARIO.get() devuelve "ana"
```

Al salir de `run`, el valor deja de existir. No hay que limpiarlo.

## Puntos clave

- Los hilos virtuales compensan con tareas que esperan E/S, no con cálculo; se crea uno por tarea.
- Para limitar recursos (conexiones), usa el pool o un `Semaphore`, no el número de hilos.
- Hasta JDK 23, esperar dentro de `synchronized` fijaba el hilo; en la prueba, 25 s con JDK 21 frente a 0,1 s con JDK 25.
- Desde JDK 24 (JEP 491) no hace falta cambiar `synchronized` por `ReentrantLock` para usar hilos virtuales.
- La concurrencia estructurada cancela las subtareas hermanas si una falla; en noviembre de 2026 sigue en preview.
- `ScopedValue`, definitivo en JDK 25, sustituye a `ThreadLocal` para compartir datos inmutables en un ámbito.

## Referencias

- OpenJDK, [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491).
- OpenJDK, [JEP 505: Structured Concurrency (Fifth Preview)](https://openjdk.org/jeps/505) y [JEP 533 (Seventh Preview)](https://openjdk.org/jeps/533).
- OpenJDK, [JEP 506: Scoped Values](https://openjdk.org/jeps/506).
- Oracle, [Virtual Threads](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html).
