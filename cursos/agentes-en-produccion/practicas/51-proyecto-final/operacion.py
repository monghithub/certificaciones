"""Instrumentación y ensayo de fallos de Nara, con un reloj simulado."""
import random
from collections.abc import Callable
from dataclasses import replace
from typing import Any

from laboratorio.herramientas import ErrorHerramienta, Herramienta
from laboratorio.tienda import Tienda
from nara import Control, Parada, crear_nara, huella


class Reloj:
    def __init__(self) -> None:
        self.ahora = 0.0

    def esperar(self, segundos: float) -> None:
        self.ahora += segundos


def con_reintentos(h: Herramienta, reloj: Reloj, azar: random.Random, intentos: int = 3) -> Herramienta:
    """Reintenta solo los fallos pasajeros. Los errores previstos llegan al modelo sin repetir la llamada."""
    def funcion(**argumentos: Any) -> Any:
        for intento in range(1, intentos + 1):
            try:
                return h.funcion(**argumentos)
            except TimeoutError:
                if intento == intentos:
                    raise ErrorHerramienta("el servicio no responde; inténtalo más tarde") from None
                reloj.esperar(azar.uniform(0, 2 ** (intento - 1)))  # espera exponencial con variación completa
    return replace(h, funcion=funcion)


def que_falle(funcion: Callable[..., Any], veces: int) -> Callable[..., Any]:
    """Simula un servicio que no responde las primeras `veces`."""
    pendientes = [veces]

    def envoltura(**argumentos: Any) -> Any:
        if pendientes[0] > 0:
            pendientes[0] -= 1
            raise TimeoutError
        return funcion(**argumentos)
    return envoltura


def ensayo(titulo: str, peticion: str, usuario: str, fallos: int = 0, parada: bool = False, aprobada: bool = False) -> None:
    tienda, reloj = Tienda(), Reloj()
    control = Control(tienda, usuario, parada=parada)
    if aprobada:  # una persona ha visto y aprobado esta acción exacta
        control.aprobadas.add(huella("crear_devolucion", {"codigo": "A-1004", "motivo": "petición del cliente"}, 310.0))
    herramientas = [con_reintentos(replace(h, funcion=que_falle(h.funcion, fallos)) if h.nombre == "consultar_pedido" else h,
                                   reloj, random.Random(7)) for h in tienda.herramientas()]
    spans: list[str] = []

    def trazar(suceso: str, d: dict[str, Any]) -> None:
        spans.append(f"chat {d['modelo']} ({d['uso'].entrada}+{d['uso'].salida} tokens)" if suceso == "modelo" else
                     f"execute_tool {d['nombre']} ({'error' if 'error' in d['salida'] else 'ok'})")
    try:
        texto = crear_nara("nara-1", control, herramientas, al_ocurrir=trazar).ejecutar(peticion).texto
    except Parada:  # responde la aplicación; al modelo no se le vuelve a preguntar
        texto = "Ahora no puedo ayudarte. Te atenderá una persona del equipo."
    print(f"{titulo}: {texto}")
    print(f"  devoluciones: {len(tienda.devoluciones)} · espera por reintentos: {reloj.ahora:.2f} s")
    for s in spans:
        print(f"  · {s}")


def informe() -> None:
    print("== 2. Ensayo de fallos")
    ensayo("Dos cortes", "Quiero devolver el pedido A-1001", "ana", fallos=2)
    ensayo("Caída", "Quiero devolver el pedido A-1001", "ana", fallos=9)
    ensayo("Pedido ajeno", "Quiero devolver el pedido A-1001", "luis")
    ensayo("Aprobada", "Quiero devolver el pedido A-1004", "marta", aprobada=True)
    ensayo("Parada", "Quiero devolver el pedido A-1001", "ana", parada=True)
