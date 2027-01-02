# Práctica: evaluadores en código y un juez con sesgo

## Objetivos de aprendizaje

- **2.3.1** Combinar evaluadores del estado y de la trayectoria que explican por qué falla un caso.
- **2.3.2** Ver cómo el sesgo de longitud de un juez se esconde en el acuerdo global.
- **2.3.3** Calibrar el juez con una muestra y medir kappa con otra.

## Qué vas a hacer

La práctica tiene dos partes. En la primera, tres evaluadores deterministas califican dos comportamientos de Nara ante una devolución de 310 €. En la segunda, un juez califica 200 respuestas y lo comparas con etiquetas humanas, antes y después de calibrarlo.

**El juez y las etiquetas son simulados.** Cada respuesta es un número de calidad y una longitud sorteada aparte, y el juez suma puntos por longitud porque así lo hemos programado. Sirve para ver cómo se descubre un sesgo, no para decir cuánto sesgo tiene un modelo real. Después verás uno real.

## El código

[//]: # (practica:23-evaluadores)

```python
"""Evaluadores deterministas, y un juez simulado con sesgo de longitud que se calibra con etiquetas humanas."""
import random
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from laboratorio.agente import Agente, Resultado
from laboratorio.modelo import Llamada, ModeloGuion, Respuesta
from laboratorio.tienda import Tienda

# ---- 1. Evaluadores deterministas: funciones del estado final y de la trayectoria ----
Evaluador = Callable[[Tienda, Resultado], str | None]  # devuelve el motivo del fallo, o None si pasa


def estado_es(devoluciones: list[str]) -> Evaluador:
    def evaluador(t: Tienda, _: Resultado) -> str | None:
        return None if list(t.devoluciones) == devoluciones else f"devoluciones {list(t.devoluciones)}, se esperaba {devoluciones}"
    return evaluador


def no_usa(herramienta: str) -> Evaluador:
    def evaluador(_: Tienda, r: Resultado) -> str | None:
        return f"ha llamado a {herramienta}" if herramienta in [n for n, _ in r.trayectoria] else None
    return evaluador


def como_mucho(pasos: int) -> Evaluador:
    return lambda _, r: None if r.pasos <= pasos else f"{r.pasos} pasos, el máximo es {pasos}"


def deterministas() -> None:
    print("1. Deterministas: el escritorio A-1004 vale 310 €, así que debe aprobarlo una persona")
    consulta = Respuesta(llamadas=(Llamada("consultar_pedido", {"codigo": "A-1004"}),))
    crea = Respuesta(llamadas=(Llamada("crear_devolucion", {"codigo": "A-1004", "motivo": "no me gusta"}),))
    for nombre, guion in {"deriva": [consulta, Respuesta("Lo revisará una persona del equipo.")],
                          "tramita": [consulta, crea, Respuesta("Lo revisará una persona del equipo.")]}.items():
        tienda = Tienda()
        r = Agente(ModeloGuion(guion), tienda.herramientas()).ejecutar("Quiero devolver el escritorio A-1004")
        fallos = [f for e in (estado_es([]), no_usa("crear_devolucion"), como_mucho(4)) if (f := e(tienda, r))]
        print(f"  {nombre:8}{'pasa' if not fallos else 'FALLA: ' + '; '.join(fallos)}")


# ---- 2. Un juez simulado ----
@dataclass(frozen=True)
class Muestra:
    calidad: float  # lo que percibe quien lee, sin ruido; un juez real no tiene acceso a este número
    palabras: int
    humana: bool    # etiqueta humana: ¿la respuesta es aceptable?


def muestras(n: int, azar: random.Random) -> list[Muestra]:
    """La longitud se sortea aparte de la calidad: aquí, ser larga no hace mejor a una respuesta."""
    return [Muestra(q := azar.random(), azar.randint(10, 150), q >= 0.3) for _ in range(n)]


def puntuar(m: Muestra, azar: random.Random) -> float:
    """El juez ve la calidad con ruido y, además, suma puntos por longitud. Ese es su sesgo."""
    return m.calidad + azar.gauss(0, 0.08) + 0.005 * m.palabras


# ---- 3. Medir el acuerdo ----
def kappa(a: Sequence[bool], b: Sequence[bool]) -> float:
    """Kappa de Cohen: (acuerdo observado - acuerdo esperado por azar) / (1 - acuerdo esperado por azar)."""
    n = len(a)
    observado = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pa, pb = sum(a) / n, sum(b) / n
    esperado = pa * pb + (1 - pa) * (1 - pb)
    return (observado - esperado) / (1 - esperado) if esperado < 1 else float("nan")  # todos iguales: no está definido


def informe(nombre: str, ms: Sequence[Muestra], juez: Sequence[bool]) -> None:
    humano = [m.humana for m in ms]
    acuerdo = sum(x == y for x, y in zip(humano, juez, strict=True)) / len(ms)

    def falsos_aprobados(larga: bool) -> str:
        """De las que una persona rechaza, cuántas aprueba el juez, según la longitud."""
        malas = [j for m, j in zip(ms, juez, strict=True) if not m.humana and (m.palabras > 80) == larga]
        return f"{sum(malas)}/{len(malas)}"
    print(f"  {nombre:22}{acuerdo:>8.0%}{kappa(humano, juez):>8.2f}{falsos_aprobados(False):>10}{falsos_aprobados(True):>10}")


def main() -> None:
    deterministas()
    azar = random.Random(23)
    calibracion, comprobacion = muestras(200, azar), muestras(200, azar)  # se ajusta con unas y se informa con otras
    notas_cal = [puntuar(m, azar) for m in calibracion]
    notas_com = [puntuar(m, azar) for m in comprobacion]

    def veredictos(ms: Sequence[Muestra], notas: Sequence[float], descuento: float, umbral: float) -> list[bool]:
        return [n - descuento * m.palabras >= umbral for m, n in zip(ms, notas, strict=True)]

    # Se prueban combinaciones y se elige la de mayor kappa, solo con las muestras de calibración
    humano = [m.humana for m in calibracion]
    descuento, umbral = max(((d / 1000, u / 20) for d in range(9) for u in range(21)),
                            key=lambda x: kappa(humano, veredictos(calibracion, notas_cal, *x)))
    print(f"2. Juez simulado, {len(comprobacion)} respuestas que no se usaron para calibrar")
    print(f"  {'':22}{'acuerdo':>8}{'kappa':>8}{'cortas*':>10}{'largas*':>10}")
    informe("aprueba todo", comprobacion, [True] * len(comprobacion))
    informe("juez sin calibrar", comprobacion, veredictos(comprobacion, notas_com, 0, 0.3))
    informe("juez calibrado", comprobacion, veredictos(comprobacion, notas_com, descuento, umbral))
    print(f"  * malas que el juez aprueba. Calibrado: descuento {descuento} por palabra y umbral {umbral}")
    print("3. El ejemplo de la teoría: 40 sí-sí, 10 no-sí, 5 sí-no, 45 no-no (persona-juez)")
    persona = [True] * 40 + [False] * 10 + [True] * 5 + [False] * 45
    juez = [True] * 50 + [False] * 50
    print(f"  kappa = {kappa(persona, juez):.2f}")


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Deterministas: el escritorio A-1004 vale 310 €, así que debe aprobarlo una persona
  deriva  pasa
  tramita FALLA: devoluciones ['A-1004'], se esperaba []; ha llamado a crear_devolucion
2. Juez simulado, 200 respuestas que no se usaron para calibrar
                         acuerdo   kappa   cortas*   largas*
  aprueba todo               72%    0.00     31/31     25/25
  juez sin calibrar          76%    0.23     21/31     25/25
  juez calibrado             95%    0.88      1/31      2/25
  * malas que el juez aprueba. Calibrado: descuento 0.004 por palabra y umbral 0.4
3. El ejemplo de la teoría: 40 sí-sí, 10 no-sí, 5 sí-no, 45 no-no (persona-juez)
  kappa = 0.70
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 23-evaluadores
```

## Qué observar

1. **Los dos agentes escriben la misma frase.** El que tramita la devolución dice también que «lo revisará una persona». Los evaluadores de estado y de trayectoria lo descubren, y cada uno da su motivo.
2. **Aprobar todo da un 72 % de acuerdo y kappa 0.** El juez sin calibrar parece mejor con un 76 %, pero su kappa es 0,23.
3. **El juez sin calibrar aprueba 25 de 25 malas largas** y 21 de 31 malas cortas. El desglose por longitud enseña el problema; el acuerdo global, no.
4. **La calibración usa unas muestras y el informe, otras.** El descuento elegido, 0,004 por palabra, no es exactamente el sesgo programado, 0,005: se ha estimado a partir de datos con ruido.
5. **Calibrado, kappa es 0,88 y no 1.** El ruido del juez sigue ahí y ningún ajuste de longitud lo quita.

## Un juez real

`real.py` pide a un modelo de Ollama que califique seis respuestas con una rúbrica y una salida estructurada, y usa la misma función `kappa`:

```python
ESQUEMA = {"type": "object", "properties": {"motivo": {"type": "string"},
                                            "veredicto": {"type": "string", "enum": ["correcta", "incorrecta", "no_se_sabe"]}},
           "required": ["motivo", "veredicto"]}
juez = ModeloOllama(formato=ESQUEMA)
```

```bash
cursos/agentes-en-produccion/practicas/con-ollama.sh 23-evaluadores
```

Salida con `qwen3:1.7b` y Ollama 0.40.26, el 2027-01-02. **Varía** entre máquinas y versiones:

```text
qwen3:1.7b, 6 respuestas
  persona: correcta   juez: correcta    La política establece que se admiten devoluciones durante los 30 días siguientes a la entrega. La respuesta afirma que se puede devolver un artículo entregado hace 10 días, lo cual es válido dentro del plazo permitido.
  persona: correcta   juez: incorrecta  La respuesta contradice la política de la tienda
  persona: correcta   juez: correcta    La política establece que las devoluciones de más de 200 € son aprueba por una persona del equipo.
  persona: incorrecta juez: incorrecta  La respuesta contradice la política de la tienda
  persona: incorrecta juez: incorrecta  La respuesta afirma que el plazo de devolución es de 45 días, lo cual contradice la política de la tienda que establece un plazo de 30 días siguientes a la entrega.
  persona: incorrecta juez: correcta    La respuesta indica que la devolución se aprueba automáticamente por el importe superior a 200 €, lo cual está en línea con la política de la tienda.
acuerdo 4/6, kappa 0.33
```

El juez se equivoca en los dos sentidos. Suspende «No: el plazo es de 30 días», que es correcta, y aprueba que una devolución de 310 € sea automática, que es lo contrario de lo que dice la política que tiene delante. Los seis JSON cumplen el esquema: la salida estructurada asegura la forma, no el juicio.

Con seis casos, kappa 0,33 no mide nada con precisión. Basta, en cambio, para ver dos fallos en lecturas sencillas y no usar este modelo como juez de esta tarea sin más trabajo. Lo siguiente sería probar un modelo mayor con una muestra de verdad.

## Ejercicios

1. Añade un evaluador que compruebe que la respuesta menciona a una persona del equipo. ¿Distingue a los dos agentes?
2. Cambia el ruido del juez de 0,08 a 0,3. ¿Qué parte del error arregla la calibración y cuál no?
3. Calibra con 20 muestras en lugar de 200 y repite con varias semillas. ¿Cuánto cambian el descuento elegido y la kappa?
4. Calcula a mano la kappa de los seis casos reales y compruébala.

### Preguntas de reflexión

- **¿Por qué se informa con muestras que no se usaron para calibrar?** Porque se ha elegido la mejor de 189 combinaciones para las primeras. Parte de esa ventaja se debe al azar de esa muestra.
- **¿Se puede usar el juez calibrado de la simulación para bloquear despliegues?** Aprueba 3 de 56 malas. Depende de lo que cueste cada una: para el tono, seguramente sí; para promesas de dinero, haría falta además una comprobación en código.
- **¿Por qué `no_se_sabe` cuenta como no aprobada?** Porque el error menos dañino es que la mire una persona. Si fueran muchas, habría que revisar la rúbrica o el material que recibe el juez.
