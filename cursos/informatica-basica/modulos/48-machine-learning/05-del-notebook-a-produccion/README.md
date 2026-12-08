# Del notebook a producción

## Objetivos de aprendizaje

- **5.1** Serializar el pipeline entrenado y conocer los riesgos de pickle: seguridad y versión de scikit-learn.
- **5.2** Servir el modelo detrás de una API que valide la entrada y cargue el modelo una sola vez.
- **5.3** Detectar la deriva de datos y del concepto, y decidir qué vigilar en producción.
- **5.4** Hacer reproducible el entrenamiento: semillas, versiones fijadas, datos identificados y metadatos.

## Serializar el modelo

El resultado del entrenamiento es un objeto de Python: el `Pipeline` completo, con el imputador, el escalador, el codificador y la logística, cada uno con lo que aprendió. Para usarlo en otro proceso se guarda en un fichero. La forma habitual en scikit-learn es `joblib`, que usa pickle por debajo:

```python
import joblib

joblib.dump(modelo, "modelo.joblib")      # 3994 bytes en el laboratorio
cargado = joblib.load("modelo.joblib")
np.array_equal(cargado.predict_proba(X_te), modelo.predict_proba(X_te))   # True
```

Se guarda **el pipeline entero**, no solo el estimador final. Si se guarda solo la logística, el servicio tendría que repetir el preprocesado a mano, con el riesgo de hacerlo distinto.

### pickle ejecuta código al cargar

Un fichero pickle no contiene solo datos: contiene instrucciones para reconstruir objetos, y entre ellas puede haber llamadas a cualquier función. La documentación de Python lo advierte: el módulo pickle no es seguro y no hay que cargar datos que puedan venir de un origen no fiable o haber sido manipulados. En el laboratorio, un objeto con un `__reduce__` preparado ejecutó un `print` al hacer `joblib.load`:

```python
class Trampa:
    def __reduce__(self):
        return (print, ("codigo ejecutado al cargar el modelo",))

joblib.dump(Trampa(), "trampa.joblib")
# en otro proceso:
joblib.load("trampa.joblib")   # imprime: codigo ejecutado al cargar el modelo
```

En lugar de `print` podría ir cualquier orden del sistema. **skops.io** (0.16.0 en el laboratorio) es la alternativa que propone scikit-learn: no usa pickle y, antes de cargar, comprueba que todos los tipos del fichero están en una lista de confianza.

```python
import skops.io as sio

sio.dump(modelo, "modelo.skops")
sio.get_untrusted_types(file="modelo.skops")   # ['numpy.dtype']
sio.load("modelo.skops")                       # UntrustedTypesFoundException
sio.load("modelo.skops", trusted=["numpy.dtype"])   # Pipeline
```

El tipo que skops no da por fiable hay que revisarlo y aceptarlo de forma explícita. Esa revisión es la que pickle no permite.

### La versión de scikit-learn

Un pickle guarda el estado interno de los objetos, que puede cambiar entre versiones. En el laboratorio se guardó un pipeline con scikit-learn **1.6.1** (Python 3.12) y se cargó con **1.9.1**:

```text
InconsistentVersionWarning: Trying to unpickle estimator StandardScaler from version 1.6.1 when using
version 1.9.1. This might lead to breaking code or invalid results. Use at your own risk.
```

Salió un aviso por cada estimador (tres) y el modelo predijo, pero scikit-learn no garantiza que el resultado sea correcto. El modelo se carga con **la misma versión** con la que se entrenó, y esa versión se guarda junto al fichero.

| Situación | Formato |
|---|---|
| El fichero lo genera y lo carga el mismo equipo, en un entorno controlado | `joblib`, con la versión de scikit-learn fijada |
| El modelo viene de fuera o se comparte | `skops.io`, revisando los tipos no fiables |
| Hay que servirlo sin Python o en otro lenguaje | ONNX (con `skl2onnx`), que exporta el cálculo y no el objeto |
| Archivar el modelo para años | Guardar también el código y los datos de entrenamiento: volver a entrenar es más fiable que cargar un pickle antiguo |

## Servir el modelo

La forma más sencilla de ponerlo en producción es una API HTTP que cargue el modelo **una vez, al arrancar**, valide la entrada y devuelva la probabilidad. Con FastAPI 0.165, como en el tema de Python para backend:

```python
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal

modelo = joblib.load("modelo.joblib")   # una vez, al arrancar
app = FastAPI()


class Cliente(BaseModel):
    antiguedad_meses: int = Field(ge=0)
    cuota: float | None = None
    incidencias: int = Field(ge=0)
    plan: str
    region: Literal["norte", "sur", "este", "oeste"]


@app.post("/prediccion")
def predecir(cliente: Cliente):
    fila = pd.DataFrame([cliente.model_dump()])
    prob = float(modelo.predict_proba(fila)[0, 1])
    return {"prob_baja": round(prob, 4), "llamar": prob >= 0.2}
```

Probado con el `TestClient` de FastAPI, sin abrir ningún puerto:

| Petición | Respuesta |
|---|---|
| 3 meses, cuota nula, 4 incidencias, básico, norte | 200, `prob_baja` 0,6215, `llamar` true |
| 60 meses, 30 €, 0 incidencias, pro, sur | 200, `prob_baja` 0,0131, `llamar` false |
| Región `centro` | 422: «Input should be 'norte', 'sur', 'este' or 'oeste'» |
| Plan `empresa`, que no existía | 200, `prob_baja` 0,1645 |

```mermaid
sequenceDiagram
    participant C as Cliente HTTP
    participant API as FastAPI
    participant V as Pydantic
    participant M as Pipeline
    C->>API: POST /prediccion
    API->>V: validar el JSON
    alt entrada no válida
        V-->>C: 422 con el campo que falla
    else válida
        API->>M: predict_proba(DataFrame de una fila)
        Note over M: imputa, escala y codifica<br/>con lo aprendido en fit
        M-->>API: probabilidad
        API-->>C: 200 prob_baja y llamar
    end
```

```nodos
C:
  titulo: Cliente
  texto: El CRM que decide a quién llamar. Recibe la probabilidad y la decisión con el umbral de negocio (0,2).
API:
  titulo: Servicio
  texto: Carga el modelo al arrancar, no en cada petición; cargarlo cuesta mucho más que predecir una fila.
V:
  titulo: Validación de la entrada
  texto: Rechaza con 422 lo que el modelo no sabe tratar (una región inexistente). Lo que el esquema deja pasar, como un plan nuevo, llega al modelo y hay que vigilarlo.
M:
  concepto: pipeline
  texto: El mismo objeto que se entrenó, con su preprocesado dentro. Así no hay diferencias entre el preprocesado del entrenamiento y el del servicio.
```

La región se valida con un `Literal` y el plan no: la región `centro` se rechaza y el plan `empresa` pasa, porque el `OneHotEncoder` usa `handle_unknown="ignore"`. Las dos decisiones son defendibles, pero la segunda **esconde un cambio en los datos** si nadie cuenta cuántas peticiones llegan con un plan desconocido.

| Situación | Opción |
|---|---|
| Predicciones de una en una, en el momento | API HTTP que carga el modelo al arrancar |
| Puntuar a todos los clientes cada noche | Proceso por lotes que lee una tabla y escribe otra; sin API |
| Valores que el modelo no ha visto y no debe aceptar | Rechazarlos en la validación de la entrada (422) |
| Valores desconocidos que se aceptan | Contarlos y alertar si crecen |

## Deriva de datos

Un modelo no se rompe con un error: se degrada en silencio cuando los datos dejan de parecerse a los del entrenamiento. Hay dos tipos:

- **Deriva de datos** (*data drift*): cambia la distribución de las entradas. Una nueva versión de la aplicación genera más incidencias, o llega un plan nuevo.
- **Deriva del concepto** (*concept drift*): cambia la relación entre las entradas y el resultado. Un competidor baja precios y los clientes se van con menos incidencias que antes.

En el laboratorio se simuló la deriva de datos sobre el conjunto de prueba: cada cliente sumó en promedio 1,5 incidencias más y un 30 % pasó al plan `empresa`. La antigüedad y la cuota no se tocaron. Comparado con el entrenamiento:

| Variable | Prueba de Kolmogorov-Smirnov | PSI | Media entrenamiento → producción |
|---|---|---|---|
| `incidencias` | estadístico 0,462, p = 9·10⁻¹⁸² | **1,05** | 0,97 → 2,49 |
| `antiguedad_meses` | estadístico 0,036, p = 0,174 | 0,014 | 35,76 → 36,92 |
| `cuota` | estadístico 0,042, p = 0,088 | — | 40,09 → 39,75 |

| Señal | Antes | Con deriva |
|---|---|---|
| Plan `empresa` (desconocido) | 0 % | 32,9 % |
| Probabilidad media de baja predicha | 0,100 | 0,204 |
| Clientes por encima del umbral 0,2 | 11,5 % | 37,8 % |

La **prueba de Kolmogorov-Smirnov** compara dos distribuciones de una variable numérica; con miles de filas detecta incluso cambios pequeños, así que el tamaño del estadístico importa más que el p-valor. La cuota, sin ningún cambio, dio p = 0,088 solo por la diferencia entre dos muestras. El **PSI** (*population stability index*) resume el cambio de una variable comparando la proporción de filas en cada tramo. No es una función de scipy: en el laboratorio se calculó con diez tramos por cuantiles del entrenamiento. No hay un umbral oficial: cada equipo fija el suyo a partir de lo que varía en periodos normales. Aquí, la antigüedad, que no se tocó, dio 0,014, y las incidencias, 1,05.

Lo más visible no está en las entradas sino en la **salida**: el modelo pasa de marcar a un 11,5 % de los clientes a marcar un 37,8 %. El equipo de retención lo notaría en su carga de trabajo antes que nadie. ¿Se van más clientes o el modelo ya no sirve? Solo lo dicen las etiquetas reales, que llegan semanas después.

```mermaid
flowchart LR
    ENT["<b>Entradas</b><br/>distribuciones y categorías nuevas"]
    PRE["<b>Predicciones</b><br/>proporción por encima del umbral"]
    REA["<b>Resultados reales</b><br/>llegan con retraso"]
    MET["<b>Métrica real</b><br/>recall y precision"]
    DEC{"<b>¿Se degrada?</b>"}
    REE["<b>Reentrenar</b><br/>con datos recientes"]
    ENT --> PRE
    PRE --> REA
    REA --> MET
    MET --> DEC
    DEC -->|sí| REE
    ENT -.->|alerta temprana| DEC
    class ENT,PRE dato
    class REA,MET proceso
    class DEC decision
    class REE accion
    class MET,DEC foco
```

```nodos
ENT:
  concepto: deriva-de-datos
  texto: "Se vigila sin esperar etiquetas: KS o PSI por variable numérica y porcentaje de categorías desconocidas. En el laboratorio, PSI 1,05 en incidencias y un 32,9 % de plan desconocido."
PRE:
  titulo: Deriva de la predicción
  texto: La proporción de clientes marcados pasó del 11,5 % al 37,8 %. Es la señal más barata y la que antes nota el negocio.
REA:
  titulo: Etiquetas reales
  texto: Si el cliente se fue o no se sabe semanas después. Hasta entonces, solo hay señales indirectas.
MET:
  titulo: La métrica que importa
  texto: Recall y precision calculados con los resultados reales. Es la única medida directa de la deriva del concepto.
DEC:
  titulo: Decidir
  texto: Una deriva en las entradas no obliga a reentrenar si la métrica real se mantiene; una caída de la métrica sí.
REE:
  titulo: Reentrenar
  texto: Con el mismo código y datos más recientes, y comparando con el modelo actual antes de sustituirlo.
  seccion: 48-machine-learning/05-del-notebook-a-produccion#reproducibilidad
```

| Qué vigilar | Cómo | Cuándo se sabe |
|---|---|---|
| Esquema y valores nulos | Validación de la entrada, recuento de 422 y de nulos | Al momento |
| Categorías desconocidas | Porcentaje por variable | Al momento |
| Distribución de cada variable | KS o PSI frente al entrenamiento, por ventana de tiempo | Al momento |
| Distribución de las predicciones | Media y proporción sobre el umbral | Al momento |
| Métrica real | Recall, precision, ROC-AUC con las etiquetas que llegan | Con retraso |

## Reproducibilidad

Reproducir un modelo es poder volver a entrenarlo y obtener lo mismo. Eso exige fijar cuatro cosas:

| Qué | Cómo, en el laboratorio |
|---|---|
| El azar | `random_state` en `train_test_split`, en los pliegues y en cada modelo con azar |
| El código y las librerías | `uv` con `pyproject.toml` y `uv.lock`: versiones exactas |
| Los datos | Un hash del fichero de entrenamiento (`sha256` 701abe80bcaa52f1…) |
| El resultado | Un fichero de metadatos junto al modelo |

El efecto del azar, medido con un random forest de 100 árboles en la prueba:

| `random_state` | ROC-AUC |
|---|---|
| 0 | 0,666629 |
| 0 (repetido) | 0,666629 |
| `None` | 0,669613 |
| `None` (repetido) | 0,673029 |

Con la semilla fija, dos entrenamientos dan exactamente lo mismo, también con `n_jobs=4`. Sin ella, cada entrenamiento da otra cifra, y una diferencia de 0,006 entre dos versiones del modelo puede ser solo azar.

El laboratorio guardó junto al modelo:

```json
{
  "sklearn": "1.9.1",
  "python": "3.15.2",
  "columnas": ["antiguedad_meses", "cuota", "incidencias", "plan", "region"],
  "roc_auc_test": 0.6863,
  "sha256_datos": "701abe80bcaa52f1"
}
```

Con esto, el servicio sabe qué versión de scikit-learn necesita, qué columnas esperar y qué métrica tenía el modelo al publicarse, la referencia con la que comparar la métrica real en producción.

## Puntos clave

- Se serializa el pipeline completo, con su preprocesado, no solo el estimador final.
- pickle y joblib ejecutan código al cargar: en el laboratorio, un `__reduce__` preparado ejecutó un `print`. Solo se cargan ficheros propios.
- skops.io solo carga los tipos declarados de confianza; pidió aceptar `numpy.dtype` de forma explícita.
- Un modelo de scikit-learn 1.6.1 cargado con 1.9.1 dio `InconsistentVersionWarning`: se carga con la misma versión con la que se entrenó.
- El servicio carga el modelo una vez, valida la entrada y rechaza con 422 lo que no sabe tratar.
- La deriva de datos se detecta sin etiquetas (KS, PSI, categorías desconocidas, distribución de las predicciones); la del concepto solo con los resultados reales.
- En la deriva simulada, el PSI de incidencias fue 1,05 y los clientes marcados pasaron del 11,5 % al 37,8 %.
- Reproducible es semillas fijas, versiones bloqueadas con `uv.lock`, hash de los datos y metadatos junto al modelo.

## Referencias

- scikit-learn, [Model persistence](https://scikit-learn.org/stable/model_persistence.html) y [Controlling randomness](https://scikit-learn.org/stable/common_pitfalls.html#controlling-randomness).
- skops, [Secure persistence with skops](https://skops.readthedocs.io/en/stable/persistence.html).
- Python, [pickle: Python object serialization](https://docs.python.org/3/library/pickle.html).
- SciPy, [scipy.stats.ks_2samp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html).
- Google, Machine Learning Crash Course: [Production ML systems](https://developers.google.com/machine-learning/crash-course/production-ml-systems) y [Monitoring pipelines](https://developers.google.com/machine-learning/crash-course/production-ml-systems/monitoring).
- Wikipedia, [Concept drift](https://en.wikipedia.org/wiki/Concept_drift) y [Kolmogorov–Smirnov test](https://en.wikipedia.org/wiki/Kolmogorov%E2%80%93Smirnov_test).
