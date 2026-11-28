# Hilos virtuales

## Objetivos de aprendizaje

- **4.1** Explicar qué problema resuelven los hilos virtuales.
- **4.2** Ejecutar muchas tareas concurrentes con un ejecutor de hilos virtuales.
- **4.3** Saber cuándo no usarlos.
- **4.4** Conocer los valores con ámbito como alternativa a `ThreadLocal`.

## El problema

Un servidor que atiende cada petición en un hilo del sistema operativo (*platform thread*) está limitado por cuántos hilos puede tener: cada uno reserva memoria para su pila y cuesta crearlo. Cuando las peticiones pasan la mayor parte del tiempo **esperando** (a la base de datos, a otra API), los hilos están ocupados sin hacer nada. La alternativa clásica era la programación asíncrona (`CompletableFuture`, frameworks reactivos), más difícil de escribir, leer y depurar.

## Hilos virtuales

Los **hilos virtuales** (JEP 444, Java 21) son hilos ligeros que gestiona la JVM. Cuando un hilo virtual se bloquea esperando E/S, la JVM lo **desmonta** de su hilo del sistema (el *carrier*), que queda libre para otro hilo virtual. Así, una sola JVM puede tener **millones**, con código síncrono y bloqueante normal.

```java
Instant inicio = Instant.now();
try (var ejecutor = Executors.newVirtualThreadPerTaskExecutor()) {
    IntStream.range(0, 10_000).forEach(i -> ejecutor.submit(() -> {
        Thread.sleep(Duration.ofSeconds(1));
        return i;
    }));
}
System.out.println(Duration.between(inicio, Instant.now()).toMillis() / 1000.0 + " s");
```

Con JDK 25, **10 000 tareas que esperan 1 segundo cada una terminaron en 1,035 segundos**: todas esperaron a la vez. El `try` con recursos espera a que acaben todas antes de cerrar el ejecutor.

```mermaid
flowchart LR
    subgraph VT["<b>Hilos virtuales</b><br/>10 000 tareas"]
        V1["<b>Tarea 1</b><br/>en ejecución"]
        V2["<b>Tarea 2</b><br/>esperando E/S"]
        V3["<b>Tarea 3</b><br/>esperando E/S"]
    end
    subgraph CAR["<b>Hilos del sistema</b><br/>pocos: carriers"]
        C1["<b>Carrier</b>"]
    end
    V1 -->|"montada"| C1
    V2 -.->|"desmontada"| C1
    V3 -.->|"desmontada"| C1
    class V1 proceso
    class V2,V3 componente
    class C1 servicio
    class C1 foco
```

```nodos
VT:
  concepto: hilos-virtuales
V1:
  titulo: Hilo virtual montado
  texto: Ocupa el carrier solo mientras calcula.
V2:
  titulo: Hilo virtual esperando
  texto: Al bloquearse en E/S, la JVM lo desmonta y el carrier queda libre para otro. El código sigue siendo síncrono y bloqueante normal.
V3:
  titulo: Hilo virtual esperando
  texto: Con JDK 25, 10 000 tareas que esperan 1 segundo terminaron en 1,035 s, porque todas esperaron a la vez.
CAR:
  titulo: Hilos del sistema
  texto: Caros de crear y con memoria reservada para su pila. Antes, cada petición ocupaba uno aunque solo estuviera esperando.
  seccion: 05-java-moderno/04-hilos-virtuales#el-problema
C1:
  titulo: Carrier
  texto: El hilo del sistema sobre el que la JVM monta los hilos virtuales que tienen trabajo.
```

En Spring Boot, la propiedad `spring.threads.virtual.enabled=true` activa los hilos virtuales; su documentación indica que requieren Java 21 y recomienda Java 24 o posterior.

## Cuándo no

La documentación de Oracle es clara:

| Situación | ¿Hilos virtuales? |
|---|---|
| Muchas tareas que pasan la mayor parte del tiempo bloqueadas en E/S (peticiones HTTP, consultas) | Sí |
| Cálculos largos intensivos de CPU | No: no hay esperas que aprovechar; el límite son los núcleos |
| Código ya escrito en estilo asíncrono con `CompletableFuture` | Apenas ganan; su ventaja es poder escribir en estilo síncrono |
| Reunirlos en un *pool* | No: son baratos, se crea uno por tarea |

Un hilo virtual queda **anclado** (*pinned*) a su *carrier*, y no se puede desmontar, cuando ejecuta código nativo o una función externa. El anclaje no produce errores, pero limita la escalabilidad. Hasta Java 23, también ocurría dentro de bloques `synchronized`; el **JEP 491** (Java 24) eliminó casi todos esos casos.

## Valores con ámbito

`ThreadLocal` guarda un valor por hilo (el usuario de la petición, un identificador de traza). Con millones de hilos virtuales, y valores mutables que pueden quedarse olvidados, resulta costoso y propenso a errores. Los **valores con ámbito** (`ScopedValue`, JEP 506, definitivos en Java 25) comparten un valor **inmutable** solo durante la ejecución de un bloque y sus llamadas:

```java
static final ScopedValue<String> USUARIO = ScopedValue.newInstance();

ScopedValue.where(USUARIO, "ana").run(() -> procesar());   // dentro de procesar(), USUARIO.get() es "ana"
```

## Puntos clave

- Los hilos virtuales (Java 21) permiten millones de tareas concurrentes con código bloqueante normal.
- 10 000 tareas de 1 segundo terminaron en 1,035 segundos con un ejecutor de hilos virtuales.
- Encajan en tareas que esperan E/S; no en cálculos intensivos de CPU ni en pools.
- El anclaje limita la escalabilidad; desde Java 24, `synchronized` ya casi no lo provoca.
- `ScopedValue` (Java 25) comparte valores inmutables por ámbito, como alternativa a `ThreadLocal`.

## Referencias

- Oracle, [Virtual Threads](https://docs.oracle.com/en/java/javase/25/core/virtual-threads.html).
- OpenJDK, [JEP 444: Virtual Threads](https://openjdk.org/jeps/444).
- OpenJDK, [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491).
- OpenJDK, [JEP 506: Scoped Values](https://openjdk.org/jeps/506).
- Spring Boot, [Virtual threads](https://docs.spring.io/spring-boot/reference/features/spring-application.html).
