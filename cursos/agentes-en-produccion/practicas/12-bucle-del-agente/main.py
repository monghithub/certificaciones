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
