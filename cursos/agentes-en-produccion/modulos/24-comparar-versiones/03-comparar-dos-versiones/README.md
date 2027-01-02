# Comparar dos versiones

## Objetivos de aprendizaje

- **2.4.3** Comparar dos versiones con los mismos casos y decidir si la diferencia es real.

## Aprovechar que los casos son los mismos

La versión A de Nara acierta 38 de 50 casos y la B, 46 de 50. ¿Es mejor B o ha tenido suerte?

Si cada versión hubiera hecho casos distintos, parte de la diferencia podría deberse a que a una le tocaron los fáciles. Con los **mismos casos**, esa explicación desaparece. Una **comparación pareada** analiza la diferencia caso a caso, en lugar de comparar dos medias. Miller (2024) la recomienda siempre que se pueda, porque reduce el ruido sin ejecutar nada más.

## La prueba de McNemar

Coloca cada caso en una de cuatro casillas:

| | B acierta | B falla |
|---|---|---|
| **A acierta** | 36 | **2** |
| **A falla** | **10** | 2 |

Los 36 que aciertan las dos y los 2 que fallan las dos no ayudan a elegir. Solo informan los **12 casos discrepantes**: 10 a favor de B y 2 a favor de A.

La prueba parte de una hipótesis: A y B son igual de buenas. Si fuera así, cada caso discrepante caería de un lado o de otro como una moneda al aire. La pregunta es cuán raro sería un reparto de 10 a 2, o más desequilibrado, con 12 monedas:

1. Combinaciones con 0, 1 o 2 caras: C(12, 0) + C(12, 1) + C(12, 2) = 1 + 12 + 66 = 79.
2. Combinaciones totales: 2¹² = 4096.
3. Por un lado: 79 / 4096 = 0,0193.
4. Se multiplica por dos, porque B también podría haber salido peor: **p = 0,039**.

En Python son dos líneas con `math.comb`. Es la versión **exacta**, la adecuada cuando hay pocos casos discrepantes; la aproximada, con ji al cuadrado, necesita más (el NIST la aplica a partir de unos 20).

Un valor *p* de 0,039 significa: «si no hubiera diferencia, un reparto tan desequilibrado o más saldría un 3,9 % de las veces». **No** es la probabilidad de que A y B sean iguales. Con el límite habitual del 5 %, fijado antes de mirar, se rechaza la igualdad.

Recuerda que los intervalos separados de A y B se solapaban. La prueba pareada ve más porque usa más información.

```mermaid
flowchart TB
    C["📋 <b>Mismos casos</b><br/>A y B"] --> Q{"🔁 <b>¿Intentos<br/>por caso?</b>"}
    Q -->|uno| MC["🪙 <b>McNemar exacta</b><br/>casos discrepantes"]
    Q -->|varios| RE["🎲 <b>Remuestreo</b><br/>diferencias por caso"]
    MC --> D{"🚦 <b>¿Hay diferencia<br/>clara?</b>"}
    RE --> D
    D -->|sí| T["📏 <b>¿Compensa?</b><br/>tamaño, coste, categorías"]
    D -->|no| N["⚠️ <b>No concluyente</b><br/>no demuestra igualdad"]
    N --> M["➕ <b>Más casos</b><br/>o decidir por coste"]
    class C dato
    class Q,D decision
    class MC,RE accion
    class T proceso
    class N aviso
    class M proceso
```

```nodos
C:
  concepto: comparacion-pareada
Q:
  titulo: Intentos por caso
  texto: Decide el método. Lo que se cuenta en los dos es el número de casos, no el de intentos.
MC:
  concepto: prueba-de-mcnemar
RE:
  titulo: Remuestreo
  texto: Se sortean casos enteros, con repetición, y se recalcula la diferencia miles de veces.
  seccion: 24-comparar-versiones/03-comparar-dos-versiones#con-varios-intentos-remuestreo
D:
  titulo: ¿Diferencia clara?
  texto: El límite se fija antes de ver los resultados, por ejemplo p menor que 0,05 o un intervalo que no incluya el 0.
T:
  titulo: Importancia práctica
  texto: Una diferencia real puede ser demasiado pequeña para pagar lo que cuesta, o venir acompañada de una regresión.
N:
  titulo: Resultado no concluyente
  texto: Puede que no haya diferencia o que falten casos para verla.
  seccion: 24-comparar-versiones/03-comparar-dos-versiones#no-detectar-no-es-demostrar
M:
  titulo: Siguiente paso
  texto: Preparar otra prueba con más casos y un tamaño fijado de antemano. Repetir los mismos ayuda menos, y añadir tandas hasta que salga bien engaña.
```

### Qué supone la prueba

- **Casos independientes entre sí.** Cinco variantes de la misma petición cuentan como cinco y son una. Usa una por familia.
- **Un resultado de sí o no por caso y versión.** Si repites, hay que elegir de antemano un solo intento o usar el otro método.
- **Mismas condiciones.** Mismos evaluadores, mismo estado inicial y el mismo día, si depende de un servicio externo.
- **Una sola comparación.** Si pruebas 20 variantes que no mejoran nada, con un límite del 5 % y comparaciones independientes, la probabilidad de que alguna dé una diferencia «clara» por azar es 1 − 0,95²⁰ = 64 %. Como la prueba mira los dos lados, la de que alguna parezca *mejor* es 1 − 0,975²⁰ = 40 %. Confirma la ganadora con casos reservados.

## Con varios intentos: remuestreo

Con varios intentos, cada caso da una diferencia: la tasa de B menos la de A. Con 60 casos hay 60 diferencias. El **remuestreo** (*bootstrap*) estima cuánto podría variar su media:

1. Sortea 60 casos de los 60, **con repetición**: algunos salen dos veces y otros ninguna.
2. Calcula la diferencia media de ese sorteo.
3. Repítelo miles de veces y ordena los resultados.
4. El intervalo del 95 % va del percentil 2,5 al 97,5.

Lo esencial es sortear **casos enteros**, con todos sus intentos. Sortear intentos sueltos repite el error de contar 480 casos donde hay 60. También supone que los casos se parecen a los que llegarán, y con muy pocos el intervalo es poco fiable.

En la práctica da una diferencia de +16,0 puntos, con un intervalo de 11,5 a 20,8. No incluye el 0 y, a diferencia del valor *p*, dice **cuánto** mejora.

## No detectar no es demostrar

Una prueba que no encuentra diferencia puede significar dos cosas: que no la hay o que faltaban casos. Con un reparto de 8 a 4 a favor de B, *p* = 0,39. No se puede afirmar que B sea mejor. **Tampoco que sean iguales.**

La práctica lo cuantifica. Hay una mejora verdadera de 11 puntos, y se repite el experimento mil veces con cada tamaño:

| Casos | Detecta la mejora | Falsa alarma con dos versiones iguales |
|---|---|---|
| 20 | 5,5 % de las veces | 0,6 % |
| 60 | 32,0 % | 3,1 % |
| 200 | 89,1 % | 3,6 % |

Con 20 casos, una mejora notable pasa desapercibida 19 de cada 20 veces. Es la **potencia** de la prueba. Hay además un límite aritmético: con cinco casos discrepantes o menos, la prueba exacta no puede bajar de 0,05, porque el reparto más extremo, 5 a 0, da 0,0625.

Para afirmar que una versión **no es peor** hace falta otra pregunta. Decide antes qué empeoramiento tolerarías, por ejemplo 3 puntos, y comprueba que el intervalo de la diferencia queda entero por encima de −3. Si va de −9 a +7, no has demostrado nada.

## Cómo decidir

| Resultado | Decisión |
|---|---|
| Diferencia clara y de tamaño útil, sin regresiones | Adoptar B |
| Diferencia clara de un punto y B cuesta el doble | Probablemente quedarse con A |
| No concluyente, y B es más barata | Comprobar que no es peor con el margen fijado |
| No concluyente, y el cambio importa | Una prueba nueva con más casos, no más repeticiones; el número se fija antes y no se suman tandas a la prueba anterior |
| B gana en total y pierde en rechazos | No adoptar: es una regresión (módulo 25) |
| Las versiones atendieron a clientes distintos | La prueba pareada no sirve; usa un análisis de dos muestras independientes |

## El error típico

**Parar cuando sale bien.** Se ejecutan 20 casos y *p* = 0,12; se añaden 10 y *p* = 0,07; se añaden otros 10 y, con *p* = 0,048, se celebra. Mirar tras cada tanda da varias oportunidades al azar y el 5 % deja de ser un 5 %. Decide el número de casos antes de empezar.

## Puntos clave

- Con los mismos casos, compara caso a caso: hay menos ruido.
- McNemar exacta usa solo los casos discrepantes. De 10 a 2, *p* = 0,039.
- Supone casos independientes y un resultado de sí o no por caso.
- Con varios intentos, remuestrea casos enteros y da el intervalo de la diferencia.
- No detectar una diferencia no demuestra que las versiones sean iguales.
- Fija antes el límite, el número de casos y el empeoramiento que toleras.
- Una diferencia real puede no compensar.

## Referencias

- NIST, [McNemar Test](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm) y [qué son las pruebas estadísticas](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm).
- Miller, [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640), 2024, secciones 4 y 5.
- Documentación de Python, [`math.comb`](https://docs.python.org/3/library/math.html#math.comb) y [`random.choices`](https://docs.python.org/3/library/random.html#random.choices).
