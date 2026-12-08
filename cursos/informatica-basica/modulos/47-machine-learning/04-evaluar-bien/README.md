# Evaluar bien

## Objetivos de aprendizaje

- **4.1** Comparar cualquier métrica con una línea base tonta y detectar una accuracy engañosa.
- **4.2** Elegir la métrica según el problema: matriz de confusión, precision, recall, F1, umbral, ROC-AUC, precisión media, MAE y RMSE.
- **4.3** Usar la validación cruzada e interpretar su media y su dispersión.
- **4.4** Buscar hiperparámetros sin engañarse con la cifra de la búsqueda.

## La línea base tonta

En el conjunto de clientes, el 10,3 % de la prueba son bajas (129 de 1250). `DummyClassifier(strategy="most_frequent")` dice «no baja» a todos y no mira ninguna variable:

| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| `DummyClassifier` | **0,897** | 0 | 0 | 0 |
| Regresión logística (umbral 0,5) | 0,894 | 0,364 | 0,031 | 0,057 |

La línea base tiene **más accuracy** que el modelo. Y el modelo, con el umbral por defecto de 0,5, solo marca 11 clientes como baja y acierta 4. Con clases desbalanceadas, la accuracy premia predecir la clase mayoritaria y no dice nada útil. Ningún cliente de la prueba superó una probabilidad de 0,62, así que el umbral de 0,5 casi nunca se alcanza.

| Problema | Línea base |
|---|---|
| Clasificación | `DummyClassifier(strategy="most_frequent")` o `"stratified"` (al azar con las proporciones) |
| Regresión | `DummyRegressor(strategy="mean")` o `"median"` |
| Serie temporal | El último valor conocido, o el de la misma semana del año anterior |
| Ya existe una regla de negocio | La regla: el modelo tiene que mejorarla, no solo a la línea base tonta |

## La matriz de confusión y sus métricas

La **matriz de confusión** cuenta los cuatro resultados posibles de una predicción binaria. De ella salen las demás métricas:

| | Predice baja | Predice no baja |
|---|---|---|
| **Es baja** | Verdadero positivo (TP) | Falso negativo (FN) |
| **No es baja** | Falso positivo (FP) | Verdadero negativo (TN) |

| Métrica | Fórmula | Pregunta que responde |
|---|---|---|
| Accuracy | (TP + TN) / total | ¿Qué fracción acierta? |
| Precision | TP / (TP + FP) | De los que marco como baja, ¿cuántos lo son? |
| Recall (exhaustividad) | TP / (TP + FN) | De las bajas reales, ¿cuántas encuentro? |
| F1 | 2 · P · R / (P + R) | Equilibrio entre precision y recall |

**El umbral.** `predict` corta la probabilidad en 0,5, pero el umbral es una decisión de negocio. Si llamar a un cliente cuesta poco y perderlo mucho, conviene un umbral más bajo. Con la misma regresión logística:

| Umbral | Marcados | TP | FP | FN | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|---|---|
| 0,5 | 11 | 4 | 7 | 125 | 0,364 | 0,031 | 0,057 | 0,894 |
| 0,3 | 58 | 27 | 31 | 102 | 0,466 | 0,209 | 0,289 | 0,894 |
| **0,2** | 144 | 45 | 99 | 84 | 0,313 | 0,349 | **0,330** | 0,854 |
| 0,15 | 228 | 52 | 176 | 77 | 0,228 | 0,403 | 0,291 | 0,798 |
| 0,1 | 421 | 73 | 348 | 56 | 0,173 | 0,566 | 0,266 | 0,677 |

Bajar el umbral sube el recall y baja la precision. La accuracy cae, y aun así el modelo con umbral 0,2 es mucho más útil que la línea base: encuentra 45 de las 129 bajas.

```mermaid
flowchart LR
    PRO["<b>Probabilidad</b><br/>predict_proba"]
    UMB{"<b>¿Supera el umbral?</b>"}
    POS["<b>Marcar como baja</b><br/>llamar al cliente"]
    NEG["<b>No hacer nada</b>"]
    PRO --> UMB
    UMB -->|sí| POS
    UMB -->|no| NEG
    class PRO dato
    class UMB decision
    class POS accion
    class NEG accion
    class UMB foco
```

```nodos
PRO:
  titulo: La probabilidad
  texto: El modelo da un número entre 0 y 1. En la prueba, ningún cliente pasó de 0,62.
UMB:
  concepto: precision-recall
  texto: "Bajar el umbral marca más clientes: más recall, menos precision. Con 0,5 se encontraron 4 bajas de 129; con 0,2, 45."
POS:
  titulo: Positivo
  texto: Lleva un coste (la llamada) y un beneficio si de verdad era una baja. Los falsos positivos son llamadas a clientes que se iban a quedar.
NEG:
  titulo: Negativo
  texto: Los falsos negativos son bajas que nadie intentó evitar.
```

scikit-learn 1.9.1 incluye `TunedThresholdClassifierCV`, que elige el umbral con validación cruzada para maximizar una métrica. Con `scoring="f1"` eligió **0,19** y dio en la prueba un F1 de 0,329 (precision 0,299, recall 0,364). Elegir el umbral mirando la tabla de la prueba, como arriba, sirve para explicar; para decidir, se elige con validación. Y `class_weight="balanced"`, que pesa más las bajas al entrenar, dio un resultado parecido al de bajar el umbral (recall 0,566 y precision 0,182): mueve la frontera, pero apenas cambia lo bien que el modelo **ordena** a los clientes (ROC-AUC 0,6875 frente a 0,6863).

| Situación | Métrica |
|---|---|
| Clases equilibradas y errores de coste parecido | Accuracy |
| Un falso negativo es caro (fraude, enfermedad, baja de un cliente valioso) | Recall, con un mínimo de precision |
| Un falso positivo es caro (bloquear un pago legítimo, alertas que nadie atiende) | Precision |
| Hay que resumir las dos | F1, o mejor el coste real de cada error |
| Comparar modelos antes de fijar el umbral | ROC-AUC y precisión media |
| Regresión | MAE si todos los errores pesan igual; RMSE si los grandes son peores |

## ROC-AUC y precisión media

La **curva ROC** dibuja la tasa de verdaderos positivos (el recall) frente a la de falsos positivos para todos los umbrales. Su área, el **ROC-AUC**, es la probabilidad de que el modelo puntúe más alto a una baja elegida al azar que a un cliente que se queda. No depende del umbral: mide lo bien que el modelo **ordena**.

| Modelo | ROC-AUC | Precisión media (AP) |
|---|---|---|
| `DummyClassifier` | 0,500 | 0,103 |
| Regresión logística | 0,686 | 0,255 |

La **precisión media** (*average precision*, el área bajo la curva precision-recall) se fija solo en cómo se encuentran los positivos. Con clases muy desbalanceadas es más exigente que el ROC-AUC. Su línea base no es 0,5 sino la proporción de positivos: 0,103 aquí.

## Validación cruzada

Una sola partición da una sola cifra, que depende de qué filas cayeron en cada lado. La **validación cruzada** de *k* pliegues entrena *k* veces, cada vez validando con un pliegue distinto, y da *k* cifras:

```mermaid
flowchart TB
    subgraph TR["<b>Entrenamiento</b><br/>3750 filas en 5 pliegues"]
        V1["<b>Vuelta 1</b><br/>valida con el pliegue 1"]
        V2["<b>Vuelta 2</b><br/>valida con el pliegue 2"]
        V5["<b>Vuelta 5</b><br/>valida con el pliegue 5"]
    end
    RES["<b>Media y desviación</b><br/>0,732 ± 0,022"]
    TE["<b>Prueba</b><br/>1250 filas, al final"]
    V1 --> RES
    V2 --> RES
    V5 --> RES
    RES -.->|modelo elegido| TE
    class V1,V2,V5 proceso
    class RES dato
    class TE aviso
    class RES foco
```

```nodos
TR:
  concepto: validacion-cruzada
V1:
  titulo: Cada vuelta
  texto: Entrena con 4 pliegues (3000 filas) y valida con el quinto (750). Con StratifiedKFold, cada pliegue tiene la misma proporción de bajas.
V2:
  titulo: Pliegues distintos
  texto: Cada fila valida exactamente una vez.
V5:
  titulo: Cinco cifras
  texto: "En el laboratorio: 0,714, 0,756, 0,760, 0,708 y 0,722."
RES:
  titulo: El resultado
  texto: La media estima el rendimiento y la desviación dice cuánto se puede fiar de diferencias pequeñas entre modelos.
TE:
  concepto: particion-de-datos
  texto: Se usa una vez, con el modelo ya elegido. En el laboratorio dio 0,686, por debajo de la media de validación.
  seccion: 47-machine-learning/02-preparar-datos-sin-fugas#entrenamiento-validación-y-prueba
```

```python
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(5, shuffle=True, random_state=0)
s = cross_val_score(modelo, X_tr, y_tr, cv=cv, scoring="roc_auc", n_jobs=4)
# [0.7139, 0.7559, 0.7598, 0.7082, 0.7215]  media 0.7318  desv 0.0217
```

Tres lecturas de estas cifras:

- **La dispersión importa.** Los pliegues van de 0,708 a 0,760. Una diferencia de 0,01 entre dos modelos es menor que esa dispersión y puede no ser real.
- **La prueba también varía.** La prueba dio 0,686, fuera del rango de los pliegues. Con 129 bajas, también es una muestra pequeña. Cambiar la semilla de los pliegues apenas movió la media (0,736, 0,736 y 0,735); la cifra de la prueba depende más de qué filas cayeron en ella.
- **Barajar y estratificar.** Con un entero en `cv`, `cross_val_score` usa `StratifiedKFold` para clasificadores, pero **sin barajar**. Con los datos ordenados por la etiqueta y `KFold(5)` sin barajar, los cuatro primeros pliegues de validación solo tenían clientes sin baja: el ROC-AUC no estaba definido (`nan`) y la accuracy salió entre 0,992 y 0,997, sin sentido. El quinto pliegue no se pudo entrenar: «This solver needs samples of at least 2 classes».

| Datos | Esquema |
|---|---|
| Clasificación, filas independientes | `StratifiedKFold(5, shuffle=True, random_state=…)` |
| Varias filas por cliente o paciente | `GroupKFold` |
| Series temporales | `TimeSeriesSplit`: siempre entrena con el pasado |
| Muy pocos datos | Más pliegues (10) o repetir con `RepeatedStratifiedKFold` |

## Búsqueda de hiperparámetros

Un **hiperparámetro** es un ajuste que no se aprende de los datos: la profundidad, la tasa de aprendizaje, la regularización `C`. `GridSearchCV` prueba todas las combinaciones de una rejilla con validación cruzada y, por defecto (`refit=True`), reentrena la mejor con todo el entrenamiento:

```python
rejilla = {"m__learning_rate": [0.03, 0.1, 0.3], "m__max_depth": [2, 3, None], "m__max_iter": [100, 300]}
gs = GridSearchCV(hgb, rejilla, cv=cv, scoring="roc_auc", n_jobs=4).fit(X_tr, y_tr)
```

| Búsqueda | Combinaciones | Mejor en validación | En prueba |
|---|---|---|---|
| `HistGradientBoosting` | 18 (90 ajustes, 2,8 s) | 0,716 (`learning_rate=0.03`, `max_depth=2`, `max_iter=100`) | 0,681 |
| Regresión logística, `C` en 0,01–10 | 4 | 0,732 (`C=0.1`) | 0,687 |
| Random forest sobre **ruido puro** | 72 | **0,627** | 0,527 |

Del 0,665 por defecto al 0,716: la búsqueda eligió el modelo más sencillo de la rejilla, con árboles poco profundos y aprendizaje lento. Aun así no alcanzó a la logística.

La última fila es la advertencia. Con 72 combinaciones sobre datos **sin ninguna señal**, la mejor llegó a un 62,7 % de accuracy en validación. En la prueba se quedó en el 52,7 %. Elegir el máximo entre muchas cifras con ruido da una cifra optimista: **`best_score_` no es una estimación del rendimiento**. La estimación honesta sale del conjunto de prueba, o de una validación cruzada **anidada**, que repite toda la búsqueda dentro de cada pliegue exterior.

| Situación | Opción |
|---|---|
| Pocos hiperparámetros y valores discretos | `GridSearchCV` |
| Muchos hiperparámetros o rangos continuos | `RandomizedSearchCV` con un número fijo de intentos |
| Hay que informar del rendimiento esperado | Conjunto de prueba sin tocar, o validación cruzada anidada |
| La búsqueda gana por milésimas | Desconfiar: compararlo con la desviación de los pliegues |

## Puntos clave

- La línea base que dice «no baja» a todos tuvo más accuracy (0,897) que la regresión logística (0,894).
- Con clases desbalanceadas, la accuracy engaña: hay que mirar la matriz de confusión, precision, recall y F1.
- El umbral de 0,5 es arbitrario: bajarlo a 0,2 pasó de encontrar 4 bajas a 45; se elige con validación (`TunedThresholdClassifierCV` eligió 0,19).
- El ROC-AUC mide cómo ordena el modelo, sin umbral; la precisión media es más exigente con clases raras y su línea base es la proporción de positivos.
- La validación cruzada da una media y una dispersión; diferencias menores que la dispersión pueden no ser reales.
- `StratifiedKFold` con `shuffle=True` evita pliegues de una sola clase; con datos ordenados y sin barajar, la validación no sirvió.
- `best_score_` es optimista: sobre ruido puro dio 0,627 y la prueba, 0,527.
- La cifra final sale del conjunto de prueba, usado una vez, o de una validación cruzada anidada.

## Referencias

- scikit-learn, [Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html), [Tuning the decision threshold](https://scikit-learn.org/stable/modules/classification_threshold.html) y [DummyClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.dummy.DummyClassifier.html).
- scikit-learn, [Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) y [Tuning the hyper-parameters of an estimator](https://scikit-learn.org/stable/modules/grid_search.html).
- Google, Machine Learning Crash Course: [Accuracy, precision, recall](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall), [Thresholds and the confusion matrix](https://developers.google.com/machine-learning/crash-course/classification/thresholding) y [ROC and AUC](https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc).
- Wikipedia, [Precision and recall](https://en.wikipedia.org/wiki/Precision_and_recall), [Confusion matrix](https://en.wikipedia.org/wiki/Confusion_matrix) y [Receiver operating characteristic](https://en.wikipedia.org/wiki/Receiver_operating_characteristic).
