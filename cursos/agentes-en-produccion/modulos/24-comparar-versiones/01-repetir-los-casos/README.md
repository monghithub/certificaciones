# Repetir los casos: pass@k y pass^k

## Objetivos de aprendizaje

- **2.4.1** Medir la variabilidad repitiendo los casos y distinguir pass@k de pass^k.

## Dos fuentes de variación

Cuando evalúas a Nara con 50 casos y sale un 84 %, ese número depende de dos azares:

- **Qué casos te han tocado.** Con otros 50 habría salido otra cifra.
- **Qué ha hecho el modelo esa vez.** Con los mismos 50 casos, mañana puede salir un 80 %.

Repetir cada caso varias veces reduce la segunda. No reduce la primera: **diez intentos de un caso siguen siendo un caso**. Esa distinción es la base de todo el módulo.

Repetir sirve, además, para responder a una pregunta que una sola pasada no puede contestar: ¿el agente falla *algunos casos* o falla *algunas veces*? Un caso que acierta 0 de 8 tiene un problema fijo, seguramente en las instrucciones o en una herramienta. Uno que acierta 5 de 8 tiene un comportamiento inestable.

## Dos métricas con nombres casi iguales

Con *k* intentos independientes de un mismo caso:

- **pass@k** es la probabilidad de que **al menos uno** tenga éxito. Crece con *k*.
- **pass^k** (se lee *pass hat k*) es la probabilidad de que **todos** tengan éxito. Baja con *k*.

Con *k* = 1 son lo mismo: la tasa de acierto por intento. Después se separan.

Para un caso con un 75 % de acierto por intento y *k* = 3:

- pass@3 = 1 − 0,25³ = **98,4 %**
- pass^3 = 0,75³ = **42,2 %**

El mismo agente, el mismo caso y dos titulares muy distintos. Por eso una cifra de este tipo sin decir cuál de las dos es no informa de nada.

Las dos hablan de *k* intentos **del mismo caso**. La probabilidad de que a un cliente le salgan bien cuatro gestiones *distintas* es otra: el producto de las tasas de esas cuatro gestiones, si son independientes.

```mermaid
flowchart TB
    C["📋 <b>Un caso</b><br/>75 % por intento"] --> N["🔁 <b>Tres intentos</b><br/>independientes"]
    N --> A["🎯 <b>pass@3: 98 %</b><br/>al menos uno acierta"]
    N --> B["🔗 <b>pass^3: 42 %</b><br/>aciertan los tres"]
    A --> UA["🧑‍💻 <b>Alguien elige</b><br/>la propuesta que funciona"]
    B --> UB["🛎️ <b>Muchos clientes</b><br/>piden lo mismo"]
    class C dato
    class N proceso
    class A,B accion
    class UA,UB decision
```

```nodos
C:
  titulo: Un caso
  texto: Cada caso tiene su propia probabilidad de acierto. La del agente es la media de todas.
N:
  titulo: Intentos independientes
  texto: Cada uno parte de un entorno limpio. Si comparten memoria, caché o una caída del servicio, dejan de ser independientes.
A:
  concepto: pass-at-k
B:
  concepto: pass-hat-k
UA:
  titulo: Cuándo interesa pass@k
  texto: Se generan varias soluciones y hay forma de saber cuál sirve, por ejemplo porque pasa las pruebas.
UB:
  titulo: Cuándo interesa pass^k
  texto: Cada cliente recibe un solo intento y la misma petición debe salir bien a todos.
```

## Cuándo interesa cada una

| Situación | Métrica | Por qué |
|---|---|---|
| Un agente propone cinco arreglos de código y las pruebas eligen | pass@5 | Basta con uno, y se reconoce |
| Nara tramita devoluciones sin revisión | pass^k | La misma petición debe salir bien a todos los clientes que la hacen |
| Un proceso nocturno puede reintentar y comprobar el resultado | pass@k, con *k* igual a los intentos permitidos | El reintento forma parte del diseño |
| Informar de una tasa general y comparar versiones | La tasa por intento (*k* = 1) | Es la más fácil de interpretar |

pass^k se propuso en el trabajo de τ-bench, precisamente para agentes de atención al cliente. Su mejor agente superaba el 60 % por intento en la tienda simulada y bajaba de un 25 % al exigir ocho aciertos de ocho.

**Cuándo no usar pass@k:** si nadie puede saber cuál de los intentos es el bueno. Cinco respuestas de las que una es correcta no ayudan al cliente que las recibe. En ese caso, usa la tasa por intento o pass^k.

## Calcularlo bien

El atajo habitual es elevar la tasa global a *k*. **Da un resultado erróneo** en cuanto hay casos fáciles y difíciles. Compara dos agentes con la misma tasa, el 50 %:

| | Agente X | Agente Y |
|---|---|---|
| Comportamiento | La mitad de los casos, el 100 %; la otra mitad, el 0 % | Todos los casos, el 50 % |
| Tasa por intento | 50 % | 50 % |
| pass^4 | **50 %** | 0,5⁴ = **6 %** |
| pass@4 | **50 %** | 1 − 0,5⁴ = **94 %** |

X es un agente constante con una carencia concreta. Y es una moneda al aire. La tasa no los distingue; pass^k sí.

Hay que calcular **caso a caso y después promediar**. Si un caso se ha intentado *n* veces y ha acertado *c*, los autores de τ-bench dan estos estimadores sin sesgo, donde C(a, b) son las combinaciones de *a* elementos tomados de *b* en *b*:

- pass^k = media de C(c, k) / C(n, k)
- pass@k = 1 − media de C(n − c, k) / C(n, k)

Con *n* = 8 intentos, *c* = 6 aciertos y *k* = 2: pass^2 = C(6, 2) / C(8, 2) = 15 / 28 = **53,6 %**, y pass@2 = 1 − C(2, 2) / C(8, 2) = 1 − 1/28 = **96,4 %**. En Python es `math.comb`. Hace falta *n* ≥ *k*: con tres intentos no se puede estimar pass^8 de esta forma.

En la práctica, un agente simulado con un 61,7 % por intento tiene un pass^8 del 31,7 %. El atajo habría dicho 2,1 %.

## Cuántas repeticiones

Depende de para qué:

- **Para afinar la tasa media**, pocas. En un ejemplo de Miller (2024), con aciertos de sí o no y casos de todas las dificultades por igual, dos intentos por caso reducen la varianza un tercio y cuatro, la mitad. Infinitos la reducirían dos tercios como mucho, porque queda la variación entre casos. A partir de ahí conviene gastar en casos nuevos.
- **Para estimar pass^k**, al menos *k*, y mejor más.
- **Para una acción crítica**, tantas como haga falta para acotar el riesgo (lección siguiente).

## El error típico

**Contar los intentos como casos.** Con 60 casos y 8 intentos hay 480 resultados, y es fácil escribir «*n* = 480». Los ocho intentos de un caso se parecen entre sí, así que no aportan la información de ocho casos. El resultado es un intervalo falsamente estrecho y mejoras que no existen.

El error contrario es **repetir hasta que salga bien** y apuntar solo esa vez. Eso es pass@k presentado como si fuera la tasa por intento. Se fija el número de repeticiones antes de empezar y se informa de todas.

## Puntos clave

- Repetir reduce el azar del modelo, no el de la elección de los casos.
- pass@k: al menos un éxito. pass^k: todos con éxito. Con *k* = 1 coinciden.
- Usa pass@k cuando se puede reconocer y elegir el intento bueno; pass^k cuando cada intento llega a alguien.
- Calcula por caso y promedia. Elevar la tasa global a *k* falla si los casos tienen dificultades distintas.
- Pocas repeticiones y más casos suele ser el mejor reparto del presupuesto.
- Fija *k* antes de ejecutar e informa de todos los intentos.

## Referencias

- Yao y otros, [τ-bench](https://arxiv.org/abs/2406.12045), 2024: definición de pass^k y estimadores.
- Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), 2024, sección 3.1, sobre las repeticiones.
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): cuándo usar cada métrica (consultado el 2027-01-02).
