# Práctica: caídas, reintentos y una devolución que no se duplica

## Objetivos de aprendizaje

- **3.3.1** Comparar reintentos con y sin variación aleatoria.
- **3.3.2** Ver qué cambia con un interruptor cuando el modelo principal cae.
- **3.3.3** Reanudar una devolución tras una caída, con y sin clave de idempotencia.

## Qué vas a hacer

Tres experimentos con reloj simulado. En el primero, 300 clientes fallan a la vez y reintentan. En el segundo, el modelo principal cae 90 segundos. En el tercero (apartados 3 y 4 de la salida), el proceso muere en el peor momento, después de hacer algo y antes de anotarlo, y se reanuda.

Para no tapar el mecanismo, los pasos de la devolución están fijos y no los decide un modelo. En un agente, cada llamada al modelo sería un paso más, con su resultado guardado.

## El código

[//]: # (practica:33-fiabilidad)

```python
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
```

Salida:

```text
1. Reintentos de 300 clientes
   sin variación: pico de 300 peticiones en una décima de segundo
   con variación: pico de 93 peticiones en una décima de segundo
2. El modelo principal cae durante 90 s
   solo reintentos: 46 llamadas al principal, 3 respuestas de la reserva, espera máxima 86 s
   un solo intento: 40 llamadas al principal, 8 respuestas de la reserva, espera máxima 57 s
   interruptor: 23 llamadas al principal, 21 respuestas de la reserva, espera máxima 24 s
      53 s abierto
      85 s semiabierto
      95 s abierto
      125 s semiabierto
      126 s cerrado
3. Muere después de crear la devolución, antes de guardar el punto de control, y se reanuda
   abono sin clave: al reanudar ejecuta ['devolver', 'abonar']; devoluciones 1; abonado 45.00 €
   abono con clave: al reanudar ejecuta ['devolver', 'abonar']; devoluciones 1; abonado 45.00 €
4. Muere después de abonar, antes de guardar el punto de control, y se reanuda
   abono sin clave: al reanudar ejecuta ['abonar']; devoluciones 1; abonado 90.00 €
   abono con clave: al reanudar ejecuta ['abonar']; devoluciones 1; abonado 45.00 €
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 33-fiabilidad
```

## Qué observar

1. **Sin variación, los 300 clientes vuelven a la vez** en cada reintento. Con ella, el peor momento reúne 93. No desaparece el pico: la primera espera es corta y todos caen en medio segundo.
2. **El interruptor se abre en el segundo 53**, tras tres fallos de 10 segundos. La prueba del segundo 85 falla y vuelve a abrirse. La del 125 va bien y se cierra, 16 segundos después de la recuperación real.
3. **La espera máxima baja de 86 a 24 segundos.** Una parte se debe a no reintentar: con un solo intento y sin interruptor son 57. El resto es mérito del interruptor. Esos 24 son el coste de los tres fallos necesarios para abrirse. Un tiempo límite más corto los reduciría.
4. **En el caso 3, «devolver» se ejecuta dos veces y solo hay una devolución**, porque la tienda admite una por pedido: es idempotente por diseño.
5. **En el caso 4, sin clave, se abonan 90 €.** El punto de control estaba bien hecho y no bastó.

Una simplificación: `con_reintentos` mira el plazo antes de esperar, pero no recorta la última llamada, que puede terminar después de los 25 segundos. En un servicio real, el tiempo límite de cada llamada es el menor entre el suyo y lo que queda de plazo.

## Ejercicios

1. Baja a 3 segundos el tiempo límite de la llamada al modelo principal. ¿Qué pasa con la espera máxima?
2. Combina las dos piezas: que `interruptor.llamar` envuelva a `con_reintentos`. ¿Y si es al revés? ¿Qué orden hace que los reintentos cuenten como un solo fallo?
3. Genera la clave con `random` dentro de `tramitar`. ¿Cuánto se abona? Corrígelo guardándola en `disco` antes de llamar.
4. Añade la versión del flujo al punto de control y niégate a reanudar si no coincide.

### Preguntas de reflexión

- **¿Por qué no anotar el abono antes de hacerlo?** Porque si la caída llega entre medias, el registro dice que se abonó y el cliente no cobra. El hueco cambia de sitio, no desaparece.
- **¿Qué pasaría si la pasarela borrara las claves a las 24 horas y la ejecución se reanudara a los tres días?** Abonaría otra vez. El plazo de las claves debe superar la pausa más larga posible.
- **¿Debe contar «no existe el pedido» como fallo para el interruptor?** No: el servicio ha respondido bien. Si contara, unos pocos clientes que escriben mal su código cortarían el servicio a todos.
