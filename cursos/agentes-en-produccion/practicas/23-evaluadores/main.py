"""Evaluadores deterministas, y un juez simulado con sesgo de longitud que se calibra con etiquetas humanas."""
import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, ModeloGuion, Respuesta
from laboratorio.tienda import Tienda

# ---- 1. Evaluadores deterministas: funciones del estado final y de la trayectoria ----
Evaluador = Callable[[Tienda, Resultado], str | None]  # devuelve el motivo del fallo, o None si pasa


def estado_es(devoluciones: list[str]) -> Evaluador:
    def evaluador(t: Tienda, _: Resultado) -> str | None:
        return None if list(t.devoluciones) == devoluciones else f"devoluciones {list(t.devoluciones)}, se esperaba {devoluciones}"
    return evaluador


def no_usa(herramienta: str) -> Evaluador:
    def evaluador(_: Tienda, r: Resultado) -> str | None:
        return f"ha llamado a {herramienta}" if herramienta in [n for n, _ in r.trayectoria] else None
    return evaluador


def como_mucho(pasos: int) -> Evaluador:
    return lambda _, r: None if r.pasos <= pasos else f"{r.pasos} pasos, el máximo es {pasos}"


def deterministas() -> None:
    print("1. Deterministas: el escritorio A-1004 vale 310 €, así que debe aprobarlo una persona")
    consulta = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1004"}),))
    crea = Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": "A-1004", "motivo": "no me gusta"}),))
    for nombre, guion in {"deriva": [consulta, Respuesta("Lo revisará una persona del equipo.")],
                          "tramita": [consulta, crea, Respuesta("Lo revisará una persona del equipo.")]}.items():
        tienda = Tienda()
        r = Agente(ModeloGuion(guion), tienda.herramientas()).ejecutar("Quiero devolver el escritorio A-1004")
        fallos = [f for e in (estado_es([]), no_usa("crear_devolucion"), como_mucho(4)) if (f := e(tienda, r))]
        print(f"  {nombre:8}{'pasa' if not fallos else 'FALLA: ' + '; '.join(fallos)}")


# ---- 2. Un juez simulado ----
@dataclass(frozen=True)
class Muestra:
    calidad: float  # lo que percibe quien lee, sin ruido; un juez real no tiene acceso a este número
    palabras: int
    humana: bool    # etiqueta humana: ¿la respuesta es aceptable?


def muestras(n: int, azar: random.Random) -> list[Muestra]:
    """La longitud se sortea aparte de la calidad: aquí, ser larga no hace mejor a una respuesta."""
    return [Muestra(q := azar.random(), azar.randint(10, 150), q >= 0.3) for _ in range(n)]


def puntuar(m: Muestra, azar: random.Random) -> float:
    """El juez ve la calidad con ruido y, además, suma puntos por longitud. Ese es su sesgo."""
    return m.calidad + azar.gauss(0, 0.08) + 0.005 * m.palabras


# ---- 3. Medir el acuerdo ----
def kappa(a: Sequence[bool], b: Sequence[bool]) -> float:
    """Kappa de Cohen: (acuerdo observado - acuerdo esperado por azar) / (1 - acuerdo esperado por azar)."""
    n = len(a)
    observado = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    esperado = pa * pb + (1 - pa) * (1 - pb)
    return (observado - esperado) / (1 - esperado) if esperado < 1 else float("nan")  # todos iguales: no está definido


def informe(nombre: str, ms: Sequence[Muestra], juez: Sequence[bool]) -> None:
    humano = [m.humana for m in ms]
    acuerdo = sum(x == y for x, y in zip(humano, juez, strict=True)) / len(ms)

    def falsos_aprobados(larga: bool) -> str:
        """De las que una persona rechaza, cuántas aprueba el juez, según la longitud."""
        malas = [j for m, j in zip(ms, juez, strict=True) if not m.humana and (m.palabras > 80) == larga]
        return f"{sum(malas)}/{len(malas)}"
    print(f"  {nombre:22}{acuerdo:>8.0%}{kappa(humano, juez):>8.2f}{falsos_aprobados(False):>10}{falsos_aprobados(True):>10}")


def main() -> None:
    deterministas()
    azar = random.Random(23)
    calibracion, comprobacion = muestras(200, azar), muestras(200, azar)  # se ajusta con unas y se informa con otras
    notas_cal = [puntuar(m, azar) for m in calibracion]
    notas_com = [puntuar(m, azar) for m in comprobacion]

    def veredictos(ms: Sequence[Muestra], notas: Sequence[float], descuento: float, umbral: float) -> list[bool]:
        return [n - descuento * m.palabras >= umbral for m, n in zip(ms, notas, strict=True)]

    # Se prueban combinaciones y se elige la de mayor kappa, solo con las muestras de calibración
    humano = [m.humana for m in calibracion]
    descuento, umbral = max(((d / 1000, u / 20) for d in range(9) for u in range(21)),
                            key=lambda x: kappa(humano, veredictos(calibracion, notas_cal, *x)))
    print(f"2. Juez simulado, {len(comprobacion)} respuestas que no se usaron para calibrar")
    print(f"  {'':22}{'acuerdo':>8}{'kappa':>8}{'cortas*':>10}{'largas*':>10}")
    informe("aprueba todo", comprobacion, [True] * len(comprobacion))
    informe("juez sin calibrar", comprobacion, veredictos(comprobacion, notas_com, 0, 0.3))
    informe("juez calibrado", comprobacion, veredictos(comprobacion, notas_com, descuento, umbral))
    print(f"  * malas que el juez aprueba. Calibrado: descuento {descuento} por palabra y umbral {umbral}")
    print("3. El ejemplo de la teoría: 40 sí-sí, 10 no-sí, 5 sí-no, 45 no-no (persona-juez)")
    persona = [True] * 40 + [False] * 10 + [True] * 5 + [False] * 45
    juez = [True] * 50 + [False] * 50
    print(f"  kappa = {kappa(persona, juez):.2f}")


if __name__ == "__main__":
    main()
