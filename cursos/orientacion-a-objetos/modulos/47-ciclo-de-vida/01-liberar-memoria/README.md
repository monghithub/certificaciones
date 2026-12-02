# Cómo se libera la memoria

## Objetivos de aprendizaje

- **4.7.1** Explicar cómo liberan la memoria Java y Python.

## Nadie llama a `free`

Ni Java ni Python tienen una orden para destruir un objeto. La memoria se libera **sola** cuando el objeto ya no se puede alcanzar desde el programa: es la **recolección de basura**. Lo que cambia es **cómo** y **cuándo**.

## Java: trazado desde las raíces

El recolector parte de las **raíces** (variables locales de los hilos activos, atributos estáticos…) y marca todo lo que se alcanza siguiendo referencias. Lo no marcado es basura.

- **Cuándo:** cuando la máquina virtual lo decide, normalmente al llenarse una zona de memoria. `System.gc()` es solo una **petición**.
- **Ciclos:** no son problema; un ciclo inalcanzable no se marca.
- **Recolectores:** la JVM trae varios (G1, ZGC, Parallel, Serial) para equilibrar pausas y rendimiento; la guía de ajuste de Java 25 los describe.
- **`finalize()`** está **obsoleto y marcado para eliminar** (JEP 421, Java 18): no se sabe cuándo se ejecuta, ni si se ejecuta.

## CPython: conteo de referencias y recolector de ciclos

- Cada objeto **cuenta cuántas referencias** apuntan a él. Al llegar a cero, se libera **en ese mismo momento**.
- Los **ciclos** (A apunta a B y B a A) nunca llegan a cero: de ellos se encarga un **recolector de ciclos** (módulo `gc`), que actúa de vez en cuando o con `gc.collect()`.
- El conteo es un detalle de **CPython**, la implementación habitual; otras, como PyPy, no lo usan, así que no conviene depender de él.

```mermaid
flowchart LR
    subgraph J["☕ <b>Java</b>"]
        JR["🌱 <b>Raíces</b>"] --> JA["📦 <b>Alcanzables</b><br/>se conservan"]
        JB["🗑️ <b>Inalcanzables</b><br/>incluidos ciclos"]
    end
    subgraph P["🐍 <b>CPython</b>"]
        PC["🔢 <b>Contador a cero</b><br/>se libera al momento"]
        PG["♻️ <b>Ciclos</b><br/>los recoge gc"]
    end
    class JR,JA dato
    class JB aviso
    class PC accion
    class PG proceso
```

```nodos
J:
  concepto: recoleccion-de-basura
  texto: Java recolecta por trazado desde las raíces, cuando la máquina virtual decide.
JR:
  titulo: Raíces
  texto: Variables de los hilos activos, atributos estáticos y otras referencias de partida.
JA:
  titulo: Objetos alcanzables
  texto: Los que se llegan a marcar siguiendo referencias desde las raíces.
JB:
  titulo: Basura
  texto: Lo que no se alcanza, aunque forme ciclos. Se libera cuando actúe el recolector.
P:
  concepto: conteo-de-referencias
PC:
  titulo: Liberación inmediata
  texto: Al desaparecer la última referencia, CPython libera el objeto en ese momento.
PG:
  titulo: Recolector de ciclos
  texto: El módulo gc busca grupos de objetos que solo se apuntan entre sí.
```

## Qué implica al diseñar

- **No uses la recolección para liberar recursos** (ficheros, conexiones): no se sabe cuándo pasará. Cierra explícitamente (`try-with-resources`, `with`).
- **Las fugas de memoria existen igual:** un objeto que sigue referenciado (en una caché, una lista estática, un suscriptor que nunca se dio de baja) no se libera nunca.
- En CPython, un `del` libera al momento si era la última referencia; en Java, quitar la referencia solo lo hace **elegible**.

## Puntos clave

- Java y Python liberan la memoria solos cuando un objeto deja de ser alcanzable.
- Java traza desde las raíces cuando la JVM decide; `System.gc()` solo lo pide; `finalize` está obsoleto.
- CPython cuenta referencias (liberación inmediata) y añade un recolector de ciclos (`gc`).
- No liberes recursos con la recolección: ciérralos explícitamente.
- Un objeto que sigue referenciado no se libera: así nacen las fugas de memoria.

## Referencias

- Oracle, [Garbage Collection Tuning Guide](https://docs.oracle.com/en/java/javase/25/gctuning/) (Java 25) y [JEP 421: Deprecate Finalization for Removal](https://openjdk.org/jeps/421).
- Documentación de Python, [`gc`](https://docs.python.org/3/library/gc.html) y [`object.__del__`](https://docs.python.org/3/reference/datamodel.html#object.__del__).
