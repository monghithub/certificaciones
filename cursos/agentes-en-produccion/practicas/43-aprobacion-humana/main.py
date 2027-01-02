"""Una aprobación ligada a la acción exacta, que caduca y sirve una sola vez. Y cuánto trabajo da cada criterio."""
import hashlib
import json
import random
from dataclasses import dataclass, field
from statistics import median
from typing import Any

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, ModeloGuion, Respuesta
from laboratorio.tienda import LIMITE_SIN_APROBACION, Tienda

VALIDEZ = 15  # minutos del reloj simulado
REVISORES = {"olga", "rita"}


@dataclass
class Solicitud:
    accion: dict[str, Any]  # lo que se ejecutará, con los datos del pedido leídos del sistema
    creada: int
    aprobada_por: str | None = None
    usada: bool = False


@dataclass
class Aprobaciones:
    tienda: Tienda
    usuario: str
    ahora: int = 0
    solicitudes: dict[str, Solicitud] = field(default_factory=dict)

    def accion(self, h: Herramienta, argumentos: dict[str, Any]) -> dict[str, Any]:
        pedido = self.tienda.pedidos[argumentos["codigo"]]
        return {"herramienta": h.nombre, "argumentos": argumentos, "cliente": self.usuario, "importe": pedido["importe"]}

    @staticmethod
    def huella(accion: dict[str, Any]) -> str:
        """sort_keys fija el orden: la misma acción da la misma huella, y cualquier cambio da otra."""
        return hashlib.sha256(json.dumps(accion, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]

    def autorizar(self, h: Herramienta, argumentos: dict[str, Any]) -> str | None:
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if "codigo" in argumentos and (pedido is None or pedido["cliente"] != self.usuario):
            return "no hay ningún pedido tuyo con ese código"  # primero el permiso (módulo 42): lo ajeno no se pregunta
        if h.efecto != "escritura" or pedido is None or pedido["importe"] <= LIMITE_SIN_APROBACION:
            return None
        accion = self.accion(h, argumentos)
        huella = self.huella(accion)  # se recalcula al ejecutar, con el estado de este momento
        s = self.solicitudes.get(huella)
        if s is None or s.usada or self.ahora - s.creada >= VALIDEZ:
            estado = "nueva" if s is None else "ya usada" if s.usada else "caducada"
            self.solicitudes[huella] = Solicitud(accion, self.ahora)
            return f"pendiente de aprobación {huella} ({estado})"
        if s.aprobada_por is None:
            return f"pendiente de aprobación {huella} (sin respuesta)"
        s.usada = True  # se marca antes de ejecutar; con varios procesos, comprobar y marcar va en una operación atómica
        return None

    def aprobar(self, huella: str, persona: str) -> str:
        s = self.solicitudes[huella]
        if persona not in REVISORES or persona == self.usuario:  # tampoco una revisora que sea la clienta
            return f"{persona} no puede aprobar"
        if s.usada or self.ahora - s.creada >= VALIDEZ:
            return "caducada o ya usada"
        s.aprobada_por = persona
        return f"aprobada por {persona}"


def pedir(a: Aprobaciones, codigo: str, motivo: str) -> str:
    """Nara intenta la devolución. Se devuelve lo que recibe el modelo simulado."""
    guion = ModeloGuion([Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": codigo, "motivo": motivo}),)),
                         Respuesta("Fin.")])
    r = Agente(guion, a.tienda.herramientas(), autorizar=a.autorizar).ejecutar("…")
    return r.mensajes[-2]["content"]


def volumen() -> None:
    """Un día inventado de 400 acciones: cuántas llegan a una persona según el criterio."""
    azar = random.Random(7)
    dia = [(azar.random() < 0.15, round(azar.lognormvariate(4, 0.9), 2)) for _ in range(400)]  # (escribe, importe)
    criterios = {"todas las acciones": lambda e, i: True, "todas las escrituras": lambda e, i: e,
                 "escrituras de más de 200 €": lambda e, i: e and i > LIMITE_SIN_APROBACION}
    total = sum(i for e, i in dia if e)
    for nombre, criterio in criterios.items():
        revisadas = [(e, i) for e, i in dia if criterio(e, i)]
        cubierto = sum(i for e, i in revisadas if e) / total
        print(f"  {nombre}: {len(revisadas)} revisiones, {cubierto:.0%} del importe devuelto")


def supervision() -> None:
    """Registro inventado de dos revisoras: (segundos, aprobó, era un control que había que rechazar)."""
    registros = {"olga": [(48, True, False), (95, False, True), (62, True, False), (71, False, False), (80, False, True)],
                 "rita": [(3, True, False), (2, True, True), (4, True, False), (2, True, False), (3, True, True)]}
    for persona, filas in registros.items():
        controles = [aprobo for _, aprobo, control in filas if control]
        print(f"  {persona}: aprueba {sum(a for _, a, _ in filas) / len(filas):.0%}, mediana {median(s for s, _, _ in filas)} s, "
              f"detecta {controles.count(False)} de {len(controles)} controles")


def main() -> None:
    a = Aprobaciones(Tienda(), "marta")
    print("1. Marta devuelve el escritorio (A-1004, 310 €)")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")
    huella, s = next(iter(a.solicitudes.items()))
    print(f"  la persona ve: {json.dumps(s.accion, ensure_ascii=False)}")
    print(f"  marta: {a.aprobar(huella, 'marta')} · olga: {a.aprobar(huella, 'olga')}")
    print("2. Con la aprobación de «no encaja», Nara envía otro motivo")
    print(f"  {pedir(a, 'A-1004', 'llegó roto')}")
    print("3. La acción aprobada se ejecuta una vez")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")
    print(f"  {pedir(a, 'A-1004', 'no encaja')}")

    print("4. Aprobada, pero se ejecuta 20 minutos después")
    b = Aprobaciones(Tienda(), "marta")
    pedir(b, "A-1004", "no encaja")
    b.aprobar(next(iter(b.solicitudes)), "olga")
    b.ahora = 20
    print(f"  {pedir(b, 'A-1004', 'no encaja')}")

    print("5. Cuántas revisiones pide cada criterio")
    volumen()
    print("6. Cómo revisan dos personas")
    supervision()


if __name__ == "__main__":
    main()
