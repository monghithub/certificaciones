# Hilos y memoria

## Objetivos de aprendizaje

- **1.1** Explicar por qué `contador++` no es seguro entre hilos.
- **1.2** Reconocer un problema de visibilidad y corregirlo con `volatile`.
- **1.3** Usar la relación «ocurre antes» del modelo de memoria de Java para razonar sobre el código concurrente.
- **1.4** Explicar por qué una prueba que «sale bien» no demuestra que el código sea correcto.

Todo se ha ejecutado con **JDK 25.0.5** (Eclipse Temurin, en Docker) como programas de un solo fichero (`java Carrera.java`).

## La condición de carrera

Cuatro hilos incrementan un `int` compartido un millón de veces cada uno:

```java
static int contador = 0;
// en cada uno de los 4 hilos:
for (int i = 0; i < 1_000_000; i++) contador++;
```

```text
intento 1 sin sincronizar: 3,809,830 de 4,000,000
intento 2 sin sincronizar: 4,000,000 de 4,000,000
intento 3 sin sincronizar: 4,000,000 de 4,000,000
```

`contador++` son **tres pasos**: leer el valor, sumar uno y escribirlo. Si dos hilos leen el mismo valor antes de que el otro escriba, se pierde un incremento. En el primer intento se perdieron 190 170.

```mermaid
sequenceDiagram
    participant H1 as Hilo 1
    participant M as contador
    participant H2 as Hilo 2
    H1->>M: lee 41
    H2->>M: lee 41
    H1->>M: escribe 42
    H2->>M: escribe 42
    Note over M: dos incrementos, el contador solo sube uno
```

```nodos
H1:
  titulo: Hilo 1
  texto: Lee, suma y escribe en pasos separados que otro hilo puede intercalar.
M:
  concepto: condicion-de-carrera
H2:
  titulo: Hilo 2
  texto: Leyó el valor antes de que el hilo 1 escribiera, y su escritura borra el incremento del otro.
```

## Que funcione no prueba nada

Los intentos 2 y 3 dieron el resultado correcto. No es que el código funcione: el compilador JIT optimizó el bucle, y la ventana en la que los hilos se pisan casi desapareció **en esa ejecución**. Con otra carga, otro equipo u otra versión de la JVM, vuelve a fallar.

Esa es la dificultad de la concurrencia: **los fallos son intermitentes**. Una prueba que pasa no demuestra que el código sea correcto; hay que razonarlo con el modelo de memoria.

## Visibilidad

Un hilo espera a que otro le avise con una variable:

```java
static boolean parar = false;             // sin volatile
static volatile boolean pararV = false;   // con volatile
// hilo: while (!parar) n++;
```

```text
hilo con volatile terminó
tras 3 s: sin volatile vivo=true, con volatile vivo=false
```

El hilo sin `volatile` **no se paró nunca**, aunque el principal había puesto `parar = true`. Sin ninguna garantía de visibilidad, el JIT puede leer la variable una sola vez y convertir el bucle en `while (true)`. Es legal según el modelo de memoria.

## El modelo de memoria: ocurre antes

El modelo de memoria de Java (JLS, capítulo 17) define cuándo un hilo ve lo que escribió otro con la relación **ocurre antes** (*happens-before*). Algunas de las que la crean:

| Acción en el hilo A | Acción en el hilo B | Garantía |
|---|---|---|
| Escribir una variable `volatile` | Leer esa misma variable | B ve lo que A escribió antes de la escritura |
| Liberar un cerrojo (salir de `synchronized`) | Tomar el mismo cerrojo | B ve todo lo que A hizo dentro y antes |
| `thread.start()` | El código del hilo arrancado | El hilo ve lo anterior al `start` |
| El código del hilo | `thread.join()` en otro hilo | Quien hace `join` ve lo que hizo el hilo |

Sin una de estas relaciones, no hay garantía. `volatile` resuelve la **visibilidad**, pero no la **atomicidad**: `contador++` sobre un `volatile int` sigue perdiendo incrementos, porque siguen siendo tres pasos. Para eso están los cerrojos y los atómicos (lección 2).

## Puntos clave

- `contador++` son tres pasos; dos hilos pueden pisarse y perder incrementos.
- Una prueba concurrente que sale bien no demuestra nada: los fallos son intermitentes.
- Sin `volatile` ni sincronización, un hilo puede no ver nunca el cambio de otro.
- El modelo de memoria garantiza la visibilidad solo con relaciones «ocurre antes»: `volatile`, cerrojos, `start` y `join`.
- `volatile` da visibilidad, no atomicidad.

## Referencias

- Oracle, [The Java Language Specification, capítulo 17: Threads and Locks](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html).
