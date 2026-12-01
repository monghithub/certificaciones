# Árboles y montículos

## Objetivos de aprendizaje

- **4.1** Explicar los árboles de búsqueda equilibrados y sus operaciones por orden.
- **4.2** Usar un montículo como cola de prioridad.
- **4.3** Obtener los k mayores sin ordenar todo.

## Árboles de búsqueda

En un **árbol binario de búsqueda**, cada nodo tiene a su izquierda las claves menores y a su derecha las mayores. Buscar es bajar comparando: tantos pasos como **altura** tenga el árbol. Si se **equilibra** (como los árboles rojo-negro), la altura es O(log n): con un millón de claves, unos 20 niveles.

`TreeMap` de Java es un árbol rojo-negro. Su documentación garantiza **log(n)** para `containsKey`, `get`, `put` y `remove`, y además mantiene las claves **ordenadas**:

```java
TreeMap<String, Integer> stock = new TreeMap<>(Map.of("pera", 3, "kiwi", 7, "uva", 1, "manzana", 5));
stock                    // {kiwi=7, manzana=5, pera=3, uva=1}
stock.ceilingKey("n")    // pera          (la primera clave >= "n")
stock.subMap("k", "p")   // {kiwi=7, manzana=5}   (rango [k, p))
```

Frente a una tabla hash (O(1) de media pero sin orden), un árbol cuesta O(log n) y a cambio permite **recorrer en orden, buscar el siguiente o el anterior y consultar rangos**. Es lo que hacen los índices de las bases de datos (árboles B).

En Python no hay un árbol ordenado en la biblioteca estándar: para pocos datos, una lista ordenada con `bisect` (lección 5); para muchos, paquetes como `sortedcontainers`.

## Montículos

Un **montículo** (*heap*) es un árbol guardado en un array en el que cada padre es menor que sus hijos. No está ordenado del todo, pero el **mínimo** siempre está arriba:

| Operación | Coste |
|---|---|
| Ver el mínimo | O(1) |
| Insertar | O(log n) |
| Extraer el mínimo | O(log n) |

Es la estructura de una **cola de prioridad**: atender primero lo más urgente. En Java, `PriorityQueue` (su documentación indica O(log n) para `offer` y `poll`); en Python, el módulo `heapq` sobre una lista.

```java
PriorityQueue<int[]> tareas = new PriorityQueue<>(Comparator.comparingInt(t -> t[0]));
// se añaden prioridades 3, 1, 2 → salen en el orden 10 20 30 (prioridad 1, 2, 3)
```

## Los k mayores

Para quedarse con los 5 valores mayores de un millón no hace falta ordenarlo todo:

```text
sorted()[-5:]: 152 ms | nlargest: 7 ms
```

`heapq.nlargest(5, datos)` recorre los datos una vez manteniendo un montículo de solo 5 elementos: O(n log k) en lugar de O(n log n). Útil para «los 10 productos más vendidos» o «las 100 peticiones más lentas».

## Puntos clave

- Un árbol de búsqueda equilibrado da O(log n) y mantiene el orden: siguiente, anterior y rangos.
- `TreeMap` es un árbol rojo-negro; los índices de bases de datos son árboles B.
- Un montículo da el mínimo en O(1) y lo extrae en O(log n): colas de prioridad.
- Para los k mayores, `heapq.nlargest`: 7 ms frente a 152 ms de ordenar un millón.

## Referencias

- Java, [TreeMap](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html).
- Java, [PriorityQueue](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html).
- Python, [heapq](https://docs.python.org/3/library/heapq.html).
