# Práctica: la ficha de decisión

## Objetivos de aprendizaje

- **1.1.1** Distinguir una llamada única, un flujo de trabajo y un agente por quién decide los pasos.
- **1.1.2** Valorar si un agente compensa por su coste, su latencia y su riesgo.
- **1.1.3** Definir el alcance y los criterios de éxito de un agente antes de construirlo.

## Qué vas a hacer

Vas a resolver las mismas 2000 consultas con una llamada única, con un flujo y con un agente, y a elegir con un criterio fijado de antemano: al menos un 90 % de acierto, 5 segundos como máximo de media y, entre las que cumplan, la más barata.

**El modelo es simulado.** No mide la calidad de ningún modelo real. Los supuestos son estos y están al principio del programa:

- Cada decisión del modelo falla con una probabilidad fija (3 % o 1 %).
- Cada llamada tarda 0,6 segundos más 0,02 por token generado. Las herramientas no cuentan.
- Los precios son ficticios: 1 € por millón de tokens de entrada y 4 € por millón de salida.
- El flujo no tiene ruta para las consultas mixtas, y el agente pide los datos de uno en uno. Si los pidiera todos en un paso, gastaría menos (módulo 15).

Las mezclas de consultas y los dos valores de fallo **están elegidos** para que cada escenario acabe en una decisión distinta. La práctica enseña cómo cambia la decisión con los supuestos, no qué opción suele ganar.

Los tokens, en cambio, se cuentan sobre los mensajes que envía cada opción, con la aproximación de cuatro caracteres por token del laboratorio.

[//]: # (practica:11-cuando-usar-un-agente)

```python
"""Ficha de decisión: las mismas consultas resueltas con una llamada, con un flujo y con un agente.

El modelo es simulado. Los supuestos (fallo por decisión, segundos y precios) están a la vista para poder cambiarlos."""
import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente
from laboratorio.modelo import Llamada, Mensaje, ModeloReglas, Respuesta, Uso
from laboratorio.tienda import POLITICAS, Tienda

SEG_LLAMADA, SEG_TOKEN = 0.6, 0.02        # espera fija por llamada y por token generado
PRECIO_ENTRADA, PRECIO_SALIDA = 1.0, 4.0  # euros FICTICIOS por millón de tokens


@dataclass(frozen=True)
class Caso:
    tipo: str
    texto: str
    datos: tuple[Llamada, ...]  # lo que hay que consultar para responder bien


def pedido(codigo: str) -> Llamada:
    return Llamada("consultar_pedido", {"codigo": codigo})


def politica(tema: str) -> Llamada:
    return Llamada("buscar_politica", {"tema": tema})


CASOS = {c.tipo: c for c in (
    Caso("politica", "¿Cuánto tarda el envío?", (politica("envios"),)),
    Caso("estado", "¿Dónde está mi pedido A-1002?", (pedido("A-1002"),)),
    Caso("devolucion", "¿Puedo devolver el pedido A-1003?", (pedido("A-1003"), politica("devoluciones"))),
    Caso("mixta", "Devuelvo el A-1001 o uso la garantía, lo que convenga. ¿Y el A-1002 tuvo envío gratis?",
         (pedido("A-1001"), politica("devoluciones"), politica("garantia"), pedido("A-1002"), politica("envios"))),
)}
# El flujo solo conoce los caminos que alguien ha programado: no hay ninguno para «mixta».
RUTAS = {t: CASOS[t].datos for t in ("politica", "estado", "devolucion")}
RESPUESTA = Respuesta("Respuesta al cliente, redactada con los datos que se han consultado. " * 2)

Resultado = tuple[bool, int, Uso]  # acierto, llamadas al modelo y consumo
Falla = Callable[[], bool]         # se consulta en cada decisión del modelo: ¿sale mal?


def llamada_unica(caso: Caso, falla: Falla) -> Resultado:
    """Una llamada con todas las políticas en las instrucciones. No puede consultar pedidos."""
    mensajes: list[Mensaje] = [{"role": "system", "content": "Eres Nara. Políticas: " + " ".join(POLITICAS.values())},
                               {"role": "user", "content": caso.texto}]
    r = ModeloReglas(lambda _: RESPUESTA).responder(mensajes)
    sabe = all(d.nombre == "buscar_politica" for d in caso.datos)
    return sabe and not falla(), 1, r.uso


def flujo(caso: Caso, falla: Falla) -> Resultado:
    """Clasificar (modelo), consultar (código) y redactar (modelo)."""
    tipo = caso.tipo if caso.tipo in RUTAS else "politica"  # «mixta» no tiene ruta: cae en una que no le corresponde
    if falla():                                             # error al clasificar: acaba en otra ruta
        tipo = next(t for t in RUTAS if t != tipo)
    clasificar = ModeloReglas(lambda _: Respuesta(tipo)).responder(
        [{"role": "user", "content": f"Clasifica en {', '.join(RUTAS)}: {caso.texto}"}])
    herramientas = {h.nombre: h for h in Tienda().herramientas()}
    datos = [str(herramientas[d.nombre].ejecutar(d.argumentos)) for d in RUTAS[tipo]]
    redactar = ModeloReglas(lambda _: RESPUESTA).responder(
        [{"role": "system", "content": "Eres Nara. Responde solo con estos datos: " + " ".join(datos)},
         {"role": "user", "content": caso.texto}])
    acierto = RUTAS[tipo] == caso.datos and not falla()
    return acierto, 2, clasificar.uso + redactar.uso


def agente(caso: Caso, falla: Falla) -> Resultado:
    """El modelo decide cada paso. Su fallo simulado es responder antes de tener todos los datos."""
    def regla(mensajes: Sequence[Mensaje]) -> Respuesta:
        hechos = sum(m["role"] == "tool" for m in mensajes)
        if hechos == len(caso.datos) or falla():
            return RESPUESTA
        return Respuesta(llamadas=(caso.datos[hechos],))
    r = Agente(ModeloReglas(regla), Tienda().herramientas()).ejecutar(caso.texto)
    return len(r.trayectoria) == len(caso.datos) and not falla(), r.pasos, r.uso


def medir(opcion: Callable[[Caso, Falla], Resultado], casos: Sequence[Caso], p_fallo: float) -> tuple[float, float, float]:
    """Devuelve acierto, segundos por consulta y euros ficticios por cada 1000 consultas."""
    azar = random.Random(11)
    resultados = [opcion(c, lambda: azar.random() < p_fallo) for c in casos]
    n = len(casos)
    segundos = sum(k * SEG_LLAMADA + u.salida * SEG_TOKEN for _, k, u in resultados) / n
    euros = sum(u.entrada * PRECIO_ENTRADA + u.salida * PRECIO_SALIDA for _, _, u in resultados) / 1e6 / n * 1000
    return sum(ok for ok, _, _ in resultados) / n, segundos, euros


def main() -> None:
    exigido, limite = 0.90, 5.0
    print(f"Criterio fijado antes de medir: acierto >= {exigido:.0%} y <= {limite:.0f} s; gana la opción más barata")
    habituales, variadas = (40, 45, 13, 2), (15, 25, 20, 40)
    for nombre, pesos, p_fallo in (("habituales", habituales, 0.03), ("variadas", variadas, 0.03), ("variadas", variadas, 0.01)):
        casos = random.Random(7).choices(list(CASOS.values()), pesos, k=2000)
        print(f"\nConsultas {nombre}: {', '.join(f'{t} {p} %' for t, p in zip(CASOS, pesos))}. Fallo por decisión: {p_fallo:.0%}")
        print(f"  {'opción':14}{'acierto':>8}{'segundos':>10}{'€/1000':>8}  cumple")
        validas = {}
        for opcion in (llamada_unica, flujo, agente):
            acierto, segundos, euros = medir(opcion, casos, p_fallo)
            cumple = acierto >= exigido and segundos <= limite
            if cumple:
                validas[opcion.__name__] = euros
            print(f"  {opcion.__name__:14}{acierto:>8.1%}{segundos:>10.2f}{euros:>8.2f}  {'sí' if cumple else 'no'}")
        print("  decisión:", min(validas, key=validas.__getitem__) if validas else "ninguna cumple")


if __name__ == "__main__":
    main()
```

Salida:

```text
Criterio fijado antes de medir: acierto >= 90% y <= 5 s; gana la opción más barata

Consultas habituales: politica 40 %, estado 45 %, devolucion 13 %, mixta 2 %. Fallo por decisión: 3%
  opción         acierto  segundos  €/1000  cumple
  llamada_unica    40.8%      1.30    0.25  no
  flujo            92.7%      1.94    0.24  sí
  agente           93.7%      2.20    1.01  sí
  decisión: flujo

Consultas variadas: politica 15 %, estado 25 %, devolucion 20 %, mixta 40 %. Fallo por decisión: 3%
  opción         acierto  segundos  €/1000  cumple
  llamada_unica    16.0%      1.30    0.26  no
  flujo            57.6%      1.94    0.26  no
  agente           88.8%      3.30    1.95  no
  decisión: ninguna cumple

Consultas variadas: politica 15 %, estado 25 %, devolucion 20 %, mixta 40 %. Fallo por decisión: 1%
  opción         acierto  segundos  €/1000  cumple
  llamada_unica    16.4%      1.30    0.26  no
  flujo            60.3%      1.94    0.26  no
  agente           97.2%      3.42    2.05  sí
  decisión: agente
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 11-cuando-usar-un-agente
```

El script lo ejecuta en un contenedor sin red y compara la salida con la guardada.

## Qué observar

1. **Con consultas habituales gana el flujo.** Acierta un 92,7 %, un punto menos que el 93,7 % del agente, pero los dos superan el 90 % exigido y el flujo cuesta unas cuatro veces menos (0,24 frente a 1,01). Aquí ese punto no paga el agente.
2. **La llamada única acierta casi lo mismo que pesan las preguntas de política** (40,8 % con un 40 % de esas consultas). No le falta inteligencia: le faltan los datos de los pedidos.
3. **Con consultas variadas, el flujo se hunde.** Su 57,6 % es consecuencia directa de un supuesto: no tiene ruta para el 40 % de consultas mixtas. Reducir el fallo por decisión al 1 % solo lo sube al 60,3 %: el problema es la ruta que falta, no el modelo.
4. **El agente se queda en el 88,8 % y no cumple.** Las consultas mixtas exigen cinco consultas y una respuesta, así que acumulan seis decisiones: 0,97⁶ = 83,3 %. Con un 1 % de fallo por decisión pasa al 97,2 % y es la única opción válida.
5. **«Ninguna cumple» es un resultado útil.** Las salidas son reducir el alcance, mejorar las herramientas o traspasar las consultas mixtas a una persona. Bajar el umbral del 90 % después de ver la tabla no es una de ellas.

## Ejercicios

1. Añade al flujo una ruta para las consultas mixtas. ¿Qué acierto obtiene con consultas variadas? ¿Qué pasaría si hubiera veinte tipos de consulta mixta en lugar de uno?
2. Añade una cuarta opción: un flujo que pase al agente las consultas que no sabe clasificar. Compara su coste con el del agente.
3. Busca, cambiando `p_fallo`, a partir de qué valor el agente cumple el 90 % con consultas variadas.

### Preguntas de reflexión

- **¿Por qué el acierto de la llamada única no llega a cero en las consultas variadas?** Porque un 15 % son preguntas sobre políticas, que sí están en sus instrucciones.
- **¿Qué le falta a esta simulación para parecerse a la realidad?** Entre otras cosas, que los fallos dependan de la dificultad de cada caso, que el agente corrija algunos errores, que un fallo al tramitar una devolución pese más que uno al informar y que se mida la espera de los peores casos, no solo la media.
- **¿Servirían estas cifras para decidir en un proyecto?** No. Sirve el método: mismos casos, criterio previo y comparación con la opción más sencilla. Las cifras hay que medirlas con tu modelo y tus consultas.
