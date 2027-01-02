"""Reintentos con variación, interruptor con alternativa y reanudación sin duplicar. Todo con reloj simulado."""
import json
import random
from collections import Counter
from collections.abc import Callable
from itertools import accumulate
from typing import Any

from laboratorio.tienda import Tienda


class ErrorTransitorio(Exception):
    """El servicio no responde o está saturado: repetir la llamada puede funcionar."""


class Caida(Exception):
    """El proceso muere a mitad del trabajo."""


class Reloj:
    ahora = 0.0


def espera(intento: int, azar: random.Random | None, base: float = 0.5, tope: float = 8.0) -> float:
    """Espera antes del reintento: crece al doble hasta un tope. Con azar, un valor cualquiera entre 0 y ese máximo."""
    maximo = min(tope, base * 2 ** intento)
    return azar.uniform(0, maximo) if azar else maximo


def con_reintentos(f: Callable[[], None], reloj: Reloj, azar: random.Random, intentos: int = 4, plazo: float = 25.0) -> None:
    """Repite solo los errores transitorios, con un máximo de intentos y un plazo total."""
    limite = reloj.ahora + plazo
    for i in range(intentos):
        try:
            return f()
        except ErrorTransitorio:
            pausa = espera(i, azar)
            if i == intentos - 1 or reloj.ahora + pausa > limite:  # no esperes si ya no va a dar tiempo
                raise
            reloj.ahora += pausa


class Interruptor:
    """Cerrado: deja pasar. Abierto: rechaza sin llamar. Semiabierto: deja pasar una prueba tras la pausa.

    Simplificación: un error que no sea transitorio no cambia el estado, aunque indique que el servicio ya responde.
    """

    def __init__(self, reloj: Reloj, fallos_max: int = 3, pausa: float = 30.0) -> None:
        self._reloj, self._max, self._pausa = reloj, fallos_max, pausa
        self._fallos, self._abierto_en, self.cambios = 0, None, []

    def llamar(self, f: Callable[[], None]) -> None:
        if self._abierto_en is not None:
            if self._reloj.ahora - self._abierto_en < self._pausa:
                raise ErrorTransitorio("interruptor abierto")
            self.cambios.append(f"{self._reloj.ahora:.0f} s semiabierto")
        try:
            f()
        except ErrorTransitorio:
            self._fallos += 1
            if self._abierto_en is not None or self._fallos >= self._max:
                self._abierto_en = self._reloj.ahora
                self.cambios.append(f"{self._reloj.ahora:.0f} s abierto")
            raise
        if self._abierto_en is not None:
            self.cambios.append(f"{self._reloj.ahora:.0f} s cerrado")
        self._fallos, self._abierto_en = 0, None


def avalancha() -> None:
    """300 clientes fallan a la vez. ¿Cuántos coinciden en la misma décima de segundo al reintentar?"""
    for nombre, azar in (("sin variación", None), ("con variación", random.Random(33))):
        momentos = Counter(int(t * 10) for _ in range(300) for t in accumulate(espera(i, azar) for i in range(4)))
        print(f"   {nombre}: pico de {max(momentos.values())} peticiones en una décima de segundo")


def caida_del_modelo(modo: str) -> None:
    """El modelo principal está caído entre los segundos 20 y 110. Llega una petición cada 5 s y las atiende un trabajador."""
    interruptor, azar, llamadas, esperas, reserva = Interruptor(reloj := Reloj()), random.Random(7), 0, [], 0

    def principal() -> None:
        nonlocal llamadas
        llamadas += 1
        caido = 20 <= reloj.ahora < 110
        reloj.ahora += 10.0 if caido else 1.0  # 10 s es el tiempo límite de la llamada
        if caido:
            raise ErrorTransitorio("tiempo agotado")

    for n in range(40):
        reloj.ahora = max(reloj.ahora, n * 5.0)  # si el trabajador va con retraso, la petición espera en la cola
        try:
            {"solo reintentos": lambda: con_reintentos(principal, reloj, azar), "un solo intento": principal,
             "interruptor": lambda: interruptor.llamar(principal)}[modo]()
        except ErrorTransitorio:
            reloj.ahora, reserva = reloj.ahora + 1.5, reserva + 1  # alternativa: un modelo de reserva, con menos funciones
        esperas.append(reloj.ahora - n * 5.0)
    print(f"   {modo}: {llamadas} llamadas al principal, {reserva} respuestas "
          f"de la reserva, espera máxima {max(esperas):.0f} s", *interruptor.cambios, sep="\n      ")


class Pasarela:
    """Abona dinero. Si recibe una clave que ya conoce, devuelve el abono anterior en lugar de hacer otro."""

    def __init__(self) -> None:
        self.abonos: list[dict[str, Any]] = []

    def abonar(self, pedido: str, importe: float, clave: str | None) -> dict[str, Any]:
        if clave and (anterior := next((a for a in self.abonos if a["clave"] == clave), None)):
            return anterior
        self.abonos.append({"pedido": pedido, "importe": importe, "clave": clave})
        return self.abonos[-1]


def tramitar(disco: dict[str, str], tienda: Tienda, pasarela: Pasarela, con_clave: bool, muere_en: str = "") -> list[str]:
    """Flujo de tres pasos con un punto de control tras cada uno. `disco` simula el almacenamiento que sobrevive."""
    hechos, ejecutados = json.loads(disco.get("dev-A-1001", "{}")), []

    def paso(nombre: str, f: Callable[[], Any]) -> Any:
        if nombre not in hechos:
            ejecutados.append(nombre)
            hechos[nombre] = f()
            if nombre == muere_en:
                raise Caida(nombre)                   # el efecto ya ha ocurrido, pero nadie lo ha anotado
            disco["dev-A-1001"] = json.dumps(hechos)  # punto de control
        return hechos[nombre]

    pedido = paso("consultar", lambda: tienda.consultar_pedido("A-1001"))
    paso("devolver", lambda: tienda.crear_devolucion("A-1001", "llegó rota"))
    clave = "dev-A-1001/abonar" if con_clave else None  # sale del flujo y del paso: es la misma en cada intento
    paso("abonar", lambda: pasarela.abonar("A-1001", pedido["importe"], clave))
    return ejecutados


def main() -> None:
    print("1. Reintentos de 300 clientes")
    avalancha()
    print("2. El modelo principal cae durante 90 s")
    for modo in ("solo reintentos", "un solo intento", "interruptor"):
        caida_del_modelo(modo)
    for apartado, muere_en in (("3. Muere después de crear la devolución", "devolver"), ("4. Muere después de abonar", "abonar")):
        print(f"{apartado}, antes de guardar el punto de control, y se reanuda")
        for con_clave in (False, True):
            disco, tienda, pasarela = {}, Tienda(), Pasarela()
            try:
                tramitar(disco, tienda, pasarela, con_clave, muere_en)
            except Caida:
                repetidos = tramitar(disco, tienda, pasarela, con_clave)
            print(f"   abono {'con' if con_clave else 'sin'} clave: al reanudar ejecuta {repetidos}; devoluciones "
                  f"{len(tienda.devoluciones)}; abonado {sum(a['importe'] for a in pasarela.abonos):.2f} €")


if __name__ == "__main__":
    main()
