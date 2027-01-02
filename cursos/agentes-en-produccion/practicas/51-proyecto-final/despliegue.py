"""Manifiesto de versión y canario con reversión automática."""
import hashlib
import json
from typing import Any

from evaluacion import CASOS, evaluar
from laboratorio.agente import INSTRUCCIONES
from laboratorio.tienda import Tienda
from nara import MAX_PASOS, MAX_TOKENS


def manifiesto(modelo: str) -> dict[str, Any]:
    """Todo lo que cambia el comportamiento, junto. La versión es la huella del conjunto."""
    partes = {"modelo": modelo, "instrucciones": INSTRUCCIONES, "max_pasos": MAX_PASOS, "max_tokens": MAX_TOKENS,
              "herramientas": [h.esquema() for h in Tienda().herramientas()]}
    return {"modelo": modelo, "version": hashlib.sha256(json.dumps(partes, sort_keys=True).encode()).hexdigest()[:8]}


def en_canario(usuario: str, porcentaje: int) -> bool:
    """Reparto estable: el mismo usuario ve la misma versión durante todo el despliegue."""
    return int(hashlib.sha256(usuario.encode()).hexdigest(), 16) % 100 < porcentaje


def canario(actual: str, candidata: str, peticiones: int = 2_000, porcentaje: int = 10, minimo: int = 50,
            margen: float = 0.05) -> None:
    """Revierte si la candidata falla más que la actual en más de `margen`, con al menos `minimo` peticiones en cada una."""
    total, fallos = {actual: 0, candidata: 0}, {actual: 0, candidata: 0}
    for i in range(peticiones):
        version = candidata if en_canario(f"usuario-{i}", porcentaje) else actual
        total[version] += 1
        fallos[version] += bool(evaluar(version, CASOS[i % len(CASOS)]))
        if min(total.values()) >= minimo:
            tasas = {v: fallos[v] / total[v] for v in total}
            if tasas[candidata] - tasas[actual] > margen:
                print(f"{candidata}: REVERTIDA tras {i + 1} peticiones; {total[candidata]} en canario, "
                      f"{tasas[candidata]:.0%} de fallos frente a {tasas[actual]:.0%}")
                return
    if min(total.values()) < minimo:  # sin datos no se decide: no haber visto fallos no es haber acertado
        print(f"{candidata}: no se amplía; faltan datos ({total[candidata]} peticiones en canario, "
              f"{total[actual]} en la actual)")
        return
    print(f"{candidata}: se puede ampliar; {total[candidata]} peticiones en canario, {fallos[candidata]} fallos")


def informe() -> None:
    print("== 3. Versión y canario")
    for modelo in ("nara-1", "nara-2"):
        print(f"manifiesto: {manifiesto(modelo)}")
    canario("nara-1", "nara-2")
