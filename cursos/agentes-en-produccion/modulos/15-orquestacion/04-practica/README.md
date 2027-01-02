# Práctica: enrutar, repartir o no hacer nada de eso

## Objetivos de aprendizaje

- **1.5.1** Aplicar los patrones de flujo: encadenar, enrutar, paralelizar y evaluar y corregir.
- **1.5.2** Coordinar varios agentes con un orquestador y trabajadores.
- **1.5.3** Decidir cuándo un sistema de varios agentes no compensa.

## Qué vas a hacer

1. Comparar los tokens de un agente generalista, con todas las reglas y herramientas, y los de un clasificador seguido de un especialista.
2. Revisar varios expedientes de tres maneras: un agente que los lee de uno en uno, el mismo agente pidiéndolos todos en un paso, y un orquestador con un trabajador por expediente.

**El modelo es simulado y no se equivoca.** La práctica mide consumo, espera y tamaño del contexto; no dice nada del acierto. Los segundos salen de un supuesto (0,6 por llamada más 0,02 por token generado) que no cuenta el tiempo de leer la entrada ni el de las herramientas. Las instrucciones se alargan repitiendo el texto para que tengan un tamaño verosímil.

[//]: # (practica:15-orquestacion)

```python
"""Enrutado y orquestador frente a un solo agente, con el consumo de tokens de cada opción.

El modelo es simulado y no se equivoca: aquí se comparan consumo, espera y tamaño del contexto, no acierto."""
import json
from collections.abc import Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente
from laboratorio.herramientas import Herramienta
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta, Uso
from laboratorio.tienda import Tienda

SEG_LLAMADA, SEG_TOKEN = 0.6, 0.02  # supuestos: espera fija por llamada y por token generado


@dataclass
class Medida:
    """Consumo de una o varias llamadas. `+` las encadena; `en_paralelo` las solapa."""
    llamadas: int = 0
    tokens: int = 0
    segundos: float = 0.0
    contexto: int = 0  # mayor entrada de una sola llamada

    def __add__(self, o: "Medida") -> "Medida":
        return Medida(self.llamadas + o.llamadas, self.tokens + o.tokens, self.segundos + o.segundos,
                      max(self.contexto, o.contexto))


def en_paralelo(ms: Sequence[Medida]) -> Medida:
    return Medida(sum(x.llamadas for x in ms), sum(x.tokens for x in ms), max(x.segundos for x in ms),
                  max(x.contexto for x in ms))


def medir(uso: Uso) -> Medida:
    return Medida(1, uso.entrada + uso.salida, SEG_LLAMADA + uso.salida * SEG_TOKEN, uso.entrada)


def una_llamada(instrucciones: str, entrada: str, salida: str) -> Medida:
    mensajes: list[Mensaje] = [{"role": "system", "content": instrucciones}, {"role": "user", "content": entrada}]
    return medir(ModeloReglas(lambda _: Respuesta(salida)).responder(mensajes).uso)


def agente(herramientas: Sequence[Herramienta], peticion: str, tandas: Sequence[Sequence[Llamada]], final: str,
           instrucciones: str = "Eres Nara, de Tienda Alameda.") -> Medida:
    """Agente del laboratorio. Cada tanda son las llamadas a herramientas que pide en un mismo paso."""
    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        paso = sum(x["role"] == "assistant" for x in mensajes)
        return Respuesta(llamadas=tuple(tandas[paso])) if paso < len(tandas) else Respuesta(final)
    total = Medida()

    def apuntar(suceso: str, datos: dict) -> None:
        nonlocal total
        if suceso == "modelo":
            total += medir(datos["uso"])
    Agente(ModeloReglas(regla), herramientas, instrucciones, max_pasos=40, max_tokens=10**6, al_ocurrir=apuntar).ejecutar(peticion)
    return total


# --- 1. Enrutado -------------------------------------------------------------------------------------------------------
# Cada texto se repite cuatro veces para simular unas instrucciones largas.
REGLAS = {"pedidos": "Trata consultas de pedidos. Di el estado y la fecha. No prometas plazos que no consten. " * 4,
          "politicas": "Trata dudas sobre normas de la tienda. Cita la política. No interpretes casos particulares. " * 4,
          "devoluciones": "Tramita devoluciones. Comprueba plazo e importe. Por encima de 200 €, avisa a una persona. " * 4}
NECESITA = {"pedidos": ("consultar_pedido",), "politicas": ("buscar_politica",),
            "devoluciones": ("consultar_pedido", "buscar_politica", "crear_devolucion")}
CONSULTAS = [("pedidos", "¿Dónde está el A-1002?", Llamada("consultar_pedido", {"codigo": "A-1002"})),
             ("politicas", "¿Cuánto dura la garantía?", Llamada("buscar_politica", {"tema": "garantia"})),
             ("devoluciones", "¿Puedo devolver el A-1001?", Llamada("consultar_pedido", {"codigo": "A-1001"}))]


def enrutado() -> None:
    todas = Tienda().herramientas()
    print(f"  {'consulta':14}{'generalista':>12}{'enrutado':>10}")
    for ruta, texto, llamada in CONSULTAS:
        general = agente(todas, texto, [[llamada]], "Respuesta breve.", " ".join(REGLAS.values()))
        clasificar = una_llamada(f"Clasifica la consulta en: {', '.join(REGLAS)}.", texto, ruta)
        suyas = [h for h in todas if h.nombre in NECESITA[ruta]]
        especial = clasificar + agente(suyas, texto, [[llamada]], "Respuesta breve.", REGLAS[ruta])
        print(f"  {ruta:14}{general.tokens:>12}{especial.tokens:>10}")


# --- 2. Un agente o un orquestador con trabajadores ----------------------------------------------------------------------
def comparar(pedidos: int, caracteres: int) -> None:
    """Revisa varios expedientes. `caracteres` es el tamaño de cada uno; la conclusión de cada revisión es corta."""
    leer = Herramienta("leer_expediente", "Devuelve el expediente completo de un pedido.",
                       {"codigo": {"type": "string", "description": "Código A-NNNN"}},
                       lambda codigo: codigo + "·" * caracteres)
    codigos = [f"A-{2001 + i}" for i in range(pedidos)]
    tarea = "Revisa estos expedientes y di cuáles admiten devolución: " + ", ".join(codigos)
    conclusion = "admite devolución: sí; motivo: entregado dentro de plazo y sin incidencias abiertas"
    informe = "; ".join(f"{c}: sí" for c in codigos)
    lecturas = [Llamada("leer_expediente", {"codigo": c}) for c in codigos]

    en_serie = agente([leer], tarea, [[x] for x in lecturas], informe)
    en_bloque = agente([leer], tarea, [lecturas], informe)
    encargos = json.dumps([{"objetivo": "¿admite devolución?", "expediente": c, "formato": "sí/no y motivo"} for c in codigos],
                          ensure_ascii=False)
    repartir = una_llamada("Divide la tarea en encargos independientes.", tarea, encargos)
    trabajo = en_paralelo([agente([leer], f"¿Admite devolución {c}? Responde sí/no y motivo.", [[x]], conclusion)
                           for c, x in zip(codigos, lecturas)])
    juntar = una_llamada("Redacta el informe final.", tarea + " ".join(f"{c}: {conclusion}" for c in codigos), informe)

    print(f"  {pedidos} expedientes de unos {caracteres // 4} tokens")
    for nombre, x in (("un agente, de uno en uno", en_serie), ("un agente, todo en un paso", en_bloque),
                      ("orquestador", repartir + trabajo + juntar)):
        print(f"    {nombre:28}{x.llamadas:>4} llamadas{x.tokens:>8} tokens{x.segundos:>7.1f} s  contexto máximo {x.contexto}")


def main() -> None:
    print("1. Tokens por consulta: un agente con todas las reglas o un clasificador y un especialista")
    enrutado()
    print("2. Un solo agente frente a orquestador y trabajadores")
    for pedidos, caracteres in ((2, 400), (10, 400), (10, 8000)):
        comparar(pedidos, caracteres)


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Tokens por consulta: un agente con todas las reglas o un clasificador y un especialista
  consulta       generalista  enrutado
  pedidos               1217       528
  politicas             1198       528
  devoluciones          1219       901
2. Un solo agente frente a orquestador y trabajadores
  2 expedientes de unos 100 tokens
    un agente, de uno en uno       3 llamadas     819 tokens    2.3 s  contexto máximo 421
    un agente, todo en un paso     2 llamadas     541 tokens    1.7 s  contexto máximo 408
    orquestador                    6 llamadas     975 tokens    4.0 s  contexto máximo 260
  10 expedientes de unos 100 tokens
    un agente, de uno en uno      11 llamadas   10075 tokens    9.0 s  contexto máximo 1685
    un agente, todo en un paso     2 llamadas    1807 tokens    3.6 s  contexto máximo 1564
    orquestador                   22 llamadas    4547 tokens    8.1 s  contexto máximo 289
  10 expedientes de unos 2000 tokens
    un agente, de uno en uno      11 llamadas  114575 tokens    9.0 s  contexto máximo 20685
    un agente, todo en un paso     2 llamadas   20807 tokens    3.6 s  contexto máximo 20564
    orquestador                   22 llamadas   23547 tokens    8.1 s  contexto máximo 2160
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 15-orquestacion
```

## Qué observar

1. **Enrutar ahorra en las tres consultas, pero no lo mismo.** La de pedidos baja de 1217 a 528 tokens. La de devoluciones, solo de 1219 a 901, porque su especialista necesita las tres herramientas.
2. **Leer de uno en uno es lo más caro.** Con diez expedientes largos son 114 575 tokens, frente a 20 807 si se piden en un solo paso. El trabajo es el mismo; cambia cuántas veces se reenvía lo leído.
3. **El orquestador gana al agente lento, no al agente bien hecho.** Con diez expedientes cortos gasta 4547 tokens: menos de la mitad de los 10 075 del agente que lee de uno en uno y más del doble de los 1807 del que lo pide todo en un paso.
4. **También tarda más que el agente en un paso:** 8,1 segundos frente a 3,6. Los trabajadores van en paralelo, pero planificar y unir van en fila. Con expedientes largos esta comparación es la menos fiable, porque el supuesto no cuenta lo que se tarda en leer 20 000 tokens de entrada.
5. **Su ventaja es el contexto máximo:** 2160 tokens frente a 20 564. Si la ventana fuera de 8000, el agente en un paso no podría hacer la tarea larga, y el orquestador sí.

## Ejercicios

1. Calcula a partir de cuántos expedientes largos el agente en un paso deja de caber en una ventana de 32 000 tokens.
2. Haz que cada trabajador revise dos expedientes en lugar de uno. ¿Qué pasa con los tokens, las llamadas y el contexto máximo?
3. Añade al enrutado un 10 % de clasificaciones erróneas que obliguen a repetir la consulta con el generalista. ¿Sigue ahorrando?
4. Haz que un trabajador devuelva `estado: "fallido"` y decide qué debe hacer el código antes de redactar el informe.

### Preguntas de reflexión

- **¿Por qué el ahorro del enrutado depende de la mezcla de consultas?** Porque cada ruta tiene su propio tamaño. Si casi todas fueran devoluciones, el ahorro sería el de esa fila.
- **¿Qué ocultan estos números a favor de un solo agente?** Que con 20 000 tokens de expedientes en la ventana puede pasar por alto un detalle. Habría que medir el acierto de las dos opciones con un modelo real.
- **¿Y a favor del orquestador?** Que aquí reparte perfectamente. En la realidad puede duplicar encargos, olvidar un expediente o perder un matiz en la conclusión breve.
