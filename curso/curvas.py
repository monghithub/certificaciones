"""Gráficas pequeñas de funciones de crecimiento (complejidad) como SVG.

En Markdown se escriben como una imagen con la dirección `curva:<id>`, p. ej. `![O(n²)](curva:n2)`,
y la consola las dibuja con ejes y la línea de la fórmula. Solo se admiten las fórmulas de CURVAS:
el contenido nunca se evalúa como código.
"""
import math
import re
from html import escape

# id -> (fórmula legible, función, primer n de la gráfica)
CURVAS = {
    "1": ("1", lambda n: 1.0, 0),
    "log": ("log n", lambda n: math.log2(n), 1),
    "n": ("n", lambda n: float(n), 0),
    "nlogn": ("n log n", lambda n: n * math.log2(n) if n > 0 else 0.0, 0),
    "n2": ("n²", lambda n: float(n * n), 0),
    "n3": ("n³", lambda n: float(n ** 3), 0),
    "2n": ("2ⁿ", lambda n: 2.0 ** n, 0),
}
N_MAX = 20
ANCHO, ALTO = 150, 92
X0, Y0, X1, Y1 = 26, 74, 140, 8  # origen de los ejes y extremos (x1 a la derecha, y1 arriba)
_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def _numero(v: float) -> str:
    """Formato corto en español: 4,3 · 86 · 400 · ≈10⁶."""
    if v < 10 and v != int(v):
        return f"{v:.1f}".replace(".", ",")
    if v < 10_000:
        return f"{round(v):,}".replace(",", " ")
    return "≈10" + str(round(math.log10(v))).translate(_SUP)


def svg(id_: str, alt: str) -> str | None:
    """SVG de la curva `id_`, o None si no existe."""
    if id_ not in CURVAS:
        return None
    _, f, n0 = CURVAS[id_]
    pasos = [n0 + (N_MAX - n0) * k / 120 for k in range(121)]
    valores = [f(n) for n in pasos]
    tope = max(valores)
    techo = tope * 2 if min(valores) == tope else tope  # la constante queda a media altura

    def px(n):
        return X0 + (n / N_MAX) * (X1 - 6 - X0)

    def py(v):
        return Y0 - (v / techo) * (Y0 - Y1 - 8)

    puntos = " ".join(f"{px(n):.1f},{py(v):.1f}" for n, v in zip(pasos, valores))
    yfin = py(valores[-1])
    t = escape(alt, quote=True)
    return (
        f'<svg class="curva" viewBox="0 0 {ANCHO} {ALTO}" width="{ANCHO}" height="{ALTO}" role="img" aria-label="{t}">'
        f"<title>{t}</title>"
        f'<line class="guia" x1="{X0}" y1="{yfin:.1f}" x2="{px(N_MAX):.1f}" y2="{yfin:.1f}"/>'
        f'<path class="eje" d="M{X0} {Y0}H{X1}M{X0} {Y0}V{Y1}"/>'
        f'<path class="flecha" d="M{X1} {Y0}l-5 -3v6zM{X0} {Y1}l-3 5h6z"/>'
        f'<polyline class="linea" points="{puntos}"/>'
        f'<text x="{X0 - 3}" y="{yfin + 3:.1f}" text-anchor="end">{_numero(valores[-1])}</text>'
        f'<text x="{X0 - 3}" y="{Y0 + 3}" text-anchor="end">0</text>'
        f'<text x="{px(N_MAX):.1f}" y="{Y0 + 12}" text-anchor="middle">{N_MAX}</text>'
        f'<text x="{X1}" y="{Y0 - 5}" text-anchor="end" class="nombre">n</text>'
        f'<text x="{X0 + 4}" y="{Y1 + 4}" class="nombre">pasos</text>'
        "</svg>"
    )


def validar(carpeta) -> list[str]:
    """Errores por cada `curva:<id>` desconocida en los Markdown del curso (`carpeta`)."""
    errores = []
    for f in sorted(carpeta.rglob("*.md")):
        for c in re.findall(r"\]\(curva:([^)\s]*)\)", f.read_text(encoding="utf8")):
            if c not in CURVAS:
                errores.append(f"{f.relative_to(carpeta.parent)}: curva desconocida 'curva:{c}' (válidas: {', '.join(CURVAS)})")
    return errores
