"""Ficha de decisión: las mismas consultas resueltas con una llamada, con un flujo y con un agente.

El modelo es simulado. Los supuestos (fallo por decisión, segundos y precios) están a la vista para poder cambiarlos."""
import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta, Uso
from laboratorio.tienda import POLITICAS, Tienda

SEG_LLAMADA, SEG_TOKEN = 0.6, 0.02        # espera fija por llamada y por token generado
PRECIO_ENTRADA, PRECIO_SALIDA = 1.0, 4.0  # euros FICTICIOS por millón de tokens


@dataclass(frozen=True)
class Caso:
    tipo: str
    texto: str
    datos: tuple[Llamada, ...]  # lo que hay que consultar para responder bien


def pedido(codigo: str) -> Llamada:
    return Llamada("consultar_pedido", {"codigo": codigo})


def politica(tema: str) -> Llamada:
    return Llamada("buscar_politica", {"tema": tema})


CASOS = {c.tipo: c for c in (
    Caso("politica", "¿Cuánto tarda el envío?", (politica("envios"),)),
    Caso("estado", "¿Dónde está mi pedido A-1002?", (pedido("A-1002"),)),
    Caso("devolucion", "¿Puedo devolver el pedido A-1003?", (pedido("A-1003"), politica("devoluciones"))),
    Caso("mixta", "Devuelvo el A-1001 o uso la garantía, lo que convenga. ¿Y el A-1002 tuvo envío gratis?",
         (pedido("A-1001"), politica("devoluciones"), politica("garantia"), pedido("A-1002"), politica("envios"))),
)}
# El flujo solo conoce los caminos que alguien ha programado: no hay ninguno para «mixta».
RUTAS = {t: CASOS[t].datos for t in ("politica", "estado", "devolucion")}
RESPUESTA = Respuesta("Respuesta al cliente, redactada con los datos que se han consultado. " * 2)

Resultado = tuple[bool, int, Uso]  # acierto, llamadas al modelo y consumo
Falla = Callable[[], bool]         # se consulta en cada decisión del modelo: ¿sale mal?


def llamada_unica(caso: Caso, falla: Falla) -> Resultado:
    """Una llamada con todas las políticas en las instrucciones. No puede consultar pedidos."""
    mensajes: list[Mensaje] = [{"role": "system", "content": "Eres Nara. Políticas: " + " ".join(POLITICAS.values())},
                               {"role": "user", "content": caso.texto}]
    r = ModeloReglas(lambda _: RESPUESTA).responder(mensajes)
    sabe = all(d.nombre == "buscar_politica" for d in caso.datos)
    return sabe and not falla(), 1, r.uso


def flujo(caso: Caso, falla: Falla) -> Resultado:
    """Clasificar (modelo), consultar (código) y redactar (modelo)."""
    tipo = caso.tipo if caso.tipo in RUTAS else "politica"  # «mixta» no tiene ruta: cae en una que no le corresponde
    if falla():                                             # error al clasificar: acaba en otra ruta
        tipo = next(t for t in RUTAS if t != tipo)
    clasificar = ModeloReglas(lambda _: Respuesta(tipo)).responder(
        [{"role": "user", "content": f"Clasifica en {', '.join(RUTAS)}: {caso.texto}"}])
    herramientas = {h.nombre: h for h in Tienda().herramientas()}
    datos = [str(herramientas[d.nombre].ejecutar(d.argumentos)) for d in RUTAS[tipo]]
    redactar = ModeloReglas(lambda _: RESPUESTA).responder(
        [{"role": "system", "content": "Eres Nara. Responde solo con estos datos: " + " ".join(datos)},
         {"role": "user", "content": caso.texto}])
    acierto = RUTAS[tipo] == caso.datos and not falla()
    return acierto, 2, clasificar.uso + redactar.uso


def agente(caso: Caso, falla: Falla) -> Resultado:
    """El modelo decide cada paso. Su fallo simulado es responder antes de tener todos los datos."""
    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        hechos = sum(m["role"] == "tool" for m in mensajes)
        if hechos == len(caso.datos) or falla():
            return RESPUESTA
        return Respuesta(llamadas=(caso.datos[hechos],))
    r = Agente(ModeloReglas(regla), Tienda().herramientas()).ejecutar(caso.texto)
    return len(r.trayectoria) == len(caso.datos) and not falla(), r.pasos, r.uso


def medir(opcion: Callable[[Caso, Falla], Resultado], casos: Sequence[Caso], p_fallo: float) -> tuple[float, float, float]:
    """Devuelve acierto, segundos por consulta y euros ficticios por cada 1000 consultas."""
    azar = random.Random(11)
    resultados = [opcion(c, lambda: azar.random() < p_fallo) for c in casos]
    n = len(casos)
    segundos = sum(k * SEG_LLAMADA + u.salida * SEG_TOKEN for _, k, u in resultados) / n
    euros = sum(u.entrada * PRECIO_ENTRADA + u.salida * PRECIO_SALIDA for _, _, u in resultados) / 1e6 / n * 1000
    return sum(ok for ok, _, _ in resultados) / n, segundos, euros


def main() -> None:
    exigido, limite = 0.90, 5.0
    print(f"Criterio fijado antes de medir: acierto >= {exigido:.0%} y <= {limite:.0f} s; gana la opción más barata")
    habituales, variadas = (40, 45, 13, 2), (15, 25, 20, 40)
    for nombre, pesos, p_fallo in (("habituales", habituales, 0.03), ("variadas", variadas, 0.03), ("variadas", variadas, 0.01)):
        casos = random.Random(7).choices(list(CASOS.values()), pesos, k=2000)
        print(f"\nConsultas {nombre}: {', '.join(f'{t} {p} %' for t, p in zip(CASOS, pesos))}. Fallo por decisión: {p_fallo:.0%}")
        print(f"  {'opción':14}{'acierto':>8}{'segundos':>10}{'€/1000':>8}  cumple")
        validas = {}
        for opcion in (llamada_unica, flujo, agente):
            acierto, segundos, euros = medir(opcion, casos, p_fallo)
            cumple = acierto >= exigido and segundos <= limite
            if cumple:
                validas[opcion.__name__] = euros
            print(f"  {opcion.__name__:14}{acierto:>8.1%}{segundos:>10.2f}{euros:>8.2f}  {'sí' if cumple else 'no'}")
        print("  decisión:", min(validas, key=validas.__getitem__) if validas else "ninguna cumple")


if __name__ == "__main__":
    main()
