# Práctica: rediseñar una herramienta y reintentar sin duplicar

## Objetivos de aprendizaje

- **1.3.1** Definir el contrato de una herramienta: nombre, descripción y esquema de parámetros.
- **1.3.2** Devolver resultados y errores que ayuden al agente a corregirse.
- **1.3.3** Hacer seguras las herramientas que escriben con validación e idempotencia.

## Qué vas a hacer

1. Comparar dos versiones de la misma consulta: una con nombre vago, resultado bruto y error opaco, y otra rediseñada.
2. Reintentar la emisión de un vale cuando la primera respuesta se pierde, sin clave de idempotencia y con ella.
3. Ver qué rechaza la herramienta aunque los tipos sean correctos.

El modelo es simulado: empieza con el código tal como lo escribió el cliente y **solo** se corrige si el mensaje de error contiene el formato. Esa regla está programada, así que la primera parte muestra el mecanismo, no demuestra cuánto mejora un modelo real.

[//]: # (practica:13-herramientas)

```python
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
```

Salida:

```text
1. La misma pregunta con las dos versiones de la herramienta
  pedidos: 1 llamada(s) -> Ahora mismo no puedo consultar tu pedido.
  consultar_pedido: 2 llamada(s) -> Tu lámpara se entregó hace 5 días.
  pedidos: definición 44 tokens, resultado 144 tokens
  consultar_pedido: definición 88 tokens, resultado 29 tokens
2. Reintento de una escritura cuya respuesta se ha perdido
  sin clave
    intento 1: tiempo agotado, sin respuesta
    intento 2: VALE-002
    vales emitidos: 2, importe total: 20.00 €
  con clave de idempotencia
    intento 1: tiempo agotado, sin respuesta
    intento 2: VALE-001
    vales emitidos: 1, importe total: 10.00 €
3. Lo que rechaza la herramienta
  15.00 €: la clave «conv-88/vale-1» ya se usó con otros datos; usa una nueva para otro vale
  500.00 €: el importe debe ser mayor que 0 y como máximo 20 €; por encima, pásalo a una persona
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 13-herramientas
```

## Qué observar

1. **La versión buena hace más llamadas y sí resuelve el caso.** Menos llamadas no siempre es mejor: la mala solo hace una porque se rinde.
2. **El rediseño cuesta tokens en la definición y los ahorra en el resultado.** La definición pasa de 44 a 88 tokens y el resultado, de 144 a 29. Contando cada cosa una vez, la suma baja de 188 a 117. Pero la definición se envía en todas las llamadas al modelo y el resultado, solo en las posteriores a la consulta: el ahorro real depende de cuántas haya después. En una conversación en la que no se use la herramienta, la versión buena sale más cara.
3. **Sin clave se emiten dos vales** (`VALE-001`, del que nadie se entera, y `VALE-002`). Con clave, el segundo intento devuelve `VALE-001` y el total se queda en 10 €.
4. **La clave repetida con 15 € da un error** en lugar de devolver el vale de 10 €. Así se descubre el fallo de quien llama.
5. **Los 500 € se rechazan en el código**, con un argumento de tipo correcto y una clave nueva.

## Con un modelo real

`real.py` hace la misma pregunta con las dos versiones:

```bash
cursos/agentes-en-produccion/practicas/con-ollama.sh 13-herramientas
```

Salida literal con `qwen3:1.7b` y Ollama 0.40.26, obtenida el 2027-01-02. **La tuya puede ser distinta:** varía según la máquina y la versión.

```text
qwen3:1.7b · pedidos
  assistant: No tengo información sobre el estado del pedido 1001.
  parada: respuesta; tokens de entrada 186, de salida 15
qwen3:1.7b · consultar_pedido
  assistant: [{'function': {'name': 'consultar_pedido', 'arguments': {'codigo': 'A-1001'}}}]
  tool: {"resultado": {"codigo": "A-1001", "articulo": "Lámpara de mesa", "importe": 45.0, "estado": "entregado", "dias_desde_entrega": 5}}
  assistant: Mi pedido A-1001 ha sido entregado y está a 5 días de la fecha de entrega.
  parada: respuesta; tokens de entrada 547, de salida 51
```

Con la herramienta `pedidos`, este modelo **ni siquiera la llama**: contesta que no tiene información. Con el contrato rediseñado la usa y convierte `1001` en `A-1001` a la primera, gracias al ejemplo de la descripción; no llega a necesitar el mensaje de error.

La respuesta final, en cambio, está mal redactada: habla de «mi pedido» y dice que «está a 5 días de la fecha de entrega», cuando se entregó hace 5 días. El dato que recibió era correcto. Un contrato mejor arregla el uso de la herramienta, no lo que el modelo escribe después. Y una sola ejecución no demuestra nada sobre la frecuencia: para eso hay que repetir con varios casos (bloque 2).

## Ejercicios

1. Añade a la versión buena un campo `admite_devolucion` calculado en el código, con su motivo.
2. Haz que `emitir` pierda la respuesta **antes** de aplicar el efecto. ¿Cambia el resultado con clave? ¿Y sin ella?
3. Crea una herramienta `listar_pedidos` que devuelva como mucho 3, con el total y una pista para filtrar.
4. En `real.py`, deja la descripción buena y el nombre malo, y después al revés. ¿Cuál de los dos cambios pesa más con este modelo?

### Preguntas de reflexión

- **¿Por qué la clave no puede ser «ana-10»?** Porque un segundo vale legítimo de 10 € para Ana tendría la misma clave y no se emitiría.
- **¿Qué pasa si el servidor guarda el vale y se cae antes de guardar la clave?** El reintento no encuentra la clave y emite otro vale. Por eso van en la misma transacción.
- **¿Cuánto tiempo hay que conservar las claves?** Al menos tanto como pueda tardar el último reintento, incluidas las ejecuciones que se reanudan más tarde. Es una decisión del negocio y conviene documentarla.
