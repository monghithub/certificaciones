"""Una herramienta mal diseñada, su rediseño y una escritura que se puede reintentar sin duplicar el efecto."""
import json
import re
from collections.abc import Sequence
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import ErrorHerramienta, Herramienta
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta, contar_tokens
from laboratorio.tienda import Tienda

tienda = Tienda()


# --- 1. Lectura: antes y después -------------------------------------------------------------------------------------
def pedidos(q: str) -> dict[str, Any]:
    """Versión mala: devuelve la fila interna entera y, si falla, un código que no explica nada."""
    if q not in tienda.pedidos:
        raise ErrorHerramienta("ERR_40417")
    interno = {"uuid": "6f1d0c52-8a7e-4b1f-9a55-0d5b7c1e2f34", "tenant": "ALM-ES", "rev": 17, "etag": "W/\"a81f\"",
               "created_at": "2026-12-20T10:31:07.120Z", "updated_at": "2026-12-28T08:02:44.907Z", "wh_id": 4, "flags": [0, 3]}
    return {**interno, **tienda.pedidos[q], "historial": [{"estado": e, "wh_id": 4, "op": 900 + i} for i, e in
            enumerate(("creado", "pagado", "preparado", "enviado", "entregado"))]}


def consultar_pedido(codigo: str) -> dict[str, Any]:
    """Versión buena: solo lo que sirve para decidir el paso siguiente."""
    p = tienda.consultar_pedido(codigo)  # su error dice el formato esperado
    return {c: p[c] for c in ("codigo", "articulo", "importe", "estado", "dias_desde_entrega")}


MALA = Herramienta("pedidos", "Pedidos.", {"q": {"type": "string"}}, pedidos)
BUENA = Herramienta("consultar_pedido", "Devuelve estado, importe y días desde la entrega de UN pedido. No sirve para buscar "
                    "por cliente ni por artículo.",
                    {"codigo": {"type": "string", "description": "Código A-NNNN, por ejemplo A-1001"}}, consultar_pedido)


def cliente_simulado(mensajes: Sequence[Mensaje], h: Herramienta) -> Respuesta:
    """Empieza con el código tal como lo escribió el cliente. Solo se corrige si el error le dice el formato."""
    parametro = next(iter(h.parametros))
    if mensajes[-1]["role"] != "tool":
        return Respuesta(llamadas=(Llamada(h.nombre, {parametro: "1001"}),))
    salida = json.loads(mensajes[-1]["content"])
    if "resultado" in salida:
        return Respuesta("Tu lámpara se entregó hace 5 días.")
    if re.search(r"A-NNNN", salida["error"]):
        return Respuesta(llamadas=(Llamada(h.nombre, {parametro: "A-1001"}),))
    return Respuesta("Ahora mismo no puedo consultar tu pedido.")


# --- 2. Escritura: el efecto ocurre, pero la respuesta se pierde -------------------------------------------------------
class Vales:
    """Emite vales de compensación. Dos vales iguales pueden ser legítimos: no se pueden distinguir por sus datos."""

    def __init__(self) -> None:
        self.emitidos: list[dict[str, Any]] = []
        self.por_clave: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}  # clave -> (petición, resultado)

    def emitir(self, cliente: str, importe: float, clave: str | None = None) -> dict[str, Any]:
        peticion = {"cliente": cliente, "importe": importe}
        if clave in self.por_clave:
            original, resultado = self.por_clave[clave]
            if original != peticion:
                raise ErrorHerramienta(f"la clave «{clave}» ya se usó con otros datos; usa una nueva para otro vale")
            return resultado                                   # repetición: mismo resultado, sin efecto nuevo
        if not 0 < importe <= 20:                              # regla de negocio: se comprueba en el código
            raise ErrorHerramienta("el importe debe ser mayor que 0 y como máximo 20 €; por encima, pásalo a una persona")
        vale = {"id": f"VALE-{len(self.emitidos) + 1:03d}", **peticion}
        self.emitidos.append(vale)
        if clave:
            self.por_clave[clave] = (peticion, vale)           # en una base de datos, en la misma transacción que el vale
        return vale


def con_reintento(vales: Vales, clave: str | None) -> None:
    """Simula una red que pierde la primera respuesta DESPUÉS de que el servidor haya emitido el vale."""
    for intento in (1, 2):
        vale = vales.emitir("ana", 10.0, clave)
        if intento == 1:
            print("    intento 1: tiempo agotado, sin respuesta")
            continue
        print(f"    intento 2: {vale['id']}")


def main() -> None:
    print("1. La misma pregunta con las dos versiones de la herramienta")
    for h in (MALA, BUENA):
        r = Agente(ModeloReglas(lambda m, h=h: cliente_simulado(m, h)), [h]).ejecutar("¿Ha llegado mi pedido 1001?")
        print(f"  {h.nombre}: {len(r.trayectoria)} llamada(s) -> {r.texto}")
    for h in (MALA, BUENA):
        definicion, resultado = (contar_tokens(json.dumps(x, ensure_ascii=False))
                                 for x in (h.esquema(), h.funcion("A-1001")))
        print(f"  {h.nombre}: definición {definicion} tokens, resultado {resultado} tokens")

    print("2. Reintento de una escritura cuya respuesta se ha perdido")
    for titulo, clave in (("sin clave", None), ("con clave de idempotencia", "conv-88/vale-1")):
        vales = Vales()
        print(f"  {titulo}")
        con_reintento(vales, clave)
        print(f"    vales emitidos: {len(vales.emitidos)}, importe total: {sum(v['importe'] for v in vales.emitidos):.2f} €")

    print("3. Lo que rechaza la herramienta")
    for argumentos in ({"cliente": "ana", "importe": 15.0, "clave": "conv-88/vale-1"},
                       {"cliente": "ana", "importe": 500.0, "clave": "conv-88/vale-2"}):
        try:
            vales.emitir(**argumentos)
        except ErrorHerramienta as e:
            print(f"  {argumentos['importe']:.2f} €: {e}")


if __name__ == "__main__":
    main()
