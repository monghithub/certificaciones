# Complejidad

## Objetivos de aprendizaje

- **1.1** Explicar qué mide la notación O.
- **1.2** Reconocer las clases de complejidad habituales.
- **1.3** Estimar la complejidad de un fragmento de código y comprobarla midiendo.

Las mediciones del tema se han hecho con **Python 3.15.2** (`timeit`) y **Java 25** en un mismo equipo. Los valores absolutos dependen de la máquina; lo que importa es **cómo crecen**.

## Qué mide la notación O

La **notación O** describe cómo crece el coste de un algoritmo cuando crece la entrada (`n`), ignorando constantes y detalles. No dice «cuánto tarda», sino «qué pasa si los datos se multiplican por 10».

Buscar un elemento que no está, en una lista y en un conjunto:

```text
n=    1,000: lista       3.8 µs | conjunto  0.03 µs
n=   10,000: lista      37.9 µs | conjunto  0.05 µs
n=  100,000: lista     382.3 µs | conjunto  0.02 µs
n=1,000,000: lista    3942.2 µs | conjunto  0.04 µs
```

- En la lista, `x in lista` compara uno a uno: con 10 veces más datos, tarda 10 veces más. Es **O(n)**, lineal.
- En el conjunto, `x in conjunto` calcula el hash y va directo: el tiempo **no cambia** con el tamaño. Es **O(1)** de media.

## Clases habituales

| Clase | Nombre | Cómo crece | Ejemplo | Si n se multiplica por 10 | Pasos con n = 10 · 100 · 1000 |
|---|---|---|---|---|---|
| O(1) | Constante | ![O(1), constante](curva:1) | Acceso por índice, búsqueda en un conjunto | Igual | 1 · 1 · 1 |
| O(log n) | Logarítmica | ![O(log n), logarítmica](curva:log) | Búsqueda binaria | Unos pasos más | ≈3 · ≈7 · ≈10 |
| O(n) | Lineal | ![O(n), lineal](curva:n) | Recorrer una lista | ×10 | 10 · 100 · 1000 |
| O(n log n) | Casi lineal | ![O(n log n), casi lineal](curva:nlogn) | Ordenar | Algo más de ×10 | ≈33 · ≈664 · ≈10 000 |
| O(n²) | Cuadrática | ![O(n²), cuadrática](curva:n2) | Comparar todos con todos | ×100 | 100 · 10 000 · 1 000 000 |
| O(2ⁿ) | Exponencial | ![O(2ⁿ), exponencial](curva:2n) | Fibonacci recursivo ingenuo | Inviable muy pronto | 1024 · ≈10³⁰ · ≈10³⁰¹ |

La columna **Cómo crece** dibuja cada fórmula para n de 0 a 20: en horizontal, el tamaño de la entrada; en vertical, los pasos, cada gráfica a su escala, con el valor que alcanza en n = 20. la constante no se mueve, la logarítmica sube rápido y se aplana, la lineal sube recta, la cuadrática se curva hacia arriba y la exponencial apenas se mueve hasta que se dispara. Para comparar tamaños entre clases, mira la última columna: con n = 1000, un algoritmo O(n²) da un millón de pasos y uno O(2ⁿ) más que átomos hay en el universo observable (unos 10⁸⁰).

## Estimar y medir

Buscar duplicados comparando cada elemento con todos los demás (dos bucles anidados) frente a recordar los vistos en un conjunto:

```python
def dup_cuadratico(xs):
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            if xs[i] == xs[j]:
                return True
    return False

def dup_lineal(xs):
    vistos = set()
    for x in xs:
        if x in vistos:
            return True
        vistos.add(x)
    return False
```

```text
n=1000: cuadrático     5.3 ms | lineal  0.02 ms
n=2000: cuadrático    25.8 ms | lineal  0.04 ms
n=4000: cuadrático   107.6 ms | lineal  0.07 ms
```

Al **duplicar** `n`, la cuadrática tarda unas **cuatro veces** más y la lineal, el doble. Con un millón de elementos, la cuadrática pasaría de horas; la lineal, milisegundos.

Reglas para estimar:

- Un bucle sobre `n` elementos: O(n). Dos anidados sobre los mismos datos: O(n²).
- Cuidado con las operaciones **ocultas**: un `x in lista` o un `lista.index()` dentro de un bucle convierte un O(n) en O(n²).
- Se queda el término que más crece: O(n² + n) es O(n²).

Y medir: la notación O dice cómo escala, pero para datos pequeños una constante grande puede importar más. Con 20 elementos, cualquier algoritmo es rápido.

## Puntos clave

- La notación O describe cómo crece el coste, no cuánto tarda.
- O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ): de mejor a peor.
- Lista frente a conjunto: 3,9 ms frente a 0,04 µs con un millón de elementos.
- Duplicar `n` multiplica por 4 un algoritmo cuadrático.
- Busca bucles anidados y operaciones lineales ocultas dentro de bucles.

## Referencias

- Wikipedia, [Big O notation](https://en.wikipedia.org/wiki/Big_O_notation).
- Python Wiki, [Time complexity](https://wiki.python.org/moin/TimeComplexity).
