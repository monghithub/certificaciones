# Búsqueda, ordenación, recursión y grafos

## Objetivos de aprendizaje

- **5.1** Usar la búsqueda binaria sobre datos ordenados.
- **5.2** Ordenar con claves y aprovechar la estabilidad.
- **5.3** Evitar recálculos en recursiones con memoización.
- **5.4** Encontrar el camino más corto en un grafo con búsqueda en anchura.

## Búsqueda binaria

En una secuencia **ordenada**, se mira el elemento central y se descarta la mitad que no puede contener el valor. Con un millón de elementos, unos **20 pasos** (log₂ de un millón):

```text
index(): 24.28 ms | bisect: 0.81 µs | pasos binaria ≈ 20
```

`bisect.bisect_left` en Python y `Collections.binarySearch` o `Arrays.binarySearch` en Java la implementan. Solo funciona si los datos **están ordenados**; ordenarlos cuesta O(n log n), así que compensa cuando se busca muchas veces sobre los mismos datos. Si solo hace falta saber si algo está, un conjunto es más sencillo.

## Ordenación

Las ordenaciones de las bibliotecas estándar son O(n log n) y están muy optimizadas: no escribas la tuya. Lo que sí se decide es la **clave**:

```python
pedidos = [("ana", 3), ("luis", 1), ("eva", 3), ("juan", 2), ("bea", 1)]
sorted(pedidos, key=lambda p: p[1])
# [('luis', 1), ('bea', 1), ('juan', 2), ('ana', 3), ('eva', 3)]
```

La ordenación de Python es **estable**: los elementos con la misma clave conservan su orden original (luis antes que bea, ana antes que eva). Eso permite ordenar por varios criterios en pasadas sucesivas, de menos a más importante. En Java, `Collections.sort` y `List.sort` también son estables para objetos; con `Comparator.comparing(...).thenComparing(...)` se encadenan criterios.

## Recursión y memoización

Una función **recursiva** se llama a sí misma con un problema más pequeño. Fibonacci tal cual se define:

```python
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

```text
fib(30)=832040 sin memo: 2,692,537 llamadas, 76 ms
```

Calcula los mismos valores una y otra vez: el número de llamadas crece de forma **exponencial**. Con **memoización**, cada valor se calcula una vez:

```python
from functools import cache

@cache
def fibm(n):
    return n if n < 2 else fibm(n - 1) + fibm(n - 2)
```

```text
con @cache: 31 valores calculados, 8 µs
```

De 2,7 millones de llamadas a 31. Es la idea de la **programación dinámica**: resolver cada subproblema una vez. Ojo con la profundidad: Python limita la recursión (1 000 niveles por defecto); para problemas muy profundos, una versión iterativa.

## Grafos y búsqueda en anchura

Un **grafo** son nodos unidos por aristas: estaciones y vías, personas y amistades, servicios y dependencias. Se representa a menudo como **lista de adyacencia** (un diccionario de nodo a vecinos). Con una red de ejemplo:

```python
red = {
    "Centro": ["Mercado", "Plaza", "Puerto"],
    "Mercado": ["Centro", "Teatro", "Estación"],
    "Plaza": ["Centro", "Teatro", "Museo"],
    "Teatro": ["Mercado", "Plaza", "Parque"],
    "Parque": ["Teatro", "Estación", "Universidad"],
    "Estación": ["Mercado", "Parque"],
    "Museo": ["Plaza", "Universidad"],
    "Universidad": ["Museo", "Parque"],
    "Puerto": ["Centro"],
}
```

La **búsqueda en anchura** (BFS) explora por niveles con una **cola**: primero los vecinos, luego los vecinos de los vecinos. Así, la primera vez que llega al destino lo hace por el camino con **menos aristas**:

```python
def camino_mas_corto(grafo, origen, destino):
    previo = {origen: None}
    cola = deque([origen])
    while cola:
        actual = cola.popleft()
        if actual == destino:
            camino = []
            while actual is not None:
                camino.append(actual)
                actual = previo[actual]
            return camino[::-1]
        for vecino in grafo[actual]:
            if vecino not in previo:
                previo[vecino] = actual
                cola.append(vecino)
```

```text
Puerto → Universidad: ['Puerto', 'Centro', 'Plaza', 'Museo', 'Universidad']
Estación → Museo:     ['Estación', 'Parque', 'Universidad', 'Museo']
```

```mermaid
flowchart LR
    PUE["<b>Puerto</b>"] === CEN["<b>Centro</b>"]
    CEN --- MER["<b>Mercado</b>"]
    CEN === PLA["<b>Plaza</b>"]
    MER --- TEA["<b>Teatro</b>"]
    MER --- EST["<b>Estación</b>"]
    PLA --- TEA
    PLA === MUS["<b>Museo</b>"]
    TEA --- PAR["<b>Parque</b>"]
    PAR --- EST
    PAR --- UNI["<b>Universidad</b>"]
    MUS === UNI
    class PUE,UNI accion
    class CEN,MER,PLA,TEA,EST,MUS,PAR componente
    class PUE,UNI foco
```

```nodos
PUE:
  titulo: Origen
  texto: BFS empieza aquí y visita primero sus vecinos (nivel 1), luego los vecinos de estos (nivel 2), y así sucesivamente.
CEN:
  titulo: Centro
  texto: Nivel 1 desde Puerto.
MER:
  titulo: Mercado
  texto: Nivel 2. El camino por aquí hasta Universidad tiene 5 aristas.
PLA:
  titulo: Plaza
  texto: Nivel 2, en el camino más corto.
TEA:
  titulo: Teatro
  texto: Nivel 3.
EST:
  titulo: Estación
  texto: Nivel 3.
MUS:
  titulo: Museo
  texto: Nivel 3, en el camino más corto.
PAR:
  titulo: Parque
  texto: Nivel 4.
UNI:
  concepto: bfs
```

Reúne lo visto: una `deque` como cola (lección 2) y un diccionario para lo visitado (lección 3). Es O(nodos + aristas). Si las aristas tienen **pesos** (minutos entre estaciones), hace falta el algoritmo de Dijkstra, que usa un montículo (lección 4).

## Puntos clave

- Búsqueda binaria: unos 20 pasos en un millón de datos ordenados (0,8 µs frente a 24 ms).
- Ordena con las funciones estándar y una clave; la estabilidad permite ordenar por varios criterios.
- Memoización: `fib(30)` pasó de 2,7 millones de llamadas a 31 valores.
- BFS con una cola encuentra el camino con menos aristas; con pesos, Dijkstra.

## Referencias

- Python, [bisect](https://docs.python.org/3/library/bisect.html).
- Python, [Sorting techniques](https://docs.python.org/3/howto/sorting.html).
- Python, [functools.cache](https://docs.python.org/3/library/functools.html#functools.cache).
- Wikipedia, [Binary search](https://en.wikipedia.org/wiki/Binary_search) y [Breadth-first search](https://en.wikipedia.org/wiki/Breadth-first_search).
