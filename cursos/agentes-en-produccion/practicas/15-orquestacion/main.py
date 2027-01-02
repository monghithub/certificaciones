"""Enrutado y orquestador frente a un solo agente, con el consumo de tokens de cada opción.

El modelo es simulado y no se equivoca: aquí se comparan consumo, espera y tamaño del contexto, no acierto."""
import json
from collections.abc import Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta, Uso
from laboratorio.tienda import Tienda

SEG_LLAMADA, SEG_TOKEN = 0.6, 0.02  # supuestos: espera fija por llamada y por token generado


@dataclass
class Medida:
    """Consumo de una o varias llamadas. `+` las encadena; `en_paralelo` las solapa."""
    llamadas: int = 0
    tokens: int = 0
    segundos: float = 0.0
    contexto: int = 0  # mayor entrada de una sola llamada

    def __add__(self, o: "Medida") -> "Medida":
        return Medida(self.llamadas + o.llamadas, self.tokens + o.tokens, self.segundos + o.segundos,
                      max(self.contexto, o.contexto))


def en_paralelo(ms: Sequence[Medida]) -> Medida:
    return Medida(sum(x.llamadas for x in ms), sum(x.tokens for x in ms), max(x.segundos for x in ms),
                  max(x.contexto for x in ms))


def medir(uso: Uso) -> Medida:
    return Medida(1, uso.entrada + uso.salida, SEG_LLAMADA + uso.salida * SEG_TOKEN, uso.entrada)


def una_llamada(instrucciones: str, entrada: str, salida: str) -> Medida:
    mensajes: list[Mensaje] = [{"role": "system", "content": instrucciones}, {"role": "user", "content": entrada}]
    return medir(ModeloReglas(lambda _: Respuesta(salida)).responder(mensajes).uso)


def agente(herramientas: Sequence[Herramienta], peticion: str, tandas: Sequence[Sequence[Llamada]], final: str,
           instrucciones: str = "Eres Nara, de Tienda Alameda.") -> Medida:
    """Agente del laboratorio. Cada tanda son las llamadas a herramientas que pide en un mismo paso."""
    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        paso = sum(x["role"] == "assistant" for x in mensajes)
        return Respuesta(llamadas=tuple(tandas[paso])) if paso < len(tandas) else Respuesta(final)
    total = Medida()

    def apuntar(suceso: str, datos: dict) -> None:
        nonlocal total
        if suceso == "modelo":
            total += medir(datos["uso"])
    Agente(ModeloReglas(regla), herramientas, instrucciones, max_pasos=40, max_tokens=10**6, al_ocurrir=apuntar).ejecutar(peticion)
    return total


# --- 1. Enrutado -------------------------------------------------------------------------------------------------------
# Cada texto se repite cuatro veces para simular unas instrucciones largas.
REGLAS = {"pedidos": "Trata consultas de pedidos. Di el estado y la fecha. No prometas plazos que no consten. " * 4,
          "politicas": "Trata dudas sobre normas de la tienda. Cita la política. No interpretes casos particulares. " * 4,
          "devoluciones": "Tramita devoluciones. Comprueba plazo e importe. Por encima de 200 €, avisa a una persona. " * 4}
NECESITA = {"pedidos": ("consultar_pedido",), "politicas": ("buscar_politica",),
            "devoluciones": ("consultar_pedido", "buscar_politica", "crear_devolucion")}
CONSULTAS = [("pedidos", "¿Dónde está el A-1002?", Llamada("consultar_pedido", {"codigo": "A-1002"})),
             ("politicas", "¿Cuánto dura la garantía?", Llamada("buscar_politica", {"tema": "garantia"})),
             ("devoluciones", "¿Puedo devolver el A-1001?", Llamada("consultar_pedido", {"codigo": "A-1001"}))]


def enrutado() -> None:
    todas = Tienda().herramientas()
    print(f"  {'consulta':14}{'generalista':>12}{'enrutado':>10}")
    for ruta, texto, llamada in CONSULTAS:
        general = agente(todas, texto, [[llamada]], "Respuesta breve.", " ".join(REGLAS.values()))
        clasificar = una_llamada(f"Clasifica la consulta en: {', '.join(REGLAS)}.", texto, ruta)
        suyas = [h for h in todas if h.nombre in NECESITA[ruta]]
        especial = clasificar + agente(suyas, texto, [[llamada]], "Respuesta breve.", REGLAS[ruta])
        print(f"  {ruta:14}{general.tokens:>12}{especial.tokens:>10}")


# --- 2. Un agente o un orquestador con trabajadores ----------------------------------------------------------------------
def comparar(pedidos: int, caracteres: int) -> None:
    """Revisa varios expedientes. `caracteres` es el tamaño de cada uno; la conclusión de cada revisión es corta."""
    leer = Herramienta("leer_expediente", "Devuelve el expediente completo de un pedido.",
                       {"codigo": {"type": "string", "description": "Código A-NNNN"}},
                       lambda codigo: codigo + "·" * caracteres)
    codigos = [f"A-{2001 + i}" for i in range(pedidos)]
    tarea = "Revisa estos expedientes y di cuáles admiten devolución: " + ", ".join(codigos)
    conclusion = "admite devolución: sí; motivo: entregado dentro de plazo y sin incidencias abiertas"
    informe = "; ".join(f"{c}: sí" for c in codigos)
    lecturas = [Llamada("leer_expediente", {"codigo": c}) for c in codigos]

    en_serie = agente([leer], tarea, [[x] for x in lecturas], informe)
    en_bloque = agente([leer], tarea, [lecturas], informe)
    encargos = json.dumps([{"objetivo": "¿admite devolución?", "expediente": c, "formato": "sí/no y motivo"} for c in codigos],
                          ensure_ascii=False)
    repartir = una_llamada("Divide la tarea en encargos independientes.", tarea, encargos)
    trabajo = en_paralelo([agente([leer], f"¿Admite devolución {c}? Responde sí/no y motivo.", [[x]], conclusion)
                           for c, x in zip(codigos, lecturas)])
    juntar = una_llamada("Redacta el informe final.", tarea + " ".join(f"{c}: {conclusion}" for c in codigos), informe)

    print(f"  {pedidos} expedientes de unos {caracteres // 4} tokens")
    for nombre, x in (("un agente, de uno en uno", en_serie), ("un agente, todo en un paso", en_bloque),
                      ("orquestador", repartir + trabajo + juntar)):
        print(f"    {nombre:28}{x.llamadas:>4} llamadas{x.tokens:>8} tokens{x.segundos:>7.1f} s  contexto máximo {x.contexto}")


def main() -> None:
    print("1. Tokens por consulta: un agente con todas las reglas o un clasificador y un especialista")
    enrutado()
    print("2. Un solo agente frente a orquestador y trabajadores")
    for pedidos, caracteres in ((2, 400), (10, 400), (10, 8000)):
        comparar(pedidos, caracteres)


if __name__ == "__main__":
    main()
