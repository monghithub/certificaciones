# Estructuras lineales

## Objetivos de aprendizaje

- **2.1** Conocer el coste de las operaciones de una lista dinámica.
- **2.2** Explicar el coste amortizado de añadir al final.
- **2.3** Usar pilas y colas con la estructura adecuada.

## Listas dinámicas

Una `list` de Python o un `ArrayList` de Java guardan los elementos **seguidos en memoria**:

| Operación | Coste | Por qué |
|---|---|---|
| Acceso por índice `l[i]` | O(1) | Se calcula la posición directamente |
| Añadir al final `append` | O(1) amortizado | Suele haber hueco reservado |
| Insertar o borrar al principio | O(n) | Hay que desplazar todos los demás |
| Buscar un valor `x in l` | O(n) | Se recorre |

## Coste amortizado

La lista reserva **más capacidad** de la que usa. Midiendo cuándo cambia su tamaño en memoria al ir añadiendo elementos:

```text
la lista crece al llegar a: [1, 5, 9, 17, 25, 33, 41, 53]
```

Al llenarse, reserva un bloque mayor y **copia** todos los elementos (O(n)), pero eso pasa cada vez menos a menudo. Repartido entre todas las inserciones, añadir al final cuesta O(1): es el **coste amortizado**.

## Pilas y colas

- **Pila** (LIFO, el último que entra sale primero): el historial de «deshacer», las llamadas a funciones. Con una lista: `append` y `pop()` del final, ambas O(1).
- **Cola** (FIFO, el primero que entra sale primero): tareas pendientes, recorrido en anchura. Aquí la lista **falla**: sacar del principio (`pop(0)`) desplaza todo.

Vaciar una cola de `n` elementos:

```text
n=10,000:  lista      2.1 ms | deque   0.20 ms
n=100,000: lista    214.2 ms | deque   1.94 ms
```

Con diez veces más elementos, la lista tarda **cien veces** más (O(n) por cada `pop(0)`, O(n²) en total); `collections.deque` (cola doble) saca por los dos extremos en O(1). En Java, `ArrayDeque` cumple ese papel.

## Listas enlazadas

Una **lista enlazada** guarda cada elemento en un nodo con un puntero al siguiente. Insertar o borrar en un punto ya localizado es O(1), pero el acceso por índice es O(n), cada nodo ocupa memoria extra y, al estar dispersos, aprovechan peor la caché del procesador. Por eso `ArrayList` y `ArrayDeque` son la opción habitual en Java, y `LinkedList` se reserva para casos muy concretos.

## Puntos clave

- Lista dinámica: acceso por índice y `append` en O(1); insertar, borrar al principio o buscar, O(n).
- `append` es O(1) amortizado: la lista reserva capacidad y copia de vez en cuando.
- Pila con una lista; cola con `deque` (o `ArrayDeque`), nunca con `pop(0)`.
- `pop(0)` sobre 100 000 elementos: 214 ms frente a 1,9 ms con `deque`.
- Las listas enlazadas tienen usos muy concretos; lo habitual son las estructuras sobre arrays.

## Referencias

- Python Wiki, [Time complexity](https://wiki.python.org/moin/TimeComplexity).
- Python, [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque).
- Python, [Data structures](https://docs.python.org/3/tutorial/datastructures.html).
- Java, [ArrayList](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html).
