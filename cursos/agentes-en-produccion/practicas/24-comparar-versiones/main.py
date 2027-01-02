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
