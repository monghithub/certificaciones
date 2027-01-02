# Práctica: un trazador para Nara

## Objetivos de aprendizaje

- **3.1.1** Construir el árbol de spans de una ejecución a partir de los sucesos del agente.
- **3.1.2** Poner a cada span los nombres y atributos de la convención de OpenTelemetry.
- **3.1.3** Ocultar datos personales y comparar dos formas de muestrear.

## Qué vas a hacer

El `Agente` del laboratorio avisa por `al_ocurrir` cada vez que termina una llamada al modelo o a una herramienta. Un `Trazador` de unas cuarenta líneas convierte esos avisos en spans. Después se activa la captura de contenido, con los datos personales ocultos, y se comparan dos formas de muestrear.

El modelo es un guion y el reloj es simulado: cada llamada al modelo suma 900 ms y cada herramienta, 40 ms. En producción usarías el SDK de OpenTelemetry; aquí se escribe a mano para ver qué hace.

## El código

[//]: # (practica:31-trazas)

```python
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
```

Salida:

```text
1. Por defecto, sin contenido
invoke_agent Nara [INTERNAL] +0 ms, dura 3720 ms
    gen_ai.usage.input_tokens = 1792
    gen_ai.usage.output_tokens = 50
  chat simulado-reglas [CLIENT] +0 ms, dura 900 ms
      gen_ai.usage.input_tokens = 326
      gen_ai.usage.output_tokens = 9
  execute_tool consultar_pedido [INTERNAL] +900 ms, dura 40 ms
      error.type = _OTHER
  chat simulado-reglas [CLIENT] +940 ms, dura 900 ms
      gen_ai.usage.input_tokens = 392
      gen_ai.usage.output_tokens = 9
  execute_tool consultar_pedido [INTERNAL] +1840 ms, dura 40 ms
  chat simulado-reglas [CLIENT] +1880 ms, dura 900 ms
      gen_ai.usage.input_tokens = 484
      gen_ai.usage.output_tokens = 27
  execute_tool crear_devolucion [INTERNAL] +2780 ms, dura 40 ms
  chat simulado-reglas [CLIENT] +2820 ms, dura 900 ms
      gen_ai.usage.input_tokens = 590
      gen_ai.usage.output_tokens = 5
   suma de los spans chat: 1792; suma de todos los spans: 3584 (cuenta doble)
2. Con el contenido activado y los datos personales ocultos
execute_tool consultar_pedido [INTERNAL] +900 ms, dura 40 ms
    gen_ai.tool.call.arguments = {'codigo': '1001'}
    gen_ai.tool.call.result = {'value': {'error': 'no existe el pedido «1001»; el formato es A-NNNN'}}
execute_tool consultar_pedido [INTERNAL] +1840 ms, dura 40 ms
    gen_ai.tool.call.arguments = {'codigo': 'A-1001'}
    gen_ai.tool.call.result = {'value': {'resultado': {'codigo': 'A-1001', 'cliente': 'cli-f21b7d58', 'articulo': 'Lámpara de mesa', 'importe': 45.0, 'estado': 'entregado', 'dias_desde_entrega': 5}}}
execute_tool crear_devolucion [INTERNAL] +2780 ms, dura 40 ms
    gen_ai.tool.call.arguments = {'codigo': 'A-1001', 'motivo': 'Llegó rota. Escríbeme a [correo] o al [teléfono]'}
    gen_ai.tool.call.result = {'value': {'resultado': {'id': 'DEV-001', 'pedido': 'A-1001', 'importe': 45.0, 'motivo': 'Llegó rota. Escríbeme a [correo] o al [teléfono]'}}}
3. Muestreo
   trazas: 2000; con error o de más de 10 s: 59
   head 5 %: guarda 99, de ellas 4 con error o lentas
   tail: errores, lentas y 5 %: guarda 154, de ellas 59 con error o lentas
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 31-trazas
```

## Qué observar

1. **El tiempo está en el modelo:** 3600 de los 3720 ms. Las herramientas apenas cuentan.
2. **El error del primer paso** aparece como `error.type = _OTHER`, el valor que da la convención cuando la herramienta no devuelve un código de error. El agente se recuperó y el cliente no se enteró.
3. **Sumar todos los spans cuenta doble:** 3584 tokens en lugar de 1792.
4. **El motivo de la devolución** sale con `[correo]` y `[teléfono]`, y el cliente, con un seudónimo. El número de pedido se conserva, porque hace falta para investigar; decide tú si en tu caso es un dato personal.
5. **El muestreo al empezar** guarda 4 de las 59 trazas interesantes; al terminar, las 59.

El trazador deduce el inicio de cada span del final del anterior. Funciona porque el agente va en serie. Con herramientas en paralelo daría duraciones falsas: haría falta un aviso también al empezar, que es lo que hace un SDK real.

## Con un modelo real

`real.py` conecta el mismo `Trazador` a un modelo servido por Ollama:

```bash
cursos/agentes-en-produccion/practicas/con-ollama.sh 31-trazas
```

Una ejecución con `qwen3:1.7b` en Ollama 0.40.26, el 2027-01-02, sin GPU. Los tiempos y el texto varían en cada máquina:

```text
invoke_agent Nara [INTERNAL] +0 ms, dura 9161 ms
    gen_ai.usage.input_tokens = 870
    gen_ai.usage.output_tokens = 101
  chat qwen3:1.7b [CLIENT] +0 ms, dura 4753 ms
      gen_ai.usage.input_tokens = 389
      gen_ai.usage.output_tokens = 38
  execute_tool crear_devolucion [INTERNAL] +4753 ms, dura 0 ms
      gen_ai.tool.call.arguments = {'codigo': 'A-1001', 'motivo': 'Lámpara rota'}
  chat qwen3:1.7b [CLIENT] +4753 ms, dura 4408 ms
      gen_ai.usage.input_tokens = 481
      gen_ai.usage.output_tokens = 63
respuesta: La devolución del pedido A-1001 ha sido creada con éxito. La devolución tiene el código DEV-001, importe de 45.00 y motivo "Lámpara rota". Puede consultar el estado de la devolución en cualquier momento.
```

La respuesta es correcta, pero la traza muestra algo que la respuesta no dice: el modelo **creó la devolución sin consultar antes el pedido**, aunque la descripción de la herramienta lo pide. Salió bien porque la propia herramienta comprueba el plazo y el estado. Es un buen ejemplo de por qué se mira la trayectoria y no solo el resultado. El trazador anota en `gen_ai.provider.name` el valor «simulado»; con Ollama debería ser `ollama`, un valor que la convención ya define.

## Ejercicios

1. Haz que `Trazador` reciba el proveedor y anote `ollama` en `real.py`.
2. Añade al span del agente un atributo propio, `alameda.motivo_parada`, con el `motivo` del `Resultado`.
3. Escribe en el motivo de la devolución un dato personal que `ocultar` no detecte. ¿Qué medida de la lección lo habría evitado?
4. Cambia la regla *tail* para que guarde también las trazas que crean una devolución.

### Preguntas de reflexión

- **¿Por qué el cliente se cambia por un seudónimo y no por `[cliente]`?** Para poder agrupar las trazas de una misma persona sin saber quién es.
- **Si se filtra el secreto de `CLAVE`, ¿qué ocurre?** Quien lo tenga puede calcular el seudónimo de cualquier cliente conocido y encontrar sus trazas. Hay que renovarlo, y desde ese momento los seudónimos nuevos no coinciden con los antiguos.
- **¿Se puede calcular la tasa de error con las trazas guardadas al terminar?** No directamente: se han guardado todos los errores y solo una parte de lo normal. Usa una métrica o solo las trazas del sorteo.
