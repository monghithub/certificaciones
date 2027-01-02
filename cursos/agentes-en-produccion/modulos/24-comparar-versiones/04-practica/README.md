# Práctica: ¿es mejor la versión B?

## Objetivos de aprendizaje

- **2.4.1** Estimar pass@k y pass^k a partir de intentos repetidos.
- **2.4.2** Calcular intervalos y comprobar cuántas veces aciertan.
- **2.4.3** Comparar dos versiones con McNemar y con remuestreo, y ver cuántos casos hacen falta.

## Qué vas a hacer

Vas a comparar dos versiones **simuladas** de Nara: cada una es una tabla con la probabilidad de acertar un caso fácil, medio o difícil. Como las probabilidades se conocen, puedes comprobar si los métodos dicen la verdad, algo imposible con un agente real. La tasa verdadera de A es del 70 % y la de B, del 81 %.

Todo el azar sale de una semilla, así que la salida se repite.

## El código

[//]: # (practica:24-comparar-versiones)

```python
"""Comparar versiones con rigor: pass@k, pass^k, intervalo de Wilson y prueba pareada. Los agentes son simulados."""
import math
import random
from collections.abc import Sequence
from statistics import NormalDist, fmean, stdev

Z = NormalDist().inv_cdf(0.975)  # 1,96 para un nivel de confianza del 95 %
# Probabilidad de acertar cada tipo de caso. La versión B mejora los casos medios y difíciles, y los fáciles siguen igual.
VERSION_A = {"fácil": 0.98, "medio": 0.60, "difícil": 0.15}
VERSION_B = {"fácil": 0.98, "medio": 0.80, "difícil": 0.40}
MEZCLA = ["fácil"] * 5 + ["medio"] * 3 + ["difícil"] * 2
MEDIA_A, MEDIA_B = (fmean(v[t] for t in MEZCLA) for v in (VERSION_A, VERSION_B))


def sortear_casos(n: int, azar: random.Random) -> list[str]:
    return azar.choices(MEZCLA, k=n)


def ejecutar(version: dict[str, float], casos: Sequence[str], k: int, azar: random.Random) -> list[list[bool]]:
    """Una fila por caso y una columna por intento."""
    return [[azar.random() < version[c] for _ in range(k)] for c in casos]


# ---- Repeticiones ----
def pass_at_k(filas: Sequence[Sequence[bool]], k: int) -> float:
    """Al menos un éxito en k intentos. Estimador sin sesgo a partir de n intentos por caso (arXiv 2406.12045)."""
    return 1 - fmean(math.comb(len(f) - sum(f), k) / math.comb(len(f), k) for f in filas)


def pass_hat_k(filas: Sequence[Sequence[bool]], k: int) -> float:
    """Los k intentos con éxito."""
    return fmean(math.comb(sum(f), k) / math.comb(len(f), k) for f in filas)


# ---- Intervalos ----
def wilson(exitos: int, n: int) -> tuple[float, float]:
    p = exitos / n
    centro, radio = p + Z**2 / (2 * n), Z * math.sqrt(p * (1 - p) / n + Z**2 / (4 * n**2))
    return (centro - radio) / (1 + Z**2 / n), (centro + radio) / (1 + Z**2 / n)


def por_casos(filas: Sequence[Sequence[bool]]) -> tuple[float, float]:
    """Cada caso aporta un solo dato, su media. Así las repeticiones no se cuentan como casos nuevos."""
    medias = [fmean(f) for f in filas]
    m, error = fmean(medias), stdev(medias) / math.sqrt(len(medias))
    return m - Z * error, m + Z * error


# ---- Comparación pareada ----
def mcnemar(a: Sequence[bool], b: Sequence[bool]) -> tuple[int, int, float]:
    """Prueba exacta bilateral. Solo informan los casos en que A y B discrepan; si son iguales, es una moneda al aire."""
    solo_a = sum(x and not y for x, y in zip(a, b, strict=True))
    solo_b = sum(y and not x for x, y in zip(a, b, strict=True))
    n = solo_a + solo_b
    cola = sum(math.comb(n, i) for i in range(min(solo_a, solo_b) + 1)) / 2**n
    return solo_a, solo_b, min(1.0, 2 * cola)


def remuestreo(a: Sequence[Sequence[bool]], b: Sequence[Sequence[bool]], azar: random.Random) -> tuple[float, float]:
    """Intervalo de la diferencia B - A. Se remuestrean casos enteros, con todos sus intentos."""
    difs = [fmean(y) - fmean(x) for x, y in zip(a, b, strict=True)]
    medias = sorted(fmean(azar.choices(difs, k=len(difs))) for _ in range(4000))
    return medias[100], medias[3899]  # se deja fuera el 2,5 % de cada lado


def rango(i: tuple[float, float]) -> str:
    return f"de {i[0]:.1%} a {i[1]:.1%}"


def main() -> None:
    azar = random.Random(24)
    casos = sortear_casos(60, azar)
    a, b = ejecutar(VERSION_A, casos, 8, azar), ejecutar(VERSION_B, casos, 8, azar)
    tasa = fmean(fmean(f) for f in a)
    print(f"1. Versión A: 60 casos, 8 intentos por caso, tasa por intento {tasa:.1%}")
    print("  k   pass@k  pass^k  tasa elevada a k")
    for k in (1, 2, 4, 8):
        print(f"  {k}{pass_at_k(a, k):>9.1%}{pass_hat_k(a, k):>8.1%}{tasa**k:>12.1%}")

    print(f"2. Intervalos del 95 % para la tasa de A (la verdadera es {MEDIA_A:.1%})")
    primeros = [f[0] for f in a]
    print(f"  Wilson, 60 casos con 1 intento     {sum(primeros)}/60   {rango(wilson(sum(primeros), 60))}")
    print(f"  por casos, 60 casos con 8 intentos        {rango(por_casos(a))}")
    print(f"  MAL: Wilson con 480 «casos»        {sum(map(sum, a))}/480 {rango(wilson(sum(map(sum, a)), 480))}")
    dentro = {"por casos": 0, "MAL": 0}
    for _ in range(1000):
        f = ejecutar(VERSION_A, sortear_casos(60, azar), 8, azar)
        for nombre, (bajo, alto) in (("por casos", por_casos(f)), ("MAL", wilson(sum(map(sum, f)), 480))):
            dentro[nombre] += bajo <= MEDIA_A <= alto
    print("  en 1000 evaluaciones, aciertan la tasa verdadera:", ", ".join(f"{n} {v / 10:.1f} %" for n, v in dentro.items()))

    print("3. ¿Es B mejor que A? Los mismos 60 casos")
    solo_a, solo_b, p = mcnemar(primeros, [f[0] for f in b])
    print(f"  McNemar, 1 intento: solo acierta A {solo_a}, solo acierta B {solo_b}, p = {p:.3f}")
    print(f"  remuestreo, 8 intentos: B - A = {fmean(map(fmean, b)) - tasa:+.1%}, {rango(remuestreo(a, b, azar))}")

    print(f"4. Cuántas veces de 1000 sale p < 0,05 (diferencia verdadera de B: {MEDIA_B - MEDIA_A:+.1%})")
    print("  casos   A contra B   A contra A")
    for n in (20, 60, 200):
        detecta = []
        for otra in (VERSION_B, VERSION_A):
            veces = 0
            for _ in range(1000):
                cs = sortear_casos(n, azar)
                x, y = ([f[0] for f in ejecutar(v, cs, 1, azar)] for v in (VERSION_A, otra))
                veces += mcnemar(x, y)[2] < 0.05
            detecta.append(veces)
        print(f"  {n:>5}{detecta[0]:>13}{detecta[1]:>13}")


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Versión A: 60 casos, 8 intentos por caso, tasa por intento 61.7%
  k   pass@k  pass^k  tasa elevada a k
  1    61.7%   61.7%       61.7%
  2    74.0%   49.3%       38.0%
  4    83.8%   39.0%       14.5%
  8    91.7%   31.7%        2.1%
2. Intervalos del 95 % para la tasa de A (la verdadera es 70.0%)
  Wilson, 60 casos con 1 intento     35/60   de 45.7% a 69.9%
  por casos, 60 casos con 8 intentos        de 52.5% a 70.8%
  MAL: Wilson con 480 «casos»        296/480 de 57.2% a 65.9%
  en 1000 evaluaciones, aciertan la tasa verdadera: por casos 95.1 %, MAL 65.8 %
3. ¿Es B mejor que A? Los mismos 60 casos
  McNemar, 1 intento: solo acierta A 1, solo acierta B 12, p = 0.003
  remuestreo, 8 intentos: B - A = +16.0%, de 11.5% a 20.8%
4. Cuántas veces de 1000 sale p < 0,05 (diferencia verdadera de B: +11.0%)
  casos   A contra B   A contra A
     20           55            6
     60          320           31
    200          891           36
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 24-comparar-versiones
```

## Qué observar

1. **pass@8 es 91,7 % y pass^8, 31,7 %,** con los mismos datos. El atajo de elevar la tasa a 8 da 2,1 %: supone que todos los casos son igual de difíciles y no lo son.
2. **La muestra ha salido difícil.** La tasa medida es 61,7 % y la verdadera, 70 %. El intervalo de Wilson de este ejemplo llega a 69,9 % y la deja fuera por una décima. No es un fallo de la fórmula: un intervalo del 95 % falla una de cada veinte veces, y aquí ha tocado.
3. **Juntar los 480 intentos da un intervalo más estrecho y peor:** también deja fuera la tasa verdadera, y por cuatro puntos. En mil evaluaciones acierta el 65,8 %, frente al 95,1 % del método por casos.
4. **McNemar detecta la diferencia con un intento por caso** (12 a 1, *p* = 0,003). El remuestreo añade el tamaño: entre 11,5 y 20,8 puntos.
5. **Ese intervalo tampoco contiene la diferencia verdadera,** 11 puntos, por medio punto. La muestra tiene 16 casos difíciles de 60, cuando lo esperable eran 12, y en ellos B mejora más. Ejecutar más intentos de los mismos casos no corrige qué casos han tocado.
6. **La última tabla es la que conviene recordar.** Con 20 casos se detecta la mejora 55 veces de 1000. Con 200, 891. La columna de falsas alarmas se queda por debajo de 50: la prueba exacta es prudente.

## Ejercicios

1. Cambia la versión B para que solo mejore los casos difíciles, de 0,15 a 0,40. ¿Cuántos casos hacen falta para detectarlo la mitad de las veces?
2. En el punto 4, usa 3 intentos por caso y cuenta como acierto que pasen al menos 2. ¿Mejora la detección con 60 casos? ¿Más que pasar a 200 casos?
3. Cambia `remuestreo` para que sortee intentos sueltos en lugar de casos. ¿Qué le pasa a la anchura del intervalo?
4. Escribe una función que diga si B «no es peor que A» con un margen de 3 puntos.

### Preguntas de reflexión

- **Si repites la práctica con otras diez semillas, ¿cuántos intervalos del 95 % esperas que fallen?** Alrededor de medio de media: lo normal es que no falle ninguno o que falle uno.
- **Con presupuesto para 480 ejecuciones por versión, ¿60 casos con 8 intentos o 480 casos con uno?** Para comparar las medias, 480 casos distintos, si puedes escribirlos. Las repeticiones hacen falta para estudiar la constancia, pass^k.
- **¿Por qué no basta con dar el valor *p*?** Porque no dice cuánto mejora ni en qué categorías. Con muchos casos, una mejora irrelevante también da un *p* pequeño.
