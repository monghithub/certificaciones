# Práctica: lo que cuesta y lo que tarda Nara

## Objetivos de aprendizaje

- **3.2.1** Comparar el coste por ejecución con el coste por tarea resuelta.
- **3.2.2** Medir el efecto de la caché de prefijo y del enrutado.
- **3.2.3** Calcular percentiles y comprobar qué se gana con lecturas en paralelo.

## Qué vas a hacer

Simular 2000 tareas con cinco planes: modelo grande sin caché, con caché y con la caché rota por poner la hora al principio; modelo pequeño; y enrutado entre los dos. Las tareas y el azar son los mismos en todos los planes, así que las diferencias se deben al plan.

**Todo es inventado**: precios, velocidades y tasas de acierto. La práctica no dice qué modelo es mejor. Enseña a hacer la cuenta y a ver de qué depende el resultado.

## El código

[//]: # (practica:32-coste-y-latencia)

```python
"""Coste por tarea resuelta y percentiles de latencia, con caché de prefijo y enrutado. Modelo, tiempos y precios inventados."""
import math
import random
from collections.abc import Sequence
from dataclasses import dataclass, replace

TAREAS = 2000
PREFIJO = 3000        # tokens fijos: definiciones de herramientas e instrucciones
VIDA_CACHE = 300.0    # segundos que dura una entrada de la caché desde su último uso
COSTE_FALLO = 3.0     # € de que una persona atienda lo que el agente no resuelve
LECTURA, ESCRITURA = 0.2, 1.2  # un token leído de la caché cuesta el 20 % de uno normal; guardarlo, el 120 %


@dataclass(frozen=True)
class Precio:
    entrada: float          # € por millón de tokens
    salida: float
    tokens_segundo: float   # velocidad al generar
    pasos: int              # el modelo pequeño da más rodeos
    acierto: tuple[float, float]  # probabilidad de resolver una tarea fácil y una difícil


MODELOS = {"grande": Precio(4.0, 20.0, 80, 4, (0.97, 0.92)),
           "pequeño": Precio(0.8, 4.0, 160, 5, (0.96, 0.45))}


@dataclass(frozen=True)
class Plan:
    nombre: str
    modelo: str = "grande"     # "grande", "pequeño" o "enrutado"
    cache: bool = False
    prefijo_estable: bool = True


@dataclass(frozen=True)
class Ejecucion:
    coste: float
    segundos: float
    resuelta: bool


def percentil(valores: Sequence[float], p: float) -> float:
    """Percentil por rango más cercano: el menor valor que deja al menos un p % de los datos en él o por debajo."""
    return sorted(valores)[max(0, math.ceil(p / 100 * len(valores)) - 1)]


def ejecutar(plan: Plan, tarea: int, llegada: float, ultimo_uso: dict[str, float]) -> Ejecucion:
    azar = random.Random(f"tarea-{tarea}")  # mismas tareas y mismo azar en todos los planes: la comparación es pareada
    dificil = azar.random() < 0.2
    suerte, acierta_enrutador = azar.random(), azar.random() < 0.95
    modelo = plan.modelo
    if modelo == "enrutado":
        modelo = "grande" if dificil == acierta_enrutador else "pequeño"
    m = MODELOS[modelo]
    en_cache = PREFIJO if llegada - ultimo_uso.get(modelo, -math.inf) <= VIDA_CACHE else 0
    coste, segundos, contexto = 0.0, 0.0, PREFIJO + 100
    for _ in range(m.pasos):
        if not plan.cache:
            nuevos, entrada = contexto, contexto
        else:
            leidos = en_cache if plan.prefijo_estable else 0
            nuevos = contexto - leidos
            entrada = leidos * LECTURA + nuevos * ESCRITURA
        salida = azar.randint(60, 180)
        coste += (entrada * m.entrada + salida * m.salida) / 1e6
        cola = azar.lognormvariate(0, 0.9) * 0.3  # espera en el proveedor: casi siempre corta, a veces muy larga
        segundos += cola + nuevos / 8000 + salida / m.tokens_segundo + azar.uniform(0.1, 0.4)
        en_cache = contexto                       # el siguiente paso reutiliza todo lo anterior
        contexto += salida + 250                  # la respuesta y el resultado de la herramienta se suman al historial
    ultimo_uso[modelo] = llegada + segundos
    return Ejecucion(coste, segundos, suerte < m.acierto[dificil])


def simular(plan: Plan) -> list[Ejecucion]:
    azar, ahora, ultimo_uso, salida = random.Random(32), 0.0, {}, []
    for i in range(TAREAS):
        ahora += azar.expovariate(1 / 60)  # una tarea por minuto, de media
        salida.append(ejecutar(plan, i, ahora, ultimo_uso))
    return salida


def paralelo() -> None:
    """Dos lecturas independientes, una tras otra o a la vez: a la vez, solo cuenta la más lenta."""
    azar = random.Random(5)
    pares = [(azar.lognormvariate(-0.9, 0.6), azar.lognormvariate(-0.9, 0.6)) for _ in range(TAREAS)]
    for nombre, t in (("en serie", [a + b for a, b in pares]), ("a la vez", [max(p) for p in pares])):
        print(f"   {nombre}: p50 {percentil(t, 50):.2f} s, p95 {percentil(t, 95):.2f} s")


def main() -> None:
    base = Plan("grande, sin caché")
    planes = [base, replace(base, nombre="grande, con caché", cache=True),
              replace(base, nombre="grande, hora al principio", cache=True, prefijo_estable=False),
              Plan("pequeño, con caché", "pequeño", True), Plan("enrutado, con caché", "enrutado", True)]
    print("1. Coste por tarea, en € inventados")
    print(f"   {'plan':<26}{'ejecución':>10}{'resueltas':>11}{'modelo/res.':>13}{'total/res.':>12}")
    resultados = {p.nombre: simular(p) for p in planes}
    for nombre, es in resultados.items():
        gasto, resueltas = sum(e.coste for e in es), sum(e.resuelta for e in es)
        total = gasto + (TAREAS - resueltas) * COSTE_FALLO
        print(f"   {nombre:<26}{gasto / TAREAS:>10.4f}{resueltas / TAREAS:>11.1%}{gasto / resueltas:>13.4f}{total / resueltas:>12.3f}")
    g, e = resultados["grande, con caché"], resultados["enrutado, con caché"]
    ahorro = sum(x.coste for x in g) - sum(x.coste for x in e)
    fallos_de_mas = sum(x.resuelta for x in g) - sum(x.resuelta for x in e)
    print(f"   enrutar ahorra {ahorro:.2f} € de modelo y suma {fallos_de_mas} fallos: el gasto total baja si cada fallo cuesta menos de "
          f"{ahorro / fallos_de_mas:.2f} €")
    print("2. Latencia de la ejecución, en segundos simulados")
    print(f"   {'plan':<26}{'media':>8}{'p50':>8}{'p95':>8}{'p99':>8}")
    for nombre, es in resultados.items():
        t = [e.segundos for e in es]
        print(f"   {nombre:<26}{sum(t) / len(t):>8.2f}{percentil(t, 50):>8.2f}{percentil(t, 95):>8.2f}{percentil(t, 99):>8.2f}")
    print("3. Dos herramientas de lectura en el mismo paso")
    paralelo()


if __name__ == "__main__":
    main()
```

Salida:

```text
1. Coste por tarea, en € inventados
   plan                       ejecución  resueltas  modelo/res.  total/res.
   grande, sin caché             0.0680      95.5%       0.0712       0.211
   grande, con caché             0.0262      95.5%       0.0274       0.167
   grande, hora al principio     0.0797      95.5%       0.0834       0.223
   pequeño, con caché            0.0067      84.9%       0.0079       0.544
   enrutado, con caché           0.0122      94.5%       0.0129       0.186
   enrutar ahorra 27.92 € de modelo y suma 20 fallos: el gasto total baja si cada fallo cuesta menos de 1.40 €
2. Latencia de la ejecución, en segundos simulados
   plan                         media     p50     p95     p99
   grande, sin caché            10.62   10.49   12.93   14.27
   grande, con caché             8.95    8.81   11.25   12.57
   grande, hora al principio    10.62   10.49   12.93   14.27
   pequeño, con caché            7.44    7.27    9.70   11.17
   enrutado, con caché           7.83    7.59   10.41   12.01
3. Dos herramientas de lectura en el mismo paso
   en serie: p50 0.89 s, p95 1.84 s
   a la vez: p50 0.58 s, p95 1.33 s
```

[//]: # (/practica)

## Ejecutarlo

```bash
cursos/agentes-en-produccion/practicas/ejecutar.sh 32-coste-y-latencia
```

## Qué observar

1. **La caché baja el coste de 0,0680 a 0,0262 €** por ejecución sin tocar la calidad. También baja la espera: el p50 pasa de 10,49 a 8,81 segundos, porque se procesa menos entrada.
2. **La hora al principio la anula** y sale más cara que no usarla, porque se paga por guardar algo que nadie reutiliza.
3. **El pequeño gana en coste por ejecución y en modelo por tarea resuelta, y pierde en el total.** La diferencia son los fallos que atiende una persona.
4. **Enrutar tampoco gana aquí:** ahorra 27,92 € de modelo y suma 20 fallos. El programa calcula el punto de equilibrio del gasto total: 27,92 / 20 = 1,40 € por fallo. Si comparas el coste por tarea resuelta, el límite baja a 1,31 €, porque el mismo gasto se divide entre menos aciertos.
5. **El p99 está lejos del p50** en todos los planes. Viene de la espera en el proveedor, que es casi siempre corta y a veces muy larga.

## Con un modelo real

`real.py` mide la caché de prefijo de Ollama. Manda tres preguntas con las mismas normas delante y la hora detrás, y otras tres con la hora delante:

```bash
cursos/agentes-en-produccion/practicas/con-ollama.sh 32-coste-y-latencia
```

Una ejecución con `qwen3:1.7b` en Ollama 0.40.26, el 2027-01-02, sin GPU. Los tiempos varían en cada máquina:

```text
prefijo estable
  petición 1: 977 tokens de entrada, 3 de la caché, 15867 ms en procesar la entrada
  petición 2: 973 tokens de entrada, 947 de la caché, 779 ms en procesar la entrada
  petición 3: 977 tokens de entrada, 947 de la caché, 828 ms en procesar la entrada
hora al principio
  petición 1: 977 tokens de entrada, 3 de la caché, 11080 ms en procesar la entrada
  petición 2: 973 tokens de entrada, 12 de la caché, 9182 ms en procesar la entrada
  petición 3: 977 tokens de entrada, 12 de la caché, 9084 ms en procesar la entrada
```

Las normas son las mismas en los dos casos. Solo cambia dónde está la hora: con ella delante, la caché acierta 12 tokens y la entrada tarda unas once veces más.

## Ejercicios

1. Cambia `COSTE_FALLO` a 1 € y a 10 €. ¿Qué plan gana en cada caso?
2. Sube a 0,98 la fiabilidad del enrutador (ahora es 0,95). ¿Basta para que enrutar compense con 3 € por fallo? Busca qué otro dato de `MODELOS` lo impide.
3. Aumenta el tiempo entre tareas a 20 minutos de media. ¿Qué le pasa al ahorro de la caché? ¿Por qué no desaparece?
4. Añade una columna con el p95 del coste por ejecución.

### Preguntas de reflexión

- **¿Por qué usar las mismas tareas en todos los planes?** Porque así la diferencia se debe al plan y no a que a uno le tocaran tareas más fáciles. Es la comparación pareada del módulo 24.
- **¿Qué falta en este cálculo para decidir en una empresa?** El coste real de un fallo, que no es igual en una consulta que en una devolución, y los gastos fijos: evaluación, operación y personas.
- **¿Serviría la caché si cada cliente tuviera sus propias instrucciones?** Dentro de una conversación, sí. Entre clientes, solo para la parte común que esté delante.
