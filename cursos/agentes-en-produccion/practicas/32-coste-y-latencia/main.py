"""Coste por tarea resuelta y percentiles de latencia, con caché de prefijo y enrutado. Modelo, tiempos y precios inventados."""
import math
import random
from collections.abc import Sequence
from dataclasses import dataclass, replace

TAREAS = 2000
PREFIJO = 3000        # tokens fijos: definiciones de herramientas e instrucciones
VIDA_CACHE = 300.0    # segundos que dura una entrada de la caché desde su último uso
COSTE_FALLO = 3.0     # € de que una persona atienda lo que el agente no resuelve
LECTURA, ESCRITURA = 0.2, 1.2  # un token leído de la caché cuesta el 20 % de uno normal; guardarlo, el 120 %


@dataclass(frozen=True)
class Precio:
    entrada: float          # € por millón de tokens
    salida: float
    tokens_segundo: float   # velocidad al generar
    pasos: int              # el modelo pequeño da más rodeos
    acierto: tuple[float, float]  # probabilidad de resolver una tarea fácil y una difícil


MODELOS = {"grande": Precio(4.0, 20.0, 80, 4, (0.97, 0.92)),
           "pequeño": Precio(0.8, 4.0, 160, 5, (0.96, 0.45))}


@dataclass(frozen=True)
class Plan:
    nombre: str
    modelo: str = "grande"     # "grande", "pequeño" o "enrutado"
    cache: bool = False
    prefijo_estable: bool = True


@dataclass(frozen=True)
class Ejecucion:
    coste: float
    segundos: float
    resuelta: bool


def percentil(valores: Sequence[float], p: float) -> float:
    """Percentil por rango más cercano: el menor valor que deja al menos un p % de los datos en él o por debajo."""
    return sorted(valores)[max(0, math.ceil(p / 100 * len(valores)) - 1)]


def ejecutar(plan: Plan, tarea: int, llegada: float, ultimo_uso: dict[str, float]) -> Ejecucion:
    azar = random.Random(f"tarea-{tarea}")  # mismas tareas y mismo azar en todos los planes: la comparación es pareada
    dificil = azar.random() < 0.2
    suerte, acierta_enrutador = azar.random(), azar.random() < 0.95
    modelo = plan.modelo
    if modelo == "enrutado":
        modelo = "grande" if dificil == acierta_enrutador else "pequeño"
    m = MODELOS[modelo]
    en_cache = PREFIJO if llegada - ultimo_uso.get(modelo, -math.inf) <= VIDA_CACHE else 0
    coste, segundos, contexto = 0.0, 0.0, PREFIJO + 100
    for _ in range(m.pasos):
        if not plan.cache:
            nuevos, entrada = contexto, contexto
        else:
            leidos = en_cache if plan.prefijo_estable else 0
            nuevos = contexto - leidos
            entrada = leidos * LECTURA + nuevos * ESCRITURA
        salida = azar.randint(60, 180)
        coste += (entrada * m.entrada + salida * m.salida) / 1e6
        cola = azar.lognormvariate(0, 0.9) * 0.3  # espera en el proveedor: casi siempre corta, a veces muy larga
        segundos += cola + nuevos / 8000 + salida / m.tokens_segundo + azar.uniform(0.1, 0.4)
        en_cache = contexto                       # el siguiente paso reutiliza todo lo anterior
        contexto += salida + 250                  # la respuesta y el resultado de la herramienta se suman al historial
    ultimo_uso[modelo] = llegada + segundos
    return Ejecucion(coste, segundos, suerte < m.acierto[dificil])


def simular(plan: Plan) -> list[Ejecucion]:
    azar, ahora, ultimo_uso, salida = random.Random(32), 0.0, {}, []
    for i in range(TAREAS):
        ahora += azar.expovariate(1 / 60)  # una tarea por minuto, de media
        salida.append(ejecutar(plan, i, ahora, ultimo_uso))
    return salida


def paralelo() -> None:
    """Dos lecturas independientes, una tras otra o a la vez: a la vez, solo cuenta la más lenta."""
    azar = random.Random(5)
    pares = [(azar.lognormvariate(-0.9, 0.6), azar.lognormvariate(-0.9, 0.6)) for _ in range(TAREAS)]
    for nombre, t in (("en serie", [a + b for a, b in pares]), ("a la vez", [max(p) for p in pares])):
        print(f"   {nombre}: p50 {percentil(t, 50):.2f} s, p95 {percentil(t, 95):.2f} s")


def main() -> None:
    base = Plan("grande, sin caché")
    planes = [base, replace(base, nombre="grande, con caché", cache=True),
              replace(base, nombre="grande, hora al principio", cache=True, prefijo_estable=False),
              Plan("pequeño, con caché", "pequeño", True), Plan("enrutado, con caché", "enrutado", True)]
    print("1. Coste por tarea, en € inventados")
    print(f"   {'plan':<26}{'ejecución':>10}{'resueltas':>11}{'modelo/res.':>13}{'total/res.':>12}")
    resultados = {p.nombre: simular(p) for p in planes}
    for nombre, es in resultados.items():
        gasto, resueltas = sum(e.coste for e in es), sum(e.resuelta for e in es)
        total = gasto + (TAREAS - resueltas) * COSTE_FALLO
        print(f"   {nombre:<26}{gasto / TAREAS:>10.4f}{resueltas / TAREAS:>11.1%}{gasto / resueltas:>13.4f}{total / resueltas:>12.3f}")
    g, e = resultados["grande, con caché"], resultados["enrutado, con caché"]
    ahorro = sum(x.coste for x in g) - sum(x.coste for x in e)
    fallos_de_mas = sum(x.resuelta for x in g) - sum(x.resuelta for x in e)
    print(f"   enrutar ahorra {ahorro:.2f} € de modelo y suma {fallos_de_mas} fallos: el gasto total baja si cada fallo cuesta menos de "
          f"{ahorro / fallos_de_mas:.2f} €")
    print("2. Latencia de la ejecución, en segundos simulados")
    print(f"   {'plan':<26}{'media':>8}{'p50':>8}{'p95':>8}{'p99':>8}")
    for nombre, es in resultados.items():
        t = [e.segundos for e in es]
        print(f"   {nombre:<26}{sum(t) / len(t):>8.2f}{percentil(t, 50):>8.2f}{percentil(t, 95):>8.2f}{percentil(t, 99):>8.2f}")
    print("3. Dos herramientas de lectura en el mismo paso")
    paralelo()


if __name__ == "__main__":
    main()
