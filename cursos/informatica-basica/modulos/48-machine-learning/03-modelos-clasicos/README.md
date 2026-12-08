# Modelos clásicos

## Objetivos de aprendizaje

- **3.1** Explicar cómo predicen la regresión lineal y la logística, y leer sus coeficientes.
- **3.2** Distinguir un árbol de decisión, un random forest y un gradient boosting, y saber qué controla cada uno.
- **3.3** Reconocer el sobreajuste con una curva de validación y relacionarlo con el dilema sesgo-varianza.
- **3.4** Agrupar datos sin etiquetas con k-means y valorar el resultado.

Todas las cifras de esta lección son ROC-AUC (lección 4) con validación cruzada estratificada de 5 pliegues sobre el entrenamiento del conjunto de clientes (3750 filas).

## Modelos lineales

La **regresión lineal** predice un número como una suma ponderada de las variables más una constante: `ŷ = b + w₁·x₁ + … + wₙ·xₙ`. Aprende los pesos `w` que minimizan el error cuadrático en el entrenamiento.

La **regresión logística**, pese al nombre, clasifica. Calcula la misma suma ponderada y la pasa por la función sigmoide, `1 / (1 + e^(−z))`, que la convierte en una probabilidad entre 0 y 1. Cada peso dice cuánto sube o baja el **logaritmo de las probabilidades** (*log-odds*) cuando su variable sube una unidad.

Con las variables estandarizadas, los pesos son comparables entre sí. Estos son los que aprendió la logística del conjunto de clientes:

| Variable | Coeficiente | Fórmula que generó los datos |
|---|---|---|
| `incidencias` | +0,581 | +0,55 por incidencia |
| `antiguedad_meses` | −0,558 | −0,03 por mes |
| `cuota` | +0,205 | +0,02 por euro |
| `plan_basico` | +0,636 | +0,6 si el plan es básico |
| `region_sur` / `region_norte` | +0,129 / −0,156 | La región no influye |

Los signos coinciden con la fórmula. Los valores no se comparan uno a uno, porque los numéricos están escalados: una desviación típica de antigüedad (unos 20 meses) por −0,03 da unos −0,6. Las regiones tienen pesos pequeños pero distintos de cero: el modelo también aprende algo de ruido.

| Situación | Opción |
|---|---|
| Primer modelo de cualquier problema tabular | Lineal o logística: rápida, estable y explicable |
| Relación aproximadamente lineal y aditiva | Suele bastar y generaliza bien |
| Interacciones fuertes o efectos no lineales («solo si X y además Y») | Árboles y sus conjuntos |
| Hay que explicar cada predicción con pesos | Lineal o logística, con variables estandarizadas |

## Árboles de decisión

Un **árbol de decisión** hace preguntas del tipo «¿incidencias ≤ 2,5?» y baja por una rama u otra hasta una hoja con la predicción. En cada nodo elige la variable y el umbral que mejor separan las clases. No necesita escalado y se lee bien. Este es el árbol de profundidad 2 del laboratorio:

```text
|--- num__incidencias <= 2.5
|   |--- num__antiguedad_meses <= 35.5
|   |   |--- class: 0
|   |--- num__antiguedad_meses >  35.5
|   |   |--- class: 0
|--- num__incidencias >  2.5
|   |--- num__antiguedad_meses <= 41.5
|   |   |--- class: 0
|   |--- num__antiguedad_meses >  41.5
|   |   |--- class: 0
```

Elige bien las variables (incidencias y antigüedad), pero todas las hojas dicen «no baja». Con un 10 % de bajas, ninguna hoja llega a tener mayoría de bajas. Las probabilidades de cada hoja sí son distintas, y por eso el ROC-AUC de este árbol es 0,635 y no 0,5.

Sin límite de profundidad, el árbol crece hasta que cada hoja es pura: **profundidad 21 y 603 hojas** para 3750 filas, un 100 % de accuracy en entrenamiento y un 83,1 % en prueba, peor que predecir siempre «no baja» (89,7 %). Ha memorizado el entrenamiento.

## Conjuntos de árboles

Un árbol solo es inestable: cambiar unas filas cambia los cortes. Los **conjuntos** (*ensembles*) combinan muchos árboles de dos formas opuestas:

```mermaid
flowchart TB
    subgraph RF["<b>Random forest</b><br/>en paralelo"]
        R1["<b>Árbol 1</b><br/>muestra y variables al azar"]
        R2["<b>Árbol N</b><br/>muestra y variables al azar"]
        RM["<b>Media de los N</b>"]
    end
    subgraph GB["<b>Gradient boosting</b><br/>en secuencia"]
        G1["<b>Árbol 1</b><br/>pequeño"]
        G2["<b>Árbol 2</b><br/>corrige los errores del 1"]
        GS["<b>Suma ponderada</b><br/>por learning_rate"]
    end
    R1 --> RM
    R2 --> RM
    G1 --> G2 --> GS
    class R1,R2,G1,G2 componente
    class RM,GS proceso
    class RM,GS foco
```

```nodos
RF:
  concepto: random-forest
R1:
  titulo: Árboles independientes
  texto: Cada árbol se entrena con una muestra con reemplazo de las filas (bootstrap) y, en cada corte, con un subconjunto de variables (max_features="sqrt" por defecto en clasificación). Son profundos y distintos entre sí.
R2:
  titulo: Muchos árboles
  texto: n_estimators vale 100 por defecto. Añadir árboles estabiliza el promedio y sobre todo cuesta más tiempo; lo que controla el sobreajuste es la complejidad de cada árbol.
RM:
  titulo: Promediar reduce la varianza
  texto: Los errores de árboles distintos se compensan en parte. El conjunto es más estable que cualquiera de sus árboles.
GB:
  concepto: gradient-boosting
G1:
  titulo: Árboles débiles
  texto: Árboles pequeños que por sí solos predicen poco.
G2:
  titulo: Corregir el error
  texto: Cada árbol nuevo se ajusta al error (el gradiente de la pérdida) de la suma de los anteriores.
GS:
  titulo: Iteraciones y tasa de aprendizaje
  texto: learning_rate reduce lo que aporta cada árbol y max_iter fija cuántos se suman. Demasiadas iteraciones sobreajustan; la parada temprana corta cuando la validación deja de mejorar.
  seccion: 48-machine-learning/03-modelos-clasicos#sobreajuste-y-sesgo-varianza
```

En scikit-learn 1.9.1 hay dos implementaciones de gradient boosting, y la documentación destaca `HistGradientBoostingClassifier` para conjuntos grandes: agrupa los valores en intervalos (*bins*), es rápido con muchas filas y acepta valores nulos sin imputar.

Comparación en el conjunto de clientes, con el mismo preprocesado:

| Modelo | ROC-AUC entrenamiento | ROC-AUC validación |
|---|---|---|
| Regresión logística | 0,742 | **0,732 ± 0,022** |
| Random forest (300 árboles, `min_samples_leaf=20`) | 0,848 | 0,707 ± 0,034 |
| Árbol, `max_depth=4` | 0,744 | 0,691 ± 0,028 |
| `HistGradientBoostingClassifier` por defecto | 0,989 | 0,665 ± 0,022 |
| Árbol sin límite | 1,000 | 0,551 ± 0,022 |

Gana la logística, y tiene sentido: los datos se generaron con una fórmula logística, sin interacciones. Ningún modelo es el mejor en todos los problemas. En `breast_cancer`, los cuatro quedan casi empatados: logística 0,996, random forest 0,992, `HistGradientBoosting` 0,994 (lección 4).

El gradient boosting por defecto es el que más sobreajusta: 0,989 en entrenamiento y 0,665 en validación. Con 3750 filas, su parada temprana está desactivada, porque `early_stopping="auto"` solo la activa a partir de 10 000 filas. Con `early_stopping=True` se detuvo en **20 iteraciones** en lugar de 100 y subió a 0,69 en validación.

| Situación | Opción |
|---|---|
| Datos tabulares, primer modelo no lineal, poco tiempo para ajustar | Random forest: funciona bien con los valores por defecto |
| Datos tabulares grandes y tiempo para ajustar | `HistGradientBoosting` con parada temprana y búsqueda de hiperparámetros |
| Se necesita explicar las reglas | Un árbol poco profundo |
| Pocos datos y relación sencilla | Modelo lineal |

## Sobreajuste y sesgo-varianza

Un modelo **sobreajusta** cuando aprende el ruido del entrenamiento además del patrón. Se reconoce por la distancia entre la métrica de entrenamiento y la de validación. La **curva de validación** la dibuja al variar un hiperparámetro de complejidad, aquí la profundidad del árbol:

```python
from sklearn.model_selection import validation_curve

prof = [1, 2, 3, 4, 5, 6, 8, 10, 15, 20, None]
tr_s, va_s = validation_curve(arbol, X_tr, y_tr, param_name="m__max_depth", param_range=prof,
                              cv=cv, scoring="roc_auc", n_jobs=4)
```

| `max_depth` | Entrenamiento | Validación |
|---|---|---|
| 1 | 0,579 | 0,579 |
| 2 | 0,670 | 0,635 |
| 3 | 0,715 | 0,676 |
| **4** | 0,744 | **0,691** |
| 5 | 0,769 | 0,690 |
| 6 | 0,802 | 0,669 |
| 8 | 0,869 | 0,625 |
| 10 | 0,932 | 0,574 |
| 15 | 0,996 | 0,556 |
| Sin límite | 1,000 | 0,551 |

La curva tiene la forma de manual. Con profundidad 1, las dos cifras son iguales y bajas: el modelo es demasiado simple y **subajusta**. Hasta 4, las dos suben. A partir de ahí, el entrenamiento sigue subiendo hacia 1 y la validación cae: el árbol ya está aprendiendo ruido.

```mermaid
flowchart LR
    SUB["<b>Subajuste</b><br/>sesgo alto"]
    OPT["<b>Punto óptimo</b><br/>max_depth 4"]
    SOB["<b>Sobreajuste</b><br/>varianza alta"]
    SUB -->|más complejidad| OPT
    OPT -->|más complejidad| SOB
    class SUB,SOB aviso
    class OPT decision
    class OPT foco
```

```nodos
SUB:
  titulo: Subajuste
  texto: "Entrenamiento y validación bajos y parecidos (profundidad 1: 0,579 y 0,579). El modelo no tiene capacidad para el patrón: más datos no ayudan; hace falta un modelo más flexible o mejores variables."
OPT:
  concepto: sesgo-varianza
SOB:
  concepto: sobreajuste
  texto: "Entrenamiento alto y validación baja (sin límite: 1,000 y 0,551). Se corrige limitando la complejidad (max_depth, min_samples_leaf, regularización), con más datos o promediando modelos."
```

El **dilema sesgo-varianza** pone nombre a los dos extremos. El **sesgo** es el error por suposiciones demasiado simples, y la **varianza**, el error por depender demasiado de la muestra concreta. Más complejidad baja el sesgo y sube la varianza.

| Síntoma | Diagnóstico | Qué probar |
|---|---|---|
| Entrenamiento y validación bajos | Sesgo alto (subajuste) | Modelo más flexible, mejores variables, menos regularización |
| Entrenamiento alto, validación mucho más baja | Varianza alta (sobreajuste) | Limitar profundidad, `min_samples_leaf`, más regularización, más datos, parada temprana |
| Entrenamiento y validación altos y parecidos | Bien ajustado | Confirmar con el conjunto de prueba |

## k-means

**k-means** es aprendizaje no supervisado: reparte los puntos en `k` grupos. Coloca `k` centroides, asigna cada punto al más cercano, mueve cada centroide a la media de sus puntos y repite hasta que se estabilizan. En scikit-learn 1.9.1, `KMeans` usa por defecto la inicialización `k-means++` y `n_init="auto"`; en el laboratorio se fijaron `n_init=10` y `random_state=0`.

Con `iris` (150 flores de 3 especies, 4 medidas), estandarizado, y sin usar las especies:

| `k` | Inercia | Silueta |
|---|---|---|
| **2** | 222,4 | **0,582** |
| 3 | 139,8 | 0,460 |
| 4 | 114,1 | 0,387 |
| 5 | 90,8 | 0,346 |
| 6 | 80,0 | 0,326 |

La **inercia** (suma de distancias al cuadrado al centroide) baja al aumentar `k` aunque los grupos nuevos no signifiquen nada, así que no sirve sola para elegirlo. La **silueta** (de −1 a 1) mide si cada punto está más cerca de su grupo que del vecino, y aquí prefiere **2 grupos**, aunque hay 3 especies. Es coherente con los datos: una especie (setosa) se separa limpiamente y las otras dos se solapan. Con `k=3`, k-means puso las 50 setosas juntas y repartió las otras dos: versicolor en 39 + 11 flores y virginica en 14 + 36.

Escalar no siempre ayuda. El acuerdo con las especies reales (índice Rand ajustado, ARI) fue de **0,62 estandarizando y 0,73 sin estandarizar**. En `iris`, la longitud del pétalo tiene la mayor desviación típica (1,76 cm; las demás, entre 0,43 y 0,83), y el pétalo es lo que mejor separa las especies: solo con sus dos medidas, el ARI sube a 0,886, y solo con las del sépalo baja a 0,601. Sin escalar, la longitud del pétalo domina las distancias; al estandarizar pierde ese peso. Con cinco semillas distintas el resultado se repitió (0,73 frente a 0,61–0,62). En k-means, la escala decide qué variables importan, y conviene elegirla a propósito.

| Situación | Opción |
|---|---|
| Segmentar clientes por variables numéricas, grupos compactos | k-means, con escalado elegido a conciencia |
| Elegir `k` | Silueta y, sobre todo, si los grupos son útiles para el negocio |
| Grupos con formas alargadas o densidades distintas | Otros algoritmos (DBSCAN, mezclas gaussianas) |
| Hay etiquetas y se quiere predecirlas | Aprendizaje supervisado, no clustering |

## Puntos clave

- La regresión lineal suma variables ponderadas; la logística pasa esa suma por la sigmoide para dar una probabilidad.
- Con variables estandarizadas, los coeficientes de la logística recuperaron los signos de la fórmula que generó los datos.
- Un árbol sin límite memorizó el entrenamiento: 603 hojas, 100 % en entrenamiento y 83,1 % en prueba.
- Random forest promedia árboles independientes y reduce la varianza; gradient boosting suma árboles en secuencia que corrigen el error y necesita parada temprana.
- En el laboratorio ganó la logística (0,732), porque los datos eran logísticos: ningún modelo gana en todos los problemas.
- La curva de validación de la profundidad subió hasta 4 (0,691) y cayó a 0,551 sin límite: sobreajuste.
- Subajuste es sesgo alto; sobreajuste es varianza alta. Más complejidad cambia uno por otro.
- k-means necesita elegir `k` y la escala; en `iris`, la silueta prefirió 2 grupos y escalar empeoró el acuerdo con las especies.

## Referencias

- scikit-learn, [Linear Models](https://scikit-learn.org/stable/modules/linear_model.html), [Decision Trees](https://scikit-learn.org/stable/modules/tree.html) y [Ensembles](https://scikit-learn.org/stable/modules/ensemble.html).
- scikit-learn, [Validation curves](https://scikit-learn.org/stable/modules/learning_curve.html), [Clustering](https://scikit-learn.org/stable/modules/clustering.html) y [HistGradientBoostingClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.HistGradientBoostingClassifier.html).
- Google, Machine Learning Crash Course: [Logistic regression](https://developers.google.com/machine-learning/crash-course/logistic-regression), [Overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) y [Decision forests](https://developers.google.com/machine-learning/decision-forests).
- Wikipedia, [Bias–variance tradeoff](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff), [Random forest](https://en.wikipedia.org/wiki/Random_forest), [Gradient boosting](https://en.wikipedia.org/wiki/Gradient_boosting) y [k-means clustering](https://en.wikipedia.org/wiki/K-means_clustering).
