"""Versión con huella, prueba en sombra y canario con reversión automática. Modelos y cifras simulados."""
import hashlib
import json
import math
import random
from collections import Counter
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace
from statistics import NormalDist, median

from laboratorio.agente import INSTRUCCIONES, Agente
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta
from laboratorio.tienda import LIMITE_SIN_APROBACION, PEDIDOS, Tienda


ESCALONES = (5, 25, 50)  # % del tráfico que recibe la versión nueva antes de pasar al 100 %
FALLO_ESTABLE = 0.04


@dataclass(frozen=True)
class Version:
    """Todo lo que cambia el comportamiento va junto: si cambia una pieza, cambia la huella."""
    instrucciones: str
    modelo: str
    herramientas: tuple[str, ...]
    temperatura: float = 0.0
    max_pasos: int = 6

    @property
    def huella(self) -> str:
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]


ESTABLE = Version(INSTRUCCIONES, "modelo-2026-10-01", tuple(json.dumps(h.esquema(), sort_keys=True) for h in Tienda().herramientas()))
CANDIDATAS = {"B": replace(ESTABLE, instrucciones=INSTRUCCIONES + " Resuelve la devolución sin pedir ayuda."),
              "C": replace(ESTABLE, modelo="modelo-2026-12-15")}


def agente(v: Version, tienda: Tienda, sombra: bool) -> Agente:
    """Simula el efecto de la versión: con las instrucciones de B, el agente deja de mirar el importe."""
    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        codigo, ultimo = mensajes[1]["content"].split()[-1], mensajes[-1]
        if ultimo["role"] == "user":
            return Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": codigo}),))
        if ultimo["tool_name"] == "crear_devolucion":
            return Respuesta("No se puede devolver." if "error" in json.loads(ultimo["content"]) else "Devolución tramitada.")
        if json.loads(ultimo["content"])["resultado"]["importe"] > LIMITE_SIN_APROBACION and "sin pedir ayuda" not in v.instrucciones:
            return Respuesta("Lo revisará una persona del equipo.")
        return Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo, "motivo": "petición del cliente"}),))

    hs = tienda.herramientas()
    if sombra:  # en sombra, las lecturas son reales y las escrituras solo se anotan
        hs = [replace(h, funcion=lambda **_: {"simulado": True}) if h.efecto == "escritura" else h for h in hs]
    return Agente(ModeloReglas(regla, v.modelo), hs, v.instrucciones, v.max_pasos)


def sombra(nombre: str, v: Version) -> None:
    """La estable responde al cliente; la candidata recibe una copia y su respuesta se descarta."""
    tienda, distintas = Tienda(), []
    for codigo in PEDIDOS:
        p = f"Quiero devolver el pedido {codigo}"
        candidata = agente(v, tienda, sombra=True).ejecutar(p)  # primero la sombra: no ve lo que escribe la estable
        estable = agente(ESTABLE, tienda, sombra=False).ejecutar(p)
        if candidata.trayectoria != estable.trayectoria:
            distintas.append(codigo)
    print(f"   {nombre} ({v.huella}): trayectoria distinta en {distintas or 'ninguna'}; devoluciones reales: {len(tienda.devoluciones)}")


def en_canario(conversacion: int, porcentaje: int) -> bool:
    """Reparto por huella de la conversación: el mismo cliente no salta de una versión a otra a mitad de la charla."""
    return int(hashlib.sha256(f"despliegue-34/{conversacion}".encode()).hexdigest(), 16) % 100 < porcentaje


def cota_inferior(a: int, n_a: int, b: int, n_b: int, z: float = NormalDist().inv_cdf(0.99)) -> float:
    """Cota inferior (99 %, una cola) de cuánto empeora la tasa de fallo del canario (a) respecto al control (b)."""
    pa, pb = a / n_a, b / n_b
    return pa - pb - z * math.sqrt(pa * (1 - pa) / n_a + pb * (1 - pb) / n_b)


def canario(fallo_real: float, azar: random.Random, margen: float = 0.01) -> tuple[int | None, int]:
    """Amplía por escalones y revierte si el empeoramiento demostrado pasa del margen. Devuelve (escalón en que revierte,
    conversaciones atendidas por la versión nueva hasta entonces)."""
    expuestas = 0
    for porcentaje in ESCALONES:
        n_c = n_b = fallos_c = fallos_b = 0
        for _ in range(8):  # ocho revisiones por escalón, una cada 500 conversaciones
            nuevas = 500 * porcentaje // 100
            n_c, n_b, expuestas = n_c + nuevas, n_b + 500 - nuevas, expuestas + nuevas
            fallos_c += azar.binomialvariate(nuevas, fallo_real)
            fallos_b += azar.binomialvariate(500 - nuevas, FALLO_ESTABLE)
            if n_c >= 100 and cota_inferior(fallos_c, n_c, fallos_b, n_b) > margen:
                return porcentaje, expuestas
    return None, expuestas


def main() -> None:
    print(f"1. Versión estable {ESTABLE.huella}")
    print("2. Sombra")
    for nombre, v in CANDIDATAS.items():
        sombra(nombre, v)
    print("3. Reparto por conversación")
    grupos = {p: {i for i in range(4000) if en_canario(i, p)} for p in ESCALONES}
    print("  ", ", ".join(f"{p} %: {len(g)} de 4000" for p, g in grupos.items()))
    print(f"   quien entra en el 5 % sigue en el 25 %: {'sí' if grupos[5] <= grupos[25] else 'no'}")
    print("4. Canario: 1000 despliegues simulados por fila; la estable falla el 4 %")
    azar = random.Random(34)
    for fallo in (0.04, 0.06, 0.08, 0.12):
        pruebas = [canario(fallo, azar) for _ in range(1000)]
        donde = Counter(p for p, _ in pruebas)
        print(f"   candidata que falla el {fallo:.0%}: revierte {1 - donde[None] / 1000:.1%} "
              f"(al 5 %: {donde[5]}, al 25 %: {donde[25]}, al 50 %: {donde[50]}); "
              f"mediana de conversaciones expuestas: {median(e for _, e in pruebas):.0f}")


if __name__ == "__main__":
    main()
