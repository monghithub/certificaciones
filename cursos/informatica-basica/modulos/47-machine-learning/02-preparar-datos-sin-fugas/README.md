# Preparar datos sin fugas

## Objetivos de aprendizaje

- **2.1** Partir los datos en entrenamiento, validación y prueba, y elegir cómo partir (estratificado, temporal).
- **2.2** Montar el preprocesado con `Pipeline` y `ColumnTransformer`: imputar, escalar y codificar.
- **2.3** Reconocer y evitar las fugas de datos: preprocesar con todos los datos, seleccionar variables fuera del pipeline y la fuga del objetivo.
- **2.4** Prever lo que llega en producción y no estaba en el entrenamiento: valores nulos y categorías nuevas.

## El conjunto de clientes

Desde esta lección, el tema trabaja con un conjunto **sintético** de 5000 clientes de un servicio de suscripción. El objetivo es predecir la **baja** (1) o la permanencia (0). Se genera con NumPy y una fórmula conocida, para saber qué hay de verdad en los datos:

```python
rng = np.random.default_rng(1)
n = 5000
df = pd.DataFrame({
    "antiguedad_meses": rng.integers(1, 72, n),
    "cuota": rng.normal(40, 12, n).round(2),
    "incidencias": rng.poisson(1.0, n),
    "plan": rng.choice(["basico", "plus", "pro"], n, p=[0.5, 0.35, 0.15]),
    "region": rng.choice(["norte", "sur", "este", "oeste"], n),
})
logit = (-2.2 + 0.55 * df["incidencias"] - 0.03 * df["antiguedad_meses"]
         + 0.02 * (df["cuota"] - 40) + np.where(df["plan"] == "basico", 0.6, 0.0))
df["baja"] = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
# el equipo de retención llama a quien YA ha pedido la baja
df["llamada_retencion"] = np.where(df["baja"] == 1, rng.random(n) < 0.9, rng.random(n) < 0.03).astype(int)
df.loc[rng.random(n) < 0.05, "cuota"] = np.nan
```

Resultado: un 10,36 % de bajas, 238 cuotas vacías, dos columnas categóricas y una trampa, `llamada_retencion`, que se explica más abajo. La región no influye en la baja: es ruido a propósito.

## Entrenamiento, validación y prueba

El modelo se juzga por cómo predice datos que **no ha visto**. Por eso se apartan datos que no se usan para entrenar:

| Conjunto | Para qué | Cuántas veces se mira |
|---|---|---|
| Entrenamiento | Ajustar los parámetros del modelo (`fit`) | Todas las que haga falta |
| Validación | Elegir modelo, preprocesado e hiperparámetros | Muchas; con validación cruzada sale del propio entrenamiento (lección 4) |
| Prueba (*test*) | Estimar el rendimiento final | Una vez, al final |

Si se elige el modelo mirando el conjunto de prueba, este deja de ser «datos nunca vistos»: la decisión se ha ajustado a él y la cifra final sale optimista. El curso de Google lo explica así: los conjuntos de validación y de prueba «se desgastan» con el uso, y cuantas más decisiones se toman con ellos, menos se puede confiar en que el modelo prediga bien datos nuevos.

```python
from sklearn.model_selection import train_test_split

tr, te = train_test_split(df, test_size=0.25, stratify=df["baja"], random_state=42)
```

| Situación | Cómo partir |
|---|---|
| Clases desbalanceadas (10 % de bajas) | `stratify=y`: la misma proporción en cada parte |
| Datos con fecha y se predice el futuro | Por fecha: entrenar con el pasado y probar con lo más reciente, sin barajar |
| Varias filas por cliente o paciente | Por grupo (`GroupShuffleSplit`), para que un cliente no esté en los dos lados |
| Filas independientes y equilibradas | Partición aleatoria con `random_state` fijo |

## Pipeline y ColumnTransformer

Casi ningún modelo acepta los datos tal cual. Hay que **imputar** los nulos, **escalar** las columnas numéricas y **codificar** las categóricas. Cada paso aprende algo de los datos: la mediana, la media y la desviación típica, la lista de categorías. Si ese aprendizaje se hace con todas las filas, el conjunto de prueba se cuela en el entrenamiento.

Un **Pipeline** encadena los pasos y el estimador final y se comporta como un solo modelo. Un **ColumnTransformer** aplica a cada grupo de columnas su preprocesado:

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

num = ["antiguedad_meses", "cuota", "incidencias"]
cat = ["plan", "region"]
pre = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
])
modelo = Pipeline([("pre", pre), ("modelo", LogisticRegression(max_iter=1000))])
modelo.fit(tr[num + cat], tr["baja"])
```

```mermaid
flowchart LR
    ENT["<b>DataFrame</b><br/>5 columnas"]
    subgraph PIP["<b>Pipeline</b>"]
        subgraph CT["<b>ColumnTransformer</b>"]
            NUM["<b>Numéricas</b><br/>mediana y escalado"]
            CAT["<b>Categóricas</b><br/>one-hot"]
        end
        EST["<b>LogisticRegression</b>"]
    end
    SAL["<b>Probabilidad de baja</b>"]
    ENT --> NUM
    ENT --> CAT
    NUM --> EST
    CAT --> EST
    EST --> SAL
    class ENT,SAL dato
    class NUM,CAT proceso
    class EST componente
    class NUM,CAT foco
```

```nodos
ENT:
  titulo: Datos de entrada
  texto: antiguedad_meses, cuota (con nulos), incidencias, plan y region, tal como llegan.
PIP:
  concepto: pipeline
CT:
  concepto: column-transformer
NUM:
  concepto: estandarizacion
  texto: SimpleImputer rellena los nulos con la mediana del entrenamiento (40,04 en cuota) y StandardScaler resta la media y divide por la desviación típica del entrenamiento.
CAT:
  concepto: codificacion-one-hot
EST:
  titulo: El estimador
  texto: Recibe 10 columnas numéricas, 3 numéricas escaladas y 7 binarias, y aprende un coeficiente por columna.
  seccion: 47-machine-learning/03-modelos-clasicos#modelos-lineales
SAL:
  titulo: Salida
  texto: predict_proba devuelve la probabilidad de baja de cada cliente.
```

`fit` ajusta cada paso **solo con las filas que recibe**; `predict` aplica a los datos nuevos lo aprendido, sin volver a aprender. Las columnas que produce el preprocesado se pueden consultar:

```text
>>> modelo.named_steps["pre"].get_feature_names_out()
['num__antiguedad_meses', 'num__cuota', 'num__incidencias', 'cat__plan_basico', 'cat__plan_plus',
 'cat__plan_pro', 'cat__region_este', 'cat__region_norte', 'cat__region_oeste', 'cat__region_sur']
```

| Columna | Preprocesado habitual | Por qué |
|---|---|---|
| Numérica con nulos | `SimpleImputer(strategy="median")` | La mediana no se deja arrastrar por valores extremos |
| Numérica, modelo lineal o de distancias | `StandardScaler` | Pone las columnas en escalas comparables |
| Numérica, árboles | Nada | Los árboles comparan umbrales y no dependen de la escala |
| Categórica sin orden y con pocas categorías | `OneHotEncoder(handle_unknown="ignore")` | Una columna binaria por categoría, sin inventar un orden |
| Categórica con orden («bajo», «medio», «alto») | `OrdinalEncoder` con el orden explícito | Conserva el orden en una sola columna |

## Tres fugas de datos, medidas

Una **fuga de datos** es información que el modelo ve al entrenar o al evaluar y que no tendrá al predecir de verdad. La métrica sale mejor de lo que será en producción. La guía de errores comunes de scikit-learn la pone entre los más frecuentes.

### Seleccionar variables antes de la validación cruzada

200 filas con 10 000 columnas de **ruido puro** y una etiqueta aleatoria: no hay nada que aprender y lo honesto es un 50 % de aciertos. Si se eligen las 20 columnas más relacionadas con la etiqueta usando todas las filas, y después se hace validación cruzada:

```python
cv = StratifiedKFold(5, shuffle=True, random_state=0)
X_sel = SelectKBest(f_classif, k=20).fit_transform(X, y)   # mira y de TODAS las filas
cross_val_score(LogisticRegression(max_iter=1000), X_sel, y, cv=cv)
# con la selección dentro del pipeline:
cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=1000)), X, y, cv=cv)
```

| Variante | Accuracy media (5 pliegues) |
|---|---|
| Selección fuera del pipeline | **0,865** |
| Selección dentro del pipeline | 0,53 |

Un 86,5 % sobre ruido. Entre 10 000 columnas aleatorias es casi seguro que algunas, por azar, coincidan con la etiqueta en esas 200 filas, y la selección las encuentra mirando también los pliegues de validación. Dentro del pipeline, cada pliegue elige sus columnas solo con su parte de entrenamiento y el resultado vuelve al azar.

### Escalar antes de partir

El error más citado es escalar todo el conjunto y después partir. En `breast_cancer`, con 20 particiones distintas, se comparó escalar antes de partir con escalar dentro del pipeline:

| Medida | Resultado |
|---|---|
| Particiones en las que la accuracy cambió | 1 de 20 |
| Diferencia media de accuracy | −0,0003 |

Con `StandardScaler` y 569 filas el efecto es **despreciable**: la media y la desviación típica apenas cambian por incluir un 25 % más de filas. Que aquí no se note no lo convierte en correcto. Con pocas filas, con transformaciones que aprenden más del conjunto (selección de variables, codificación con la media del objetivo, sobremuestreo) o con datos temporales, la misma fuga sí infla la métrica. El `Pipeline` evita tener que pensar en qué casos importa.

### La fuga del objetivo

`llamada_retencion` vale 1 en el 90 % de las bajas y en el 3 % del resto. Parece la mejor variable, pero se rellena **después** de que el cliente pida la baja: en el momento de predecir no existe.

| Variables | ROC-AUC en prueba | Accuracy en prueba |
|---|---|---|
| Con `llamada_retencion` | **0,959** | 0,962 |
| Sin ella | 0,686 | 0,894 |

El 0,959 es una ilusión: en producción esa columna vale 0 para todos los clientes que aún no han pedido la baja, y el modelo no sirve. Esta fuga no la evita ningún pipeline. Se evita preguntando, para cada columna, **cuándo se conoce su valor** respecto al momento de la predicción.

```mermaid
flowchart LR
    T0["<b>Predicción</b><br/>día 0"]
    T1["<b>Pide la baja</b><br/>día 20"]
    T2["<b>Llamada de retención</b><br/>día 21"]
    OK["<b>antiguedad, cuota,<br/>incidencias, plan</b>"]
    T0 --> T1 --> T2
    OK -.->|disponibles| T0
    T2 -.->|fuga| T0
    class T0 accion
    class T1 proceso
    class OK dato
    class T2 aviso
    class T0,T2 foco
```

```nodos
T0:
  titulo: Momento de predecir
  texto: El modelo solo puede usar lo que se sabe en este instante.
T1:
  titulo: El resultado
  texto: La baja es lo que se quiere predecir.
T2:
  concepto: fuga-de-datos
  texto: llamada_retencion se registra después del resultado y depende de él. En el entrenamiento está rellena; en producción, no.
OK:
  titulo: Variables legítimas
  texto: Se conocen antes de la predicción y seguirán disponibles en producción.
```

| Señal de alarma | Qué comprobar |
|---|---|
| Una métrica demasiado buena para el problema | Qué variable aporta más y cuándo se conoce |
| Una variable con un poder predictivo enorme | Si se rellena después del resultado o a partir de él |
| Preprocesado antes de `train_test_split` | Moverlo dentro de un `Pipeline` |
| Filas casi duplicadas o del mismo cliente | Partir por grupo |

## Lo que llega a producción

El modelo entrenado verá datos que no estaban en el entrenamiento. Dos casos típicos, con el pipeline de arriba:

```python
nuevo = pd.DataFrame([{"antiguedad_meses": 3, "cuota": np.nan, "incidencias": 4,
                       "plan": "empresa", "region": "norte"}])
modelo.predict_proba(nuevo)[0, 1]   # 0.4649
```

- **Nulo en `cuota`:** el imputador lo rellena con la mediana aprendida en el entrenamiento, 40,04, y tras escalar queda en −0,003.
- **Plan `empresa`, que no existía:** con `handle_unknown="ignore"` las tres columnas de `plan` valen 0 y el modelo predice sin quejarse. Con el valor por defecto, `handle_unknown="error"`, la llamada falla: `ValueError: Found unknown categories ['empresa'] in column 0 during transform`.

| Situación | Opción |
|---|---|
| Un fallo en una predicción es preferible a una predicción a ciegas | `handle_unknown="error"` y validar la entrada antes |
| El servicio tiene que responder siempre | `handle_unknown="ignore"`, y vigilar cuántas categorías desconocidas llegan (lección 5) |
| Categorías raras en el entrenamiento | `min_frequency` con `handle_unknown="infrequent_if_exist"`, que las agrupa en «infrecuente» |

`ignore` evita el error pero esconde el cambio: un 30 % de clientes de un plan nuevo es una señal de deriva que nadie verá si no se mide.

## Puntos clave

- El conjunto de prueba se aparta al principio y se usa una vez; la validación sirve para decidir.
- `stratify=y` mantiene la proporción de clases; con fechas se parte por tiempo y con varias filas por cliente, por grupo.
- Imputar, escalar, codificar y seleccionar aprenden de los datos: van dentro de un `Pipeline` para que solo aprendan del entrenamiento.
- `ColumnTransformer` aplica a cada grupo de columnas su preprocesado.
- Seleccionar variables fuera del pipeline dio un 86,5 % sobre ruido puro; dentro, un 53 %.
- Escalar antes de partir apenas cambió la accuracy en `breast_cancer` (1 de 20 particiones), pero es la misma fuga que en otros casos sí importa.
- La fuga del objetivo (`llamada_retencion`) subió el ROC-AUC de 0,686 a 0,959; se evita preguntando cuándo se conoce cada columna.
- `handle_unknown="ignore"` evita errores con categorías nuevas, pero hay que vigilar cuántas llegan.

## Referencias

- scikit-learn, [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html).
- scikit-learn, [Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html), [Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html), [Imputation of missing values](https://scikit-learn.org/stable/modules/impute.html) y [OneHotEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html).
- Google, Machine Learning Crash Course: [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets) y [One-hot encoding](https://developers.google.com/machine-learning/crash-course/categorical-data/one-hot-encoding).
- Wikipedia, [Leakage (machine learning)](https://en.wikipedia.org/wiki/Leakage_(machine_learning)).
- NumPy, [Random Generator](https://numpy.org/doc/stable/reference/random/generator.html), y pandas, [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html).
