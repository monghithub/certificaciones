"""Muestra de producción, desviación, grupos de fallos y caso de evaluación nuevo. El tráfico y el modelo son simulados."""
import json
import random
import re
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass, replace

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta
from laboratorio.tienda import PEDIDOS, POLITICAS, Tienda

CODIGO = re.compile(r"A-?\d{4}")


@dataclass(frozen=True, eq=False)  # dos conversaciones con el mismo texto son distintas
class Conversacion:
    dia: int
    peticion: str
    resultado: Resultado
    queja: bool


def regla(azar: random.Random):
    def decidir(mensajes: Sequence[Mensaje]) -> Respuesta:
        ultimo = mensajes[-1]
        if ultimo["role"] == "user":
            if azar.random() < 0.03:  # de vez en cuando responde sin mirar: el fallo de fondo
                return Respuesta("Todo va bien con tu pedido.")
            codigo = CODIGO.search(ultimo["content"])
            return Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": codigo[0]}) if codigo
                                       else Llamada("buscar_politica", {"tema": "envios"}),))
        d = json.loads(ultimo["content"])
        if "error" in d:
            return Respuesta("No encuentro ese pedido.")
        return Respuesta(d["resultado"] if isinstance(d["resultado"], str) else f"Tu pedido está {d['resultado']['estado']}.")
    return decidir


def atender(peticion: str, azar: random.Random, corregido: bool = False) -> Resultado:
    tienda = Tienda()
    hs = tienda.herramientas()
    if corregido:  # la herramienta acepta el código con o sin guion
        hs[0] = replace(hs[0], funcion=lambda codigo: tienda.consultar_pedido(re.sub(r"^A-?", "A-", codigo)))
    return Agente(ModeloReglas(regla(azar)), hs).ejecutar(peticion)


def acierta(peticion: str, r: Resultado) -> bool:
    """Evaluador determinista: la respuesta contiene el dato verdadero, sacado de la tienda y no del agente."""
    codigo = CODIGO.search(peticion)
    return (PEDIDOS[re.sub(r"^A-?", "A-", codigo[0])]["estado"] if codigo else POLITICAS["envios"]) in r.texto


def forma(peticion: str) -> str:
    c = CODIGO.search(peticion)
    return "sin código" if not c else "con guion en el código" if "-" in c[0] else "con código sin guion"


def distancia(a: Sequence[str], b: Sequence[str]) -> float:
    """Distancia de variación total entre dos repartos: 0 si son iguales, 1 si no comparten nada."""
    ca, cb = Counter(a), Counter(b)
    return sum(abs(ca[k] / len(a) - cb[k] / len(b)) for k in ca | cb) / 2


def trafico(azar: random.Random) -> list[Conversacion]:
    """Diez días. Desde el séptimo, el formulario de la web escribe los códigos sin guion en parte de los mensajes."""
    salida = []
    for dia in range(1, 11):
        for _ in range(500):
            codigo = azar.choice(list(PEDIDOS))
            if dia >= 7 and azar.random() < 0.3:
                codigo = codigo.replace("-", "")
            p = "¿Cuánto cuesta el envío?" if azar.random() < 0.4 else f"¿Cómo va mi pedido {codigo}? Soy ana@example.com"
            r = atender(p, azar)
            salida.append(Conversacion(dia, p, r, queja=azar.random() < (0.02 if acierta(p, r) else 0.25)))
    return salida


def main() -> None:
    azar = random.Random(35)
    todas = trafico(azar)
    muestra = [c for c in todas if azar.random() < 0.2]  # al azar: sirve para estimar la tasa de fallo
    referencia = [forma(c.peticion) for c in muestra if c.dia <= 5]
    sorteos = sorted(distancia(azar.choices(referencia, k=100), referencia) for _ in range(1000))
    limite = sorteos[989]  # lo que se separa por puro azar una muestra de 100, salvo 1 vez de cada 100
    print(f"1. Muestra diaria del 20 %; referencia, días 1 a 5; límite de desviación {limite:.3f}")
    for dia in range(5, 11):
        hoy = [c for c in muestra if c.dia == dia]
        d = distancia([forma(c.peticion) for c in hoy], referencia)
        fallos = sum(not acierta(c.peticion, c.resultado) for c in hoy)
        print(f"   día {dia}: n={len(hoy)}, fallos {fallos / len(hoy):.1%}, desviación {d:.3f}{'  <- AVISO' if d > limite else ''}")

    print("2. La muestra dirigida (quejas) encuentra fallos, pero no mide la tasa. Días 7 a 10:")
    recientes = [c for c in todas if c.dia >= 7]
    for nombre, cs in (("todo el tráfico", recientes), ("muestra al azar", [c for c in muestra if c.dia >= 7]),
                       ("solo con queja", [c for c in recientes if c.queja])):
        print(f"   {nombre}: n={len(cs)}, fallos {sum(not acierta(c.peticion, c.resultado) for c in cs) / len(cs):.1%}")

    print("3. Fallos agrupados por síntoma (muestra al azar y quejas)")
    fallidas = [c for c in recientes if (c.queja or c in muestra) and not acierta(c.peticion, c.resultado)]
    grupos = Counter((forma(c.peticion), len(c.resultado.trayectoria), c.resultado.texto) for c in fallidas)
    for (f, llamadas, texto), n in grupos.most_common(3):
        print(f"   {n} × mensaje {f}, {llamadas} llamadas, «{texto}»")

    print("4. El grupo mayor se convierte en un caso")
    (f, _, texto), _ = grupos.most_common(1)[0]
    origen = next(c for c in fallidas if forma(c.peticion) == f and c.resultado.texto == texto)
    caso = {"id": "prod-001", "categoria": "código sin guion", "origen": f"producción, día {origen.dia}",
            "peticion": re.sub(r"\S+@\S+", "cliente@example.com", CODIGO.sub("A1001", origen.peticion)),  # sin datos del cliente
            "espera": "entregado"}
    print("  ", json.dumps(caso, ensure_ascii=False))
    for nombre, corregido in (("versión actual", False), ("versión corregida", True)):
        for peticion in (caso["peticion"], "¿Cómo va mi pedido A-1001?"):
            bien = sum(caso["espera"] in atender(peticion, azar, corregido).texto for _ in range(50))
            print(f"   {nombre}, «{peticion[:26]}»: {bien} de 50")


if __name__ == "__main__":
    main()
