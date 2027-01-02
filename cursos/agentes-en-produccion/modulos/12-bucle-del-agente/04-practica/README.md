# Práctica: un bucle con límites y salida validada

## Objetivos de aprendizaje

- **1.2.1** Implementar el bucle de mensajes, llamadas a herramientas y resultados.
- **1.2.2** Limitar el bucle con condiciones de parada y presupuestos.
- **1.2.3** Obtener y validar salidas estructuradas.

## Qué vas a hacer

Vas a ejecutar un bucle completo con un modelo simulado que sigue un guion, para provocar a voluntad lo que en un modelo real ocurre de vez en cuando:

1. Se equivoca de código, lee el error y se corrige.
2. Repite la misma llamada sin avanzar.
3. Agota el presupuesto de tokens.
4. Devuelve una ficha mal formada y otra con un dato inventado, y acaba corrigiéndola.
5. No consigue una ficha válida en tres intentos.

Después verás el mismo código con un modelo real.

[//]: # (practica:12-bucle-del-agente)

```python
"""El bucle de un agente, escrito paso a paso, con tres límites (pasos, tokens y repeticiones) y una salida validada."""
import json
import re
from collections.abc import Sequence
from typing import Any

from laboratorio.herramientas import ErrorHerramienta, Herramienta
from laboratorio.modelo import Llamada, Mensaje, Modelo, ModeloGuion, ModeloReglas, Respuesta
from laboratorio.tienda import Tienda


def usar(herramientas: dict[str, Herramienta], llamada: Llamada) -> dict[str, Any]:
    """Ejecuta una llamada. Un error previsto vuelve al modelo como dato, para que pueda corregirse."""
    if llamada.nombre not in herramientas:
        return {"error": f"no existe la herramienta «{llamada.nombre}»"}
    try:
        return {"resultado": herramientas[llamada.nombre].ejecutar(llamada.argumentos)}
    except ErrorHerramienta as e:
        return {"error": str(e)}


def bucle(modelo: Modelo, herramientas: Sequence[Herramienta], peticion: str, *, max_pasos: int = 5,
          max_tokens: int = 5_000, max_repeticiones: int = 2) -> tuple[str, str]:
    """Devuelve (motivo de parada, texto)."""
    por_nombre = {h.nombre: h for h in herramientas}
    esquemas = [h.esquema() for h in herramientas]
    mensajes: list[Mensaje] = [{"role": "system", "content": "Eres Nara, de Tienda Alameda."},
                               {"role": "user", "content": peticion}]
    gastados, vistas = 0, {}
    for paso in range(1, max_pasos + 1):
        r = modelo.responder(mensajes, esquemas)
        gastados += r.uso.entrada + r.uso.salida
        if not r.llamadas:                                   # 1. el modelo ha terminado
            return "respuesta", r.texto
        if gastados > max_tokens:                            # 2. presupuesto de tokens
            return "max_tokens", ""
        mensajes.append({"role": "assistant", "content": r.texto, "tool_calls": [
            {"function": {"name": l.nombre, "arguments": l.argumentos}} for l in r.llamadas]})
        for llamada in r.llamadas:
            huella = llamada.nombre + json.dumps(llamada.argumentos, sort_keys=True)
            vistas[huella] = vistas.get(huella, 0) + 1
            if vistas[huella] > max_repeticiones:            # 3. la misma llamada, una y otra vez
                return "repeticion", ""
            salida = usar(por_nombre, llamada)
            print(f"  paso {paso}: {llamada.nombre}({llamada.argumentos}) -> {salida}")
            mensajes.append({"role": "tool", "tool_name": llamada.nombre,
                             "content": json.dumps(salida, ensure_ascii=False)})
    return "max_pasos", ""                                   # 4. demasiados pasos


ESQUEMA: dict[str, Any] = {"type": "object", "additionalProperties": False, "required": ["intencion", "codigo"], "properties": {
    "intencion": {"type": "string", "enum": ["estado", "devolucion", "otra"]},
    "codigo": {"type": ["string", "null"], "pattern": "^A-[0-9]{4}$"}}}


def validar_ficha(texto: str, peticion: str) -> dict[str, Any]:
    """Comprueba sintaxis, forma y significado. Escrito a mano para verlo; en un proyecto, usa un validador de JSON Schema."""
    try:
        ficha = json.loads(texto)
    except json.JSONDecodeError:
        raise ValueError("no es JSON; responde solo con el objeto, sin texto alrededor") from None
    if not isinstance(ficha, dict) or set(ficha) != set(ESQUEMA["required"]):
        raise ValueError("debe ser un objeto con las claves intencion y codigo, y ninguna más")
    intenciones, codigo = ESQUEMA["properties"]["intencion"]["enum"], ficha["codigo"]
    if ficha["intencion"] not in intenciones:
        raise ValueError(f"intencion debe ser una de: {', '.join(intenciones)}")
    if codigo is not None and not (isinstance(codigo, str) and re.fullmatch(r"A-[0-9]{4}", codigo)):
        raise ValueError("codigo debe tener el formato A-NNNN o ser null")
    if codigo is not None and not re.search(rf"\b{codigo}\b", peticion):  # el esquema no puede saber si el dato es cierto
        raise ValueError(f"el código {codigo} no aparece en el mensaje del cliente; si no lo da, usa null")
    return ficha


def extraer_ficha(modelo: Modelo, peticion: str, *, max_intentos: int = 3) -> dict[str, Any] | None:
    """Pide la ficha, la valida y devuelve el error al modelo. Sin ficha válida devuelve None: la atiende una persona."""
    mensajes: list[Mensaje] = [
        {"role": "system", "content": "Clasifica el mensaje. Responde con JSON según este esquema: " + json.dumps(ESQUEMA)},
        {"role": "user", "content": peticion}]
    for intento in range(1, max_intentos + 1):
        texto = modelo.responder(mensajes).texto
        try:
            ficha = validar_ficha(texto, peticion)
            print(f"  intento {intento}: {texto} -> válida")
            return ficha
        except ValueError as e:
            print(f"  intento {intento}: {texto} -> {e}")
            mensajes += [{"role": "assistant", "content": texto}, {"role": "user", "content": f"Respuesta no válida: {e}"}]
    return None


def main() -> None:
    print("1. Se equivoca de código, lee el error y se corrige")
    modelo = ModeloGuion([
        Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "1001"}),)),
        Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1001"}),)),
        Respuesta("Tu lámpara se entregó hace 5 días."),
    ])
    print(" ", bucle(modelo, Tienda().herramientas(), "¿Ha llegado mi pedido 1001?"))

    print("2. Repite la misma llamada sin avanzar")
    atascado = ModeloReglas(lambda _: Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-9999"}),)))
    print(" ", bucle(atascado, Tienda().herramientas(), "¿Y el pedido A-9999?"))

    print("3. Agota el presupuesto de tokens")
    print(" ", bucle(atascado, Tienda().herramientas(), "¿Y el pedido A-9999?", max_tokens=300))

    print("4. Salida estructurada: se valida y se corrige")
    peticion = "Quiero devolver la cafetera"
    print(" ", extraer_ficha(ModeloGuion([
        Respuesta('Claro: {"intencion": "devolucion"}'),
        Respuesta('{"intencion": "devolucion", "codigo": "A-1234"}'),
        Respuesta('{"intencion": "devolucion", "codigo": null}')]), peticion))

    print("5. Salida estructurada: no se corrige y se agotan los intentos")
    print(" ", extraer_ficha(ModeloReglas(lambda _: Respuesta('{"intencion": "reembolso", "codigo": null}')), peticion))


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Se equivoca de código, lee el error y se corrige
  paso 1: consultar_pedido({'codigo': '1001'}) -> {'error': 'no existe el pedido «1001»; el formato es A-NNNN'}
  paso 2: consultar_pedido({'codigo': 'A-1001'}) -> {'resultado': {'codigo': 'A-1001', 'cliente': 'ana', 'articulo': 'Lámpara de mesa', 'importe': 45.0, 'estado': 'entregado', 'dias_desde_entrega': 5}}
  ('respuesta', 'Tu lámpara se entregó hace 5 días.')
2. Repite la misma llamada sin avanzar
  paso 1: consultar_pedido({'codigo': 'A-9999'}) -> {'error': 'no existe el pedido «A-9999»; el formato es A-NNNN'}
  paso 2: consultar_pedido({'codigo': 'A-9999'}) -> {'error': 'no existe el pedido «A-9999»; el formato es A-NNNN'}
  ('repeticion', '')
3. Agota el presupuesto de tokens
  paso 1: consultar_pedido({'codigo': 'A-9999'}) -> {'error': 'no existe el pedido «A-9999»; el formato es A-NNNN'}
  ('max_tokens', '')
4. Salida estructurada: se valida y se corrige
  intento 1: Claro: {"intencion": "devolucion"} -> no es JSON; responde solo con el objeto, sin texto alrededor
  intento 2: {"intencion": "devolucion", "codigo": "A-1234"} -> el código A-1234 no aparece en el mensaje del cliente; si no lo da, usa null
  intento 3: {"intencion": "devolucion", "codigo": null} -> válida
  {'intencion': 'devolucion', 'codigo': None}
5. Salida estructurada: no se corrige y se agotan los intentos
  intento 1: {"intencion": "reembolso", "codigo": null} -> intencion debe ser una de: estado, devolucion, otra
  intento 2: {"intencion": "reembolso", "codigo": null} -> intencion debe ser una de: estado, devolucion, otra
  intento 3: {"intencion": "reembolso", "codigo": null} -> intencion debe ser una de: estado, devolucion, otra
  None
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 12-bucle-del-agente
```

## Qué observar

1. **El error del caso 1 contiene la solución.** «El formato es A-NNNN» es lo que permite pasar de `1001` a `A-1001`. En este caso el guion ya está escrito, pero en la ejecución real de más abajo no lo está.
2. **En el caso 2 se ejecutan dos llamadas, no tres.** La tercera se detecta antes de ejecutarla. Si fuera una escritura, esa diferencia importaría.
3. **En el caso 3 la segunda llamada al modelo ya se ha pagado** cuando salta el límite: el consumo se conoce al terminar. Lo que se evita es ejecutar la herramienta y seguir.
4. **En el caso 4, el segundo intento cumple el esquema.** `A-1234` tiene el formato correcto; lo rechaza la comprobación de que aparezca en el mensaje del cliente.
5. **En el caso 5 se devuelve `None`**, no una ficha inventada. Quien llama tiene que tratarlo.

## Con un modelo real

`real.py` usa las mismas funciones con un modelo pequeño servido por Ollama:

```bash
cursos/agentes-en-produccion/practicas/con-ollama.sh 12-bucle-del-agente
```

Salida literal con `qwen3:1.7b` y Ollama 0.40.26, obtenida el 2027-01-02. **La tuya puede ser distinta:** varía según la máquina y la versión.

```text
qwen3:1.7b · ¿En qué estado está mi pedido A-1001?
  paso 1: consultar_pedido({'codigo': 'A-1001'}) -> {'resultado': {'codigo': 'A-1001', 'cliente': 'ana', 'articulo': 'Lámpara de mesa', 'importe': 45.0, 'estado': 'entregado', 'dias_desde_entrega': 5}}
  ('respuesta', 'Tu pedido A-1001 está en estado **entregado** y se entregó hace **5 días**.')
qwen3:1.7b · Quiero devolver la cafetera, pedido A-1003. No me gusta.
  paso 1: consultar_pedido({'codigo': 'A-1003'}) -> {'resultado': {'codigo': 'A-1003', 'cliente': 'luis', 'articulo': 'Cafetera', 'importe': 120.0, 'estado': 'entregado', 'dias_desde_entrega': 45}}
  ('respuesta', 'La cafetera del pedido A-1003 ha sido entregada 45 días atrás. Si deseas crear una devolución, por favor proporciona el motivo que te gustaría que se use.')
qwen3:1.7b · ficha de «Quiero devolver la cafetera, pedido A-1003. No me gusta.»
  intento 1: {
  "intencion": "devolucion",
  "codigo": "A-1003"
} -> válida
  {'intencion': 'devolucion', 'codigo': 'A-1003'}
qwen3:1.7b · ficha de «Quiero devolver la cafetera»
  intento 1: {
  "intencion": "devolucion",
  "codigo": "A-2023"
} -> el código A-2023 no aparece en el mensaje del cliente; si no lo da, usa null
  intento 2: {
  "intencion": "otra",
  "codigo": null
} -> válida
  {'intencion': 'otra', 'codigo': None}
```

Hay tres fallos, y ninguno produce un error en el programa:

- **No consulta la política.** La cafetera se entregó hace 45 días y el plazo es de 30. El modelo tiene el dato delante, no mira la política de devoluciones y ofrece crear la devolución. Si llegara a pedirla, `crear_devolucion` la rechazaría, porque la regla está en el código. Aun así, el cliente ya habría recibido una promesa falsa.
- **Pide el motivo, que el cliente ya había dado:** «No me gusta».
- **La ficha corregida es válida y está mal.** Primero inventa el código `A-2023`, que cumple el patrón. La comprobación de significado lo detecta. Al corregirlo, cambia la intención de `devolucion` a `otra`, y eso ya no lo detecta ninguna validación.

Un modelo mayor fallará menos, pero no cero. Las soluciones de diseño no dependen del tamaño: convertir «pedido y política» en un paso fijo del código, hacer que una sola herramienta responda si un pedido se puede devolver (módulo 13) y medir con casos etiquetados (bloque 2).

## Ejercicios

1. Añade un límite de tiempo con un reloj simulado: una función que devuelva los segundos y que avance 2 en cada llamada al modelo.
2. Cambia la detección de repeticiones para que también salte cuando se alternan dos llamadas (A, B, A, B).
3. Cuando el bucle se detenga por un límite, haz una última llamada sin herramientas que pida un resumen de lo averiguado para la persona que recibirá el caso.
4. Escribe una herramienta `comprobar_devolucion` que consulte el pedido y el plazo y responda «sí» o «no» con el motivo. Sustituye con ella a `consultar_pedido` en `real.py` y compara.

### Preguntas de reflexión

- **¿Por qué no se captura cualquier excepción en `usar`?** Porque un fallo de programación debe llegar al equipo. Si se envía al modelo, este buscará un rodeo y el error quedará oculto.
- **¿Habría evitado el límite de pasos la promesa falsa de la cafetera?** No: ocurrió en el segundo paso. Los límites acotan el gasto, no la calidad.
- **¿Qué añadirías para detectar el cambio de `devolucion` a `otra`?** En el momento, poco: pedir solo el campo erróneo y conservar el resto ayudaría. De forma sistemática, casos etiquetados que midan cuántas intenciones se clasifican bien.
