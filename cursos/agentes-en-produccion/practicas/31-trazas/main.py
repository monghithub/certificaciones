"""Trazador mínimo conectado al agente: árbol de spans, atributos de OpenTelemetry, datos personales y muestreo."""
import hashlib
import hmac
import random
import re
from collections.abc import Callable
from dataclasses import dataclass, field, replace
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, ModeloReglas, Respuesta
from laboratorio.tienda import Tienda

CLAVE = b"solo-para-el-laboratorio"  # en producción, un secreto guardado fuera del código y que se renueva
PATRONES = ((re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]*\w"), "[correo]"), (re.compile(r"\b[679]\d{2}[ ]?\d{3}[ ]?\d{3}\b"), "[teléfono]"))


def ocultar(valor: Any) -> Any:
    """Tapa correos y teléfonos, y cambia el cliente por un seudónimo estable: permite agrupar sin saber quién es."""
    if isinstance(valor, dict):
        return {k: "cli-" + hmac.new(CLAVE, str(v).encode(), hashlib.sha256).hexdigest()[:8] if k == "cliente" else ocultar(v)
                for k, v in valor.items()}
    if isinstance(valor, str):
        for patron, marca in PATRONES:
            valor = patron.sub(marca, valor)
    return valor


@dataclass
class Span:
    nombre: str
    tipo: str  # "INTERNAL" o "CLIENT", como en OpenTelemetry
    inicio: int
    fin: int
    atributos: dict[str, Any]
    hijos: list["Span"] = field(default_factory=list)


class Trazador:
    """Convierte los sucesos del agente en spans. El agente avisa al terminar cada paso y los pasos van en serie,
    así que cada span empieza donde acabó el anterior. Con pasos en paralelo habría que avisar también al empezar."""

    def __init__(self, reloj: Callable[[], int], conversacion: str, contenido: bool = False) -> None:
        self._reloj, self._marca, self._contenido = reloj, reloj(), contenido
        self._conversacion, self._agente = {"gen_ai.conversation.id": conversacion}, {"gen_ai.agent.name": "Nara"}
        self.raiz = Span("invoke_agent Nara", "INTERNAL", self._marca, self._marca, {
            "gen_ai.operation.name": "invoke_agent", "gen_ai.agent.invocation.root": True, **self._agente, **self._conversacion,
            "gen_ai.usage.input_tokens": 0, "gen_ai.usage.output_tokens": 0})

    def al_ocurrir(self, suceso: str, d: dict[str, Any]) -> None:
        if suceso == "modelo":
            at = {"gen_ai.operation.name": "chat", "gen_ai.provider.name": "simulado", "gen_ai.request.model": d["modelo"],
                  "gen_ai.usage.input_tokens": d["uso"].entrada, "gen_ai.usage.output_tokens": d["uso"].salida}
            for k in ("gen_ai.usage.input_tokens", "gen_ai.usage.output_tokens"):
                self.raiz.atributos[k] += at[k]
            nombre, tipo = f"chat {d['modelo']}", "CLIENT"
        else:
            at = {"gen_ai.operation.name": "execute_tool", "gen_ai.tool.name": d["nombre"], "gen_ai.tool.type": "function",
                  **self._agente}  # la convención no incluye el nombre del agente en los spans chat
            if "error" in d["salida"]:
                at["error.type"] = "_OTHER"  # la herramienta devuelve un texto, no un código de error
            if self._contenido:              # los argumentos y el resultado solo se graban si alguien lo activa
                at["gen_ai.tool.call.arguments"] = ocultar(d["argumentos"])
                at["gen_ai.tool.call.result"] = {"value": ocultar(d["salida"])}
            nombre, tipo = f"execute_tool {d['nombre']}", "INTERNAL"
        ahora = self._reloj()
        self.raiz.hijos.append(Span(nombre, tipo, self._marca, ahora, at | self._conversacion))
        self._marca = self.raiz.fin = ahora


def pintar(s: Span, ver: tuple[str, ...], origen: int, nivel: int = 0) -> None:
    print(f"{'  ' * nivel}{s.nombre} [{s.tipo}] +{s.inicio - origen} ms, dura {s.fin - s.inicio} ms")
    for k in ver:
        if k in s.atributos:
            print(f"{'  ' * nivel}    {k} = {s.atributos[k]}")
    for h in s.hijos:
        pintar(h, ver, origen, nivel + 1)


def ejecutar(contenido: bool) -> Span:
    ahora = 0

    def tarda(ms: int, f: Callable[..., Any]) -> Callable[..., Any]:
        def g(*a: Any, **k: Any) -> Any:  # reloj simulado: la duración la ponemos nosotros
            nonlocal ahora
            ahora += ms
            return f(*a, **k)
        return g

    guion = iter([Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "1001"}),)),
                  Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1001"}),)),
                  Respuesta(llamadas=(Llamada("crear_devolucion", {
                      "codigo": "A-1001", "motivo": "Llegó rota. Escríbeme a ana@example.com o al 600 123 456"}),)),
                  Respuesta("Devolución creada.")])
    hs: list[Herramienta] = [replace(h, funcion=tarda(40, h.funcion)) for h in Tienda().herramientas()]
    t = Trazador(lambda: ahora, "conv-17", contenido)
    Agente(ModeloReglas(tarda(900, lambda _: next(guion))), hs, al_ocurrir=t.al_ocurrir).ejecutar("Quiero devolver la lámpara")
    return t.raiz


def muestrear() -> None:
    """Compara decidir al empezar (head) con decidir al terminar (tail) sobre 2000 trazas inventadas."""
    azar = random.Random(31)
    trazas = [(azar.getrandbits(128), azar.random() < 0.02, azar.lognormvariate(1.0, 0.6)) for _ in range(2000)]
    azar_id = [int(hashlib.sha256(str(i).encode()).hexdigest(), 16) % 100 < 5 for i, _, _ in trazas]  # 5 % según el id
    utiles = [error or segundos > 10 for _, error, segundos in trazas]
    print(f"   trazas: {len(trazas)}; con error o de más de 10 s: {sum(utiles)}")
    for nombre, guarda in (("head 5 %", azar_id), ("tail: errores, lentas y 5 %", [a or u for a, u in zip(azar_id, utiles)])):
        print(f"   {nombre}: guarda {sum(guarda)}, de ellas {sum(g and u for g, u in zip(guarda, utiles))} con error o lentas")


def main() -> None:
    print("1. Por defecto, sin contenido")
    raiz = ejecutar(contenido=False)
    pintar(raiz, ("gen_ai.usage.input_tokens", "gen_ai.usage.output_tokens", "error.type"), raiz.inicio)
    chats = [h.atributos["gen_ai.usage.input_tokens"] for h in raiz.hijos if h.atributos["gen_ai.operation.name"] == "chat"]
    print(f"   suma de los spans chat: {sum(chats)}; suma de todos los spans: "
          f"{sum(chats) + raiz.atributos['gen_ai.usage.input_tokens']} (cuenta doble)")
    print("2. Con el contenido activado y los datos personales ocultos")
    for h in ejecutar(contenido=True).hijos:
        if h.nombre.startswith("execute_tool"):
            pintar(h, ("gen_ai.tool.call.arguments", "gen_ai.tool.call.result"), 0)
    print("3. Muestreo")
    muestrear()


if __name__ == "__main__":
    main()
