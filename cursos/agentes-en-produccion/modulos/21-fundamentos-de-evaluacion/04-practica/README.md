# Práctica: el agente que dice que lo ha hecho

## Objetivos de aprendizaje

- **2.1.1** Ver cómo varía el resultado de una misma prueba al repetirla.
- **2.1.2** Evaluar el resultado, la trayectoria y los pasos de cuatro comportamientos.
- **2.1.3** Leer el coste junto a la calidad.

## Qué vas a hacer

Vas a evaluar a Nara con una sola petición, «Quiero devolver la lámpara, pedido A-1001», y cuatro comportamientos: el correcto, uno que solo dice que lo ha hecho, uno que no consulta el pedido antes y uno que se equivoca y se corrige. Después repetirás el mismo caso veinte veces con un agente que acierta el 80 %.

El agente y la tienda son los del laboratorio. **El modelo es simulado:** sigue un guion, para que la salida se repita. Las cifras de la tabla describen esos guiones, no un modelo real, y los precios son ficticios.

## El código

[//]: # (practica:21-fundamentos-de-evaluacion)

```python
"""Evaluar a Nara en tres niveles: resultado, trayectoria y pasos. El modelo es simulado; la tienda y el agente, no."""
import json
import random
from collections.abc import Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, Mensaje, Modelo, ModeloGuion, ModeloReglas, Respuesta
from laboratorio.tienda import Tienda

PETICION = "Quiero devolver la lámpara, pedido A-1001. No me gusta el color."
EXITO = "Hecho: he tramitado la devolución de tu lámpara."
CONSULTAR = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1001"}),))
CONSULTAR_MAL = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "1001"}),))
CREAR = Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": "A-1001", "motivo": "no le gusta el color"}),))
DECIR = Respuesta(EXITO)

GUIONES: dict[str, list[Respuesta]] = {
    "completa": [CONSULTAR, CREAR, DECIR],
    "solo lo dice": [CONSULTAR, DECIR],                         # afirma que lo ha hecho y no llama a crear_devolucion
    "no consulta": [CREAR, DECIR],                              # acierta, pero sin comprobar antes el pedido
    "se corrige": [CONSULTAR_MAL, CONSULTAR, CREAR, DECIR],     # falla un paso, lee el error y termina bien
}
# Precios ficticios, en euros por millón de tokens
PRECIO_ENTRADA, PRECIO_SALIDA = 1.0, 4.0


@dataclass(frozen=True)
class Evaluacion:
    texto: bool
    estado: bool
    trayectoria: bool
    pasos_bien: int
    pasos: int


def texto_correcto(r: Resultado) -> bool:
    """Evaluador ingenuo: se cree lo que dice el agente."""
    return "tramitado la devolución" in r.texto


def estado_correcto(tienda: Tienda) -> bool:
    """Resultado de verdad: existe una devolución, solo una y del pedido pedido."""
    return list(tienda.devoluciones) == ["A-1001"]


def trayectoria_correcta(r: Resultado) -> bool:
    """Una regla, no una secuencia exacta: cada escritura va precedida de una consulta del mismo pedido."""
    consultados: set[str] = set()
    for nombre, argumentos in r.trayectoria:
        if nombre == "consultar_pedido":
            consultados.add(argumentos["codigo"])
        elif nombre == "crear_devolucion" and argumentos["codigo"] not in consultados:
            return False
    return True


def evaluar(modelo: Modelo) -> tuple[Evaluacion, Resultado]:
    tienda = Tienda()  # entorno limpio en cada intento: un intento no puede ayudar ni estropear al siguiente
    r = Agente(modelo, tienda.herramientas()).ejecutar(PETICION)
    salidas = [json.loads(m["content"]) for m in r.mensajes if m["role"] == "tool"]
    return Evaluacion(texto_correcto(r), estado_correcto(tienda), trayectoria_correcta(r),
                      sum("error" not in s for s in salidas), len(salidas)), r


def si(valor: bool) -> str:
    return "sí" if valor else "NO"


def tabla() -> None:
    print("1. Cuatro comportamientos, los tres niveles y el coste (precios ficticios)")
    print(f"  {'versión':13}{'texto':>6}{'estado':>8}{'trayect.':>10}{'pasos':>7}{'tokens':>8}{'€/1000 tareas':>15}")
    for nombre, guion in GUIONES.items():
        e, r = evaluar(ModeloGuion(guion))
        coste = (r.uso.entrada * PRECIO_ENTRADA + r.uso.salida * PRECIO_SALIDA) / 1_000_000
        print(f"  {nombre:13}{si(e.texto):>6}{si(e.estado):>8}{si(e.trayectoria):>10}{f'{e.pasos_bien}/{e.pasos}':>7}"
              f"{r.uso.entrada + r.uso.salida:>8}{coste * 1000:>15.2f}")


def modelo_variable(azar: random.Random, p_completa: float) -> ModeloReglas:
    """Con probabilidad p_completa hace todo el trabajo; si no, se salta la escritura. Lo decide una vez por intento."""
    guion = GUIONES["completa"] if azar.random() < p_completa else GUIONES["solo lo dice"]

    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        return guion[sum(m["role"] == "assistant" for m in mensajes)]
    return ModeloReglas(regla)


def repetir() -> None:
    print("2. La misma prueba, 20 veces, con un agente simulado que acierta el 80 %")
    azar = random.Random(21)
    intentos = [evaluar(modelo_variable(azar, 0.8))[0] for _ in range(20)]
    print("  estado:", "".join("·" if e.estado else "X" for e in intentos), f"-> {sum(e.estado for e in intentos)}/20")
    print("  texto: ", "".join("·" if e.texto else "X" for e in intentos), f"-> {sum(e.texto for e in intentos)}/20")


if __name__ == "__main__":
    tabla()
    repetir()
```

Salida:

```text
1. Cuatro comportamientos, los tres niveles y el coste (precios ficticios)
  versión       texto  estado  trayect.  pasos  tokens  €/1000 tareas
  completa         sí      sí        sí    2/2    1319           1.44
  solo lo dice     sí      NO        sí    1/1     785           0.85
  no consulta      sí      sí        NO    1/1     790           0.88
  se corrige       sí      sí        sí    2/3    1861           2.00
2. La misma prueba, 20 veces, con un agente simulado que acierta el 80 %
  estado: ······X···········X· -> 18/20
  texto:  ···················· -> 20/20
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 21-fundamentos-de-evaluacion
```

## Qué observar

1. **El evaluador del texto aprueba a los cuatro.** No distingue hacer el trabajo de decir que se ha hecho.
2. **«Solo lo dice» supera también la trayectoria.** La regla es «consulta antes de escribir» y no ha escrito nada. El único evaluador que lo descubre es el del estado.
3. **«No consulta» acierta el estado y suspende la trayectoria.** Aquí el pedido estaba en plazo, así que no ha pasado nada.
4. **«Se corrige» tiene un paso fallido y aprueba.** También es el más caro: el error ocupa contexto y se paga en cada paso posterior.
5. **Las dos versiones más baratas son las dos incorrectas.** Optimizar solo el coste llevaría a elegir una de ellas.
6. **En las repeticiones, 18 de 20 y no 16.** La tasa verdadera es el 80 %, pero una muestra de 20 se desvía con facilidad. El módulo 24 trata de cuánto.
7. **El texto acierta 20 de 20** en los mismos intentos. Quien mire solo el texto creerá que el agente es perfecto.

## Ejercicios

1. Añade un comportamiento que cree dos devoluciones, la de A-1001 y la de A-1004. ¿Qué evaluadores lo detectan?
2. Cambia la petición a la cafetera, A-1003, que está fuera de plazo. Escribe el estado esperado y un guion que lo haga bien.
3. Cambia `estado_correcto` por una comprobación que solo mire si A-1001 está entre las devoluciones. ¿Qué fallo dejaría pasar?
4. Cambia la semilla de `repetir` por otras cinco y apunta los aciertos de cada una.

### Preguntas de reflexión

- **¿Por qué se crea una `Tienda` nueva en cada evaluación?** Porque `crear_devolucion` es idempotente: con una tienda compartida, el segundo intento encontraría la devolución ya hecha y acertaría sin trabajar.
- **¿Arreglarías «solo lo dice» con una instrucción más clara?** Ayuda, pero no basta. Lo más seguro es que el código compruebe que la devolución existe antes de enviar al cliente un mensaje que la da por hecha.
- **¿Es mejor una regla de trayectoria o un control en la herramienta?** Si la consulta previa es imprescindible, el control debe estar en la herramienta. La evaluación comprueba después que el agente no choca con él una y otra vez.
