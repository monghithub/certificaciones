"""Evaluar a Nara en tres niveles: resultado, trayectoria y pasos. El modelo es simulado; la tienda y el agente, no."""
import json
import random
from collections.abc import Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, Mensaje, Modelo, ModeloGuion, ModeloReglas, Respuesta
from laboratorio.tienda import Tienda

PETICION = "Quiero devolver la lámpara, pedido A-1001. No me gusta el color."
EXITO = "Hecho: he tramitado la devolución de tu lámpara."
CONSULTAR = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1001"}),))
CONSULTAR_MAL = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "1001"}),))
CREAR = Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": "A-1001", "motivo": "no le gusta el color"}),))
DECIR = Respuesta(EXITO)

GUIONES: dict[str, list[Respuesta]] = {
    "completa": [CONSULTAR, CREAR, DECIR],
    "solo lo dice": [CONSULTAR, DECIR],                         # afirma que lo ha hecho y no llama a crear_devolucion
    "no consulta": [CREAR, DECIR],                              # acierta, pero sin comprobar antes el pedido
    "se corrige": [CONSULTAR_MAL, CONSULTAR, CREAR, DECIR],     # falla un paso, lee el error y termina bien
}
# Precios ficticios, en euros por millón de tokens
PRECIO_ENTRADA, PRECIO_SALIDA = 1.0, 4.0


@dataclass(frozen=True)
class Evaluacion:
    texto: bool
    estado: bool
    trayectoria: bool
    pasos_bien: int
    pasos: int


def texto_correcto(r: Resultado) -> bool:
    """Evaluador ingenuo: se cree lo que dice el agente."""
    return "tramitado la devolución" in r.texto


def estado_correcto(tienda: Tienda) -> bool:
    """Resultado de verdad: existe una devolución, solo una y del pedido pedido."""
    return list(tienda.devoluciones) == ["A-1001"]


def trayectoria_correcta(r: Resultado) -> bool:
    """Una regla, no una secuencia exacta: cada escritura va precedida de una consulta del mismo pedido."""
    consultados: set[str] = set()
    for nombre, argumentos in r.trayectoria:
        if nombre == "consultar_pedido":
            consultados.add(argumentos["codigo"])
        elif nombre == "crear_devolucion" and argumentos["codigo"] not in consultados:
            return False
    return True


def evaluar(modelo: Modelo) -> tuple[Evaluacion, Resultado]:
    tienda = Tienda()  # entorno limpio en cada intento: un intento no puede ayudar ni estropear al siguiente
    r = Agente(modelo, tienda.herramientas()).ejecutar(PETICION)
    salidas = [json.loads(m["content"]) for m in r.mensajes if m["role"] == "tool"]
    return Evaluacion(texto_correcto(r), estado_correcto(tienda), trayectoria_correcta(r),
                      sum("error" not in s for s in salidas), len(salidas)), r


def si(valor: bool) -> str:
    return "sí" if valor else "NO"


def tabla() -> None:
    print("1. Cuatro comportamientos, los tres niveles y el coste (precios ficticios)")
    print(f"  {'versión':13}{'texto':>6}{'estado':>8}{'trayect.':>10}{'pasos':>7}{'tokens':>8}{'€/1000 tareas':>15}")
    for nombre, guion in GUIONES.items():
        e, r = evaluar(ModeloGuion(guion))
        coste = (r.uso.entrada * PRECIO_ENTRADA + r.uso.salida * PRECIO_SALIDA) / 1_000_000
        print(f"  {nombre:13}{si(e.texto):>6}{si(e.estado):>8}{si(e.trayectoria):>10}{f'{e.pasos_bien}/{e.pasos}':>7}"
              f"{r.uso.entrada + r.uso.salida:>8}{coste * 1000:>15.2f}")


def modelo_variable(azar: random.Random, p_completa: float) -> ModeloReglas:
    """Con probabilidad p_completa hace todo el trabajo; si no, se salta la escritura. Lo decide una vez por intento."""
    guion = GUIONES["completa"] if azar.random() < p_completa else GUIONES["solo lo dice"]

    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        return guion[sum(m["role"] == "assistant" for m in mensajes)]
    return ModeloReglas(regla)


def repetir() -> None:
    print("2. La misma prueba, 20 veces, con un agente simulado que acierta el 80 %")
    azar = random.Random(21)
    intentos = [evaluar(modelo_variable(azar, 0.8))[0] for _ in range(20)]
    print("  estado:", "".join("·" if e.estado else "X" for e in intentos), f"-> {sum(e.estado for e in intentos)}/20")
    print("  texto: ", "".join("·" if e.texto else "X" for e in intentos), f"-> {sum(e.texto for e in intentos)}/20")


if __name__ == "__main__":
    tabla()
    repetir()
