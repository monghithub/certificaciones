# Aprender de datos

## Objetivos de aprendizaje

- **1.1** Distinguir el aprendizaje supervisado del no supervisado, y la clasificación de la regresión.
- **1.2** Describir el flujo de un proyecto de machine learning, de la pregunta de negocio a la monitorización.
- **1.3** Entrenar un modelo y obtener predicciones y probabilidades con la API `fit`/`predict`/`predict_proba` de scikit-learn.
- **1.4** Decidir cuándo el machine learning no es la herramienta adecuada.

Todo el tema está comprobado con Python 3.15.2, scikit-learn 1.9.1, pandas 3.1.1, NumPy 2.5.5 y SciPy 1.18.1, instalados con uv 0.13.9. Los ejemplos usan conjuntos de datos que trae scikit-learn y un conjunto sintético de clientes que se genera en la lección 2. Los procesos en paralelo se limitaron a `n_jobs=4`.

## Qué es aprender de datos

Un programa normal recibe reglas y datos y devuelve respuestas. En **machine learning** (aprendizaje automático) se le dan **datos y respuestas** de ejemplo y el algoritmo deduce una función que las relaciona. Esa función, el **modelo**, se aplica después a casos nuevos.

Este tema trata el machine learning **clásico** sobre datos tabulares: filas y columnas, como las de una tabla SQL. Los modelos de lenguaje, los embeddings y RAG se estudian en el tema «LLM, RAG y agentes». Allí el modelo ya viene entrenado; aquí se entrena desde cero con datos propios, y por eso pesan tanto la preparación y la evaluación.

Vocabulario básico, con los nombres que usa scikit-learn:

| Término | Qué es | En scikit-learn |
|---|---|---|
| Muestra | Una fila: un paciente, un cliente | Una fila de `X` |
| Variable o *feature* | Una columna de entrada | Una columna de `X` |
| Objetivo (*target*) | Lo que se quiere predecir | `y` |
| Estimador | El algoritmo con su configuración | `LogisticRegression()` |
| Modelo entrenado | El estimador tras `fit`, con los parámetros aprendidos | El mismo objeto, con atributos terminados en `_` (`coef_`) |

## Supervisado y no supervisado

En el **aprendizaje supervisado** cada ejemplo trae su respuesta (su **etiqueta**) y el modelo aprende a predecirla. Hay dos variantes según el tipo de respuesta:

- **Clasificación:** la respuesta es una categoría. ¿El tumor es maligno o benigno? ¿El cliente se dará de baja?
- **Regresión:** la respuesta es un número. ¿Cuánto avanzará la enfermedad en un año? ¿Cuánto costará la vivienda?

En el **aprendizaje no supervisado** no hay etiquetas. El algoritmo busca estructura en los datos: grupos de clientes parecidos (*clustering*, como k-means en la lección 3), direcciones que resumen muchas columnas o puntos anómalos.

```mermaid
flowchart TB
    subgraph SUP["<b>Supervisado</b><br/>cada fila trae su respuesta"]
        CLA["<b>Clasificación</b><br/>respuesta: una categoría"]
        REG["<b>Regresión</b><br/>respuesta: un número"]
    end
    subgraph NOS["<b>No supervisado</b><br/>sin respuesta"]
        CLU["<b>Clustering</b><br/>grupos de filas parecidas"]
    end
    class CLA,REG,CLU idea
    class CLA foco
```

```nodos
SUP:
  concepto: aprendizaje-supervisado
CLA:
  titulo: Clasificación
  texto: El modelo devuelve una clase y, casi siempre, una probabilidad por clase. En el laboratorio, maligno o benigno en breast_cancer y baja o no baja en el conjunto de clientes.
  seccion: 48-machine-learning/01-aprender-de-datos#el-primer-modelo
REG:
  titulo: Regresión
  texto: El modelo devuelve un número. En el laboratorio, la progresión de la diabetes al cabo de un año, entre 25 y 346.
  seccion: 48-machine-learning/01-aprender-de-datos#un-modelo-de-regresión
NOS:
  titulo: No supervisado
  texto: No hay respuesta correcta con la que comparar, así que evaluar es más difícil y depende del uso que se le dé al resultado.
CLU:
  concepto: k-means
```

| Pregunta | Tipo de problema |
|---|---|
| ¿Este correo es *spam*? | Clasificación binaria |
| ¿Qué dígito es esta imagen? | Clasificación multiclase |
| ¿Cuántas unidades se venderán la semana que viene? | Regresión |
| ¿Qué grupos naturales hay entre mis clientes? | No supervisado (*clustering*) |
| ¿Este pago se parece a los habituales? | No supervisado (detección de anomalías) o clasificación si hay fraudes etiquetados |

## El flujo de un proyecto

Entrenar el modelo es un paso entre muchos, y no el más largo. El flujo completo, que sigue el resto del tema:

```mermaid
flowchart LR
    PRE["<b>Pregunta</b><br/>qué decisión mejora"]
    DAT["<b>Datos</b><br/>reunir y entender"]
    PAR["<b>Partir</b><br/>train y test"]
    BAS["<b>Línea base</b><br/>la cifra que batir"]
    MOD["<b>Modelos</b><br/>pipeline y ajuste"]
    EVA["<b>Evaluar</b><br/>test una vez"]
    PRO["<b>Producción</b><br/>servir y vigilar"]
    PRE --> DAT --> PAR --> BAS --> MOD --> EVA --> PRO
    PRO -.->|deriva| DAT
    class PRE idea
    class DAT dato
    class PAR,BAS,MOD,EVA proceso
    class PRO servicio
    class PAR,EVA foco
```

```nodos
PRE:
  titulo: La pregunta
  texto: Qué decisión va a cambiar el modelo y cómo se medirá el éxito. Sin esto no se sabe qué métrica optimizar ni qué error es más caro.
DAT:
  titulo: Los datos
  texto: Reunirlos, entender cada columna y comprobar qué información estará disponible en el momento de predecir.
PAR:
  concepto: particion-de-datos
  seccion: 48-machine-learning/02-preparar-datos-sin-fugas#entrenamiento-validación-y-prueba
BAS:
  concepto: linea-base
MOD:
  titulo: Modelos
  texto: Preprocesado y estimador dentro de un mismo Pipeline, comparados con validación cruzada.
  seccion: 48-machine-learning/03-modelos-clasicos#modelos-lineales
EVA:
  titulo: Evaluar
  texto: Con las métricas que importan al negocio, y el conjunto de prueba solo al final.
  seccion: 48-machine-learning/04-evaluar-bien#la-línea-base-tonta
PRO:
  titulo: Producción
  texto: Serializar el pipeline, servirlo, vigilar la deriva y reentrenar cuando haga falta.
  seccion: 48-machine-learning/05-del-notebook-a-produccion#deriva-de-datos
```

La flecha de vuelta importa: un modelo en producción envejece porque el mundo cambia. El Machine Learning Crash Course de Google lo resume así: en un sistema de ML en producción, el modelo es solo una parte pequeña del conjunto.

## El primer modelo

El conjunto `breast_cancer` de scikit-learn tiene 569 tumores descritos con 30 medidas numéricas. 212 son malignos (clase 0) y 357 benignos (clase 1). Se parte en entrenamiento y prueba, se entrena una regresión logística y se compara con una **línea base** que siempre dice la clase mayoritaria:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True, as_frame=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

dummy = DummyClassifier(strategy="most_frequent").fit(X_tr, y_tr)
modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(X_tr, y_tr)
print("dummy acc", round(dummy.score(X_te, y_te), 4))
print("logreg acc", round(modelo.score(X_te, y_te), 4))
print("predict", modelo.predict(X_te[:3]).tolist(), "predict_proba", modelo.predict_proba(X_te[:3]).round(3).tolist())
```

```text
dummy acc 0.6294
logreg acc 0.986
predict [1, 0, 1] predict_proba [[0.031, 0.969], [1.0, 0.0], [0.441, 0.559]]
```

| Método | Qué hace |
|---|---|
| `fit(X, y)` | Aprende los parámetros a partir de los datos de entrenamiento |
| `predict(X)` | Devuelve la clase (o el número, en regresión) |
| `predict_proba(X)` | Devuelve una probabilidad por clase; en binaria, `predict` equivale a cortar la de la clase 1 en 0,5 |
| `score(X, y)` | La métrica por defecto: accuracy en clasificación, R² en regresión |

Tres detalles del ejemplo que el resto del tema explica:

- `stratify=y` mantiene la proporción de clases en las dos partes y `random_state=42` hace la partición repetible (lección 2).
- La línea base acierta el 62,9 % sin mirar ningún dato. Un 98,6 % solo significa algo comparado con ese 62,9 % (lección 4).
- La tercera predicción es «benigno» con un 55,9 %: una probabilidad cerca de 0,5 pide cautela, y el umbral se puede mover (lección 4).

**Escalar importa para este modelo.** Sin `StandardScaler`, la misma regresión logística avisó con `ConvergenceWarning` tras agotar sus 100 iteraciones y bajó a un 95,1 %. Las columnas de `breast_cancer` tienen escalas muy distintas (áreas en cientos, suavidades en centésimas) y el optimizador no llega a converger.

## Un modelo de regresión

El conjunto `diabetes` tiene 442 pacientes con 10 variables y, como objetivo, una medida de la progresión de la enfermedad un año después (entre 25 y 346, media 152,13). Con la misma partición al 25 %:

| Modelo | MAE | RMSE | R² |
|---|---|---|---|
| `DummyRegressor` (predice la media) | 65,53 | 74,88 | −0,014 |
| `LinearRegression` | 41,55 | 53,37 | 0,485 |

El **MAE** es el error absoluto medio, en las mismas unidades que el objetivo: el modelo se equivoca en unos 42 puntos de media frente a los 66 de la línea base. El **RMSE** eleva los errores al cuadrado antes de promediar, así que castiga más los errores grandes. El R² de la línea base es casi 0 por definición: predecir la media es el punto de referencia del R².

## Cuándo no usar machine learning

| Situación | Opción |
|---|---|
| La regla se puede escribir y es estable («IVA del 21 %») | Código normal: es exacto y se puede probar |
| Hay pocos ejemplos etiquetados o las etiquetas no son fiables | Reglas, o primero conseguir datos |
| El error debe ser explicable caso por caso y no hay margen | Reglas, o un modelo interpretable con revisión humana |
| El patrón es difuso, cambia y hay miles de ejemplos con su respuesta | Machine learning supervisado |
| Hay muchos datos sin etiqueta y se quiere explorar | No supervisado, como paso de análisis |
| El problema es entender o generar texto libre | Un LLM (tema «LLM, RAG y agentes») |

## Puntos clave

- Un modelo es una función aprendida de ejemplos; scikit-learn la entrena con `fit` y la usa con `predict` y `predict_proba`.
- Supervisado: cada ejemplo trae su respuesta; si es una categoría es clasificación y si es un número, regresión.
- No supervisado: no hay respuesta y se busca estructura, como grupos de clientes.
- El flujo va de la pregunta de negocio a la monitorización, y vuelve a los datos cuando el mundo cambia.
- Toda métrica se compara con una línea base: en `breast_cancer`, el 98,6 % de la logística frente al 62,9 % de predecir la clase mayoritaria.
- En regresión, el MAE se lee en las unidades del objetivo y el RMSE castiga más los errores grandes.
- Si la regla se puede escribir y es estable, no hace falta machine learning.

## Referencias

- scikit-learn, [Toy datasets](https://scikit-learn.org/stable/datasets/toy_dataset.html) y [Glossary](https://scikit-learn.org/stable/glossary.html).
- scikit-learn, [Linear Models](https://scikit-learn.org/stable/modules/linear_model.html).
- Google, Machine Learning Crash Course: [Supervised learning](https://developers.google.com/machine-learning/intro-to-ml/supervised) y [Production ML systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems).
- Wikipedia, [Supervised learning](https://en.wikipedia.org/wiki/Supervised_learning) y [Unsupervised learning](https://en.wikipedia.org/wiki/Unsupervised_learning).
