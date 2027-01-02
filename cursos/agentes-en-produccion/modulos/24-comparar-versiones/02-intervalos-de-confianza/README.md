# Intervalos de confianza

## Objetivos de aprendizaje

- **2.4.2** Calcular un intervalo de confianza para una tasa de acierto.

## Por qué una tasa sola no basta

«Nara acierta el 84 %» puede significar 42 de 50 u 840 de 1000. Lo que interesa no es cuánto acertó en esos casos, sino **cuánto acertará en peticiones parecidas**. Los casos evaluados son una muestra, y una muestra pequeña se desvía con facilidad.

Un **intervalo de confianza** acompaña la tasa con un rango. «84 %, con un intervalo del 95 % de 71,5 % a 91,7 %» dice mucho más: la tasa verdadera podría ser perfectamente un 75 %.

Su significado exacto se presta a confusión. El 95 % describe **el método**: si repitieras la evaluación muchas veces con casos nuevos, alrededor del 95 % de los intervalos contendría la tasa verdadera. No dice que haya un 95 % de probabilidad de que la tasa esté en *este* intervalo, ni que el 95 % de los casos futuros caiga dentro.

## El intervalo de Wilson

La fórmula que aparece en muchos sitios es *p* ± 1,96 · √(*p*(1 − *p*)/*n*). Falla justo donde más se usa con agentes: pocos casos y tasas altas. Con 20 aciertos de 20 da un intervalo de 100 % a 100 %, como si veinte casos bastaran para demostrar la perfección.

El **intervalo de Wilson** corrige ese problema. El manual de estadística del NIST lo describe y destaca que su validez no depende mucho de *n* ni de *p*, y que su límite inferior no puede ser negativo. Con 20 de 20 da **de 83,9 % a 100 %**.

Con *p* = aciertos / *n* y *z* = 1,96 para el 95 %:

> centro = (*p* + *z*² / 2*n*) / (1 + *z*² / *n*)
>
> radio = *z* · √( *p*(1 − *p*)/*n* + *z*² / 4*n*² ) / (1 + *z*² / *n*)

### Ejemplo resuelto: 42 de 50

1. *p* = 0,84, *n* = 50 y *z*² = 3,84.
2. Denominador: 1 + 3,84/50 = 1,0768.
3. Centro: (0,84 + 3,84/100) / 1,0768 = 0,8784 / 1,0768 = 0,8158.
4. Dentro de la raíz: 0,84 × 0,16 / 50 + 3,84 / 10 000 = 0,002688 + 0,000384 = 0,003072. Su raíz es 0,05543.
5. Radio: 1,96 × 0,05543 / 1,0768 = 0,1009.
6. Intervalo: de 0,8158 − 0,1009 a 0,8158 + 0,1009, es decir, **de 71,5 % a 91,7 %**.

El intervalo no es simétrico alrededor del 84 %: está desplazado hacia el 50 %. No es un error, es lo que evita que se salga del 100 %.

| Aciertos | Tasa | Wilson del 95 % |
|---|---|---|
| 8 de 10 | 80 % | de 49,0 % a 94,3 % |
| 80 de 100 | 80 % | de 71,1 % a 86,7 % |
| 800 de 1000 | 80 % | de 77,4 % a 82,4 % |

Para reducir la anchura a la mitad hacen falta unas cuatro veces más casos.

## Cero fallos no es riesgo cero

Nara no ha tramitado ninguna devolución prohibida en 60 casos independientes. Con 0 de 60, el límite superior de Wilson es el **6,0 %**: los datos son compatibles con que lo haga en una de cada 17 peticiones de ese tipo. Con 0 de 300, el límite baja al 1,3 %.

Hay dos consecuencias. La primera es que una prohibición importante no puede depender solo de la evaluación: necesita un control en el código. La segunda es que se debe informar con el denominador, «0 de 60», y no con «0 %».

## Qué hacer con varios intentos por caso

Wilson supone que cada resultado es **independiente**. Un caso con un solo intento cumple la condición si los casos no son variantes unos de otros. Ocho intentos del mismo caso no la cumplen.

```mermaid
flowchart TB
    R["📊 <b>Resultados</b><br/>60 casos, 8 intentos"] --> Q{"🔁 <b>¿Un dato por<br/>caso?</b>"}
    Q -->|un intento| W["📐 <b>Wilson</b><br/>n = número de casos"]
    Q -->|varios intentos| M["🧮 <b>Media de cada caso</b><br/>60 números entre 0 y 1"]
    M --> E["📏 <b>Error estándar</b><br/>de esas 60 medias"]
    Q -->|juntarlo todo| X["⚠️ <b>Wilson con n = 480</b><br/>demasiado estrecho"]
    class R dato
    class Q decision
    class W,E accion
    class M proceso
    class X aviso
```

```nodos
R:
  titulo: Resultados en bruto
  texto: Una tabla con una fila por caso y una columna por intento.
Q:
  titulo: La pregunta clave
  texto: Cuántos datos independientes hay. Es el número de casos o, si hay variantes, el número de familias.
W:
  concepto: intervalo-de-wilson
M:
  titulo: Media por caso
  texto: Cada caso aporta un solo dato, por ejemplo 6 de 8 = 0,75.
E:
  titulo: Error estándar
  texto: Desviación típica de las medias dividida entre la raíz del número de casos. El intervalo es la media más y menos 1,96 veces ese valor.
X:
  titulo: El error
  texto: Trata 480 intentos como 480 casos. El intervalo sale estrecho y falla mucho más de lo que promete.
```

La solución que recomienda Miller (2024) es usar la **media de cada caso** como dato y calcular el error estándar con esas medias: su desviación típica dividida entre √(número de casos). Si además hay familias de casos parecidos, se agrupa por familia; el artículo muestra pruebas conocidas en las que no hacerlo daba errores estándar más de tres veces menores que los correctos.

La práctica comprueba las dos opciones en mil evaluaciones simuladas. El intervalo por casos contiene la tasa verdadera el **95,1 %** de las veces. El que junta los 480 intentos, el **65,8 %**: promete un 95 y falla una de cada tres.

## Cuál usar

| Datos | Método |
|---|---|
| Un resultado de sí o no por caso independiente | Wilson |
| Varios intentos por caso | Error estándar de las medias por caso |
| Variantes de un mismo problema | Agrupar por familia y usar las medias por familia |
| Una estimación complicada, como un percentil o un cociente | Remuestreo (*bootstrap*) de casos enteros |
| Muy pocos casos, por debajo de 20 | Wilson, y contar con un intervalo enorme; mejor, escribir más casos |

**Cuándo no usar el error estándar de las medias:** con muy pocos casos o si casi todos aciertan el 100 %, porque su aproximación falla igual que la fórmula clásica. Como alternativa, usa Wilson con un solo intento por caso.

Ninguno de estos intervalos corrige una muestra mala. Si los casos no se parecen a lo que piden los clientes, el intervalo será estrecho y estará en el sitio equivocado.

## El error típico

**Comparar dos versiones mirando si sus intervalos se solapan.** Con 38 y 46 aciertos de 50, los intervalos van de 62,6 % a 85,7 % y de 81,2 % a 96,9 %. Se solapan, y mucha gente concluye que no hay diferencia. Pero las dos versiones han hecho los mismos casos, y esa información no está en los intervalos. La lección siguiente la aprovecha, y con estos mismos números llega a otra conclusión.

## Puntos clave

- Una tasa se publica con el número de casos y su intervalo.
- El 95 % describe cuántas veces acierta el método, no la probabilidad de un intervalo concreto.
- Wilson funciona con pocos casos y tasas extremas; la fórmula clásica, no.
- 42 de 50 es «84 %, de 71,5 % a 91,7 %».
- Cero fallos en 60 casos deja abierta una tasa de hasta el 6 %.
- Los intentos de un mismo caso no son independientes: usa la media por caso.

## Referencias

- NIST, [Confidence intervals](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), sección 7.2.4.1 del manual de estadística.
- Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), 2024.
- Documentación de Python, [`statistics`](https://docs.python.org/3/library/statistics.html), con `NormalDist` para obtener *z*.
