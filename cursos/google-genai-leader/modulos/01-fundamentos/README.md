# Fundamentos de la IA generativa

Este módulo desarrolla la primera sección del examen, que pesa alrededor del **30 %**. El perfil del examen es de **negocio**: hay que reconocer conceptos y decidir qué conviene en cada caso, no programar.

## El examen

| Dato | Valor |
|---|---|
| Duración | 90 minutos |
| Preguntas | Entre 50 y 60, de opción múltiple |
| Precio | 99 USD más impuestos |
| Idiomas | Inglés, japonés y español |
| Modalidad | En línea con supervisión o en un centro de examen |
| Requisitos | Ninguno |
| Validez | Tres años |
| Resultado | Aprobado o no aprobado; Google no publica la nota de corte |

Fuentes: [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader) y [preguntas frecuentes de las certificaciones](https://support.google.com/cloud-certification/answer/9438208), consultadas el 4 de diciembre de 2026. La página ofrece unas preguntas de ejemplo oficiales; Google avisa de que el resultado en ellas no predice el del examen.

## Objetivos de aprendizaje

- **Task 1.1.** Describir los conceptos y casos de uso de la IA generativa.
- **Task 1.2.** Describir cómo se usan los tipos de datos y sus implicaciones de negocio.
- **Task 1.3.** Identificar las capas del panorama de la IA generativa y sus implicaciones de negocio.
- **Task 1.4.** Identificar los usos y puntos fuertes de los modelos fundacionales de Google.

## Mapa de cobertura

La guía oficial repite literalmente tres objetivos de la tarea 1.1 (1.1.7 a 1.1.9) como objetivos de la tarea 1.2. Aquí se tratan una vez, en la tarea 1.2, y el banco tiene preguntas para los seis identificadores.

| Objetivo | Descripción | Sección |
|---|---|---|
| 1.1.1 | Conceptos básicos | [Conceptos básicos](#conceptos-básicos) |
| 1.1.2 | Enfoques de aprendizaje automático | [Enfoques de aprendizaje](#enfoques-de-aprendizaje) |
| 1.1.3 | Ciclo de vida y herramientas de Google Cloud | [Ciclo de vida del aprendizaje automático](#ciclo-de-vida-del-aprendizaje-automático) |
| 1.1.4 | Elegir un modelo fundacional | [Elegir un modelo fundacional](#elegir-un-modelo-fundacional) |
| 1.1.5 | Casos de uso: crear, resumir, descubrir y automatizar | [Casos de uso de negocio](#casos-de-uso-de-negocio) |
| 1.1.6 | Tipos de datos en la IA generativa | [Tipos de datos](#tipos-de-datos) |
| 1.1.7 | Calidad y accesibilidad de los datos | [Calidad y accesibilidad](#calidad-y-accesibilidad) |
| 1.1.8 | Datos estructurados y no estructurados | [Estructurados y no estructurados](#estructurados-y-no-estructurados) |
| 1.1.9 | Datos etiquetados y no etiquetados | [Etiquetados y no etiquetados](#etiquetados-y-no-etiquetados) |
| 1.2.1 | Calidad y accesibilidad de los datos (la guía lo repite) | [Calidad y accesibilidad](#calidad-y-accesibilidad) |
| 1.2.2 | Datos estructurados y no estructurados (la guía lo repite) | [Estructurados y no estructurados](#estructurados-y-no-estructurados) |
| 1.2.3 | Datos etiquetados y no etiquetados (la guía lo repite) | [Etiquetados y no etiquetados](#etiquetados-y-no-etiquetados) |
| 1.3.1 | Infraestructura | [Infraestructura](#infraestructura) |
| 1.3.2 | Modelos | [Modelos](#modelos) |
| 1.3.3 | Plataformas | [Plataformas](#plataformas) |
| 1.3.4 | Agentes | [Agentes](#agentes) |
| 1.3.5 | Aplicaciones | [Aplicaciones](#aplicaciones) |
| 1.4.1 | Gemini | [Gemini](#gemini) |
| 1.4.2 | Gemma | [Gemma](#gemma) |
| 1.4.3 | Imagen | [Imagen](#imagen) |
| 1.4.4 | Veo | [Veo](#veo) |

## Teoría

### Tarea 1.1: conceptos y casos de uso

#### Conceptos básicos

| Término | Definición (guía de estudio oficial) | Ejemplo de negocio |
|---|---|---|
| **Inteligencia artificial** (IA) | Máquinas que hacen tareas que suelen requerir inteligencia humana: aprender, resolver problemas, decidir | Un sistema que detecta fraude |
| **Aprendizaje automático** (*machine learning*, ML) | Parte de la IA en la que la máquina aprende de datos a hacer tareas concretas | Predecir qué clientes se darán de baja |
| **Aprendizaje profundo** (*deep learning*) | Parte del ML que usa redes neuronales de muchas capas para extraer patrones complejos | Reconocer defectos en fotos de una línea |
| **Procesamiento del lenguaje natural** (*natural language processing*, NLP) | Técnicas para que una máquina entienda y produzca lenguaje humano | Clasificar correos por tema |
| **IA generativa** | Aplicación del ML centrada en **crear contenido nuevo** | Redactar descripciones de producto |
| **Modelo fundacional** (*foundation model*) | Modelo entrenado con enormes cantidades de datos, sobre todo sin etiquetar, adaptable a muchas tareas; es la base de la IA generativa | Un mismo modelo resume, traduce y clasifica |
| **Modelo de lenguaje grande** (*large language model*, LLM) | Modelo fundacional diseñado para entender y generar lenguaje humano | Un asistente de atención al cliente |
| **Modelo fundacional multimodal** | Procesa o genera varios tipos de datos a la vez: texto, imágenes, audio, código | Preguntar por una foto de una avería |
| **Modelo de difusión** (*diffusion model*) | Genera, sobre todo imágenes, partiendo de ruido y refinándolo paso a paso | Crear imágenes para una campaña |
| ***Prompt engineering*** | El arte y la ciencia de crear entradas (*prompts*) eficaces para sacar el máximo partido al modelo | Dar contexto, rol y formato a la petición |
| ***Prompt tuning*** | Adaptar el modelo a una tarea aprendiendo una pequeña parte añadida a la entrada, sin reentrenar todo el modelo | Ajustar el tono de un asistente con pocos recursos |

```mermaid
flowchart TB
    subgraph IA["🤖 <b>Inteligencia artificial</b>"]
        subgraph ML["📈 <b>Aprendizaje automático</b>"]
            subgraph DL["🧠 <b>Aprendizaje profundo</b>"]
                subgraph FM["🧱 <b>Modelos fundacionales</b>"]
                    LLM["💬 <b>LLM</b><br/>lenguaje"]
                    MM["🖼️ <b>Multimodales</b><br/>varios tipos de datos"]
                end
            end
        end
    end
    class LLM,MM gen
```

```nodos
IA:
  concepto: ia
ML:
  concepto: aprendizaje-automatico
DL:
  concepto: aprendizaje-profundo
FM:
  concepto: modelo-fundacional
LLM:
  concepto: llm
MM:
  concepto: modelo-multimodal
```

La **IA generativa** no es una capa más del dibujo, sino lo que se hace con estos modelos: crear contenido. Los modelos fundacionales actuales se basan en aprendizaje profundo.

**Criterio de decisión.**

| Si el caso pide… | El concepto es… |
|---|---|
| Crear texto, imágenes, código o vídeo nuevos | IA generativa |
| Predecir un valor o una categoría a partir de datos históricos | Aprendizaje automático (no necesariamente generativo) |
| Un solo modelo para muchas tareas distintas | Modelo fundacional |
| Entender una foto y responder por escrito | Modelo multimodal |
| Generar imágenes a partir de una descripción | Modelo de difusión |
| Mejorar la respuesta sin tocar el modelo | *Prompt engineering* |
| Adaptar el modelo con pocos recursos, sin reentrenarlo | *Prompt tuning* |

**Trampa típica.** Confundir *prompt engineering* (cambias la entrada, el modelo no cambia) con *prompt tuning* (se entrena una pequeña parte añadida) o con el ajuste fino (se entrena el modelo).

#### Enfoques de aprendizaje

| Enfoque | Con qué aprende | Para qué | Ejemplo |
|---|---|---|---|
| **Supervisado** | Datos **etiquetados** | Predecir la salida de entradas nuevas | Estimar el precio de una vivienda con ventas pasadas |
| **No supervisado** | Datos **sin etiquetar** | Encontrar grupos y patrones naturales | Segmentar clientes por su comportamiento |
| **Por refuerzo** | La interacción y la **retroalimentación**: maximiza recompensas y minimiza penalizaciones | Aprender una secuencia de decisiones | Un robot de almacén que aprende rutas más cortas |

**Ejemplo resuelto.** Una cadena de gimnasios tiene 10 000 fichas de socios. Si 2 000 llevan la marca «se dio de baja / sigue», puede entrenar un modelo supervisado que prediga las bajas. Si solo quiere descubrir perfiles de uso (madrugadores, de fin de semana…), le basta un modelo no supervisado con las 10 000 fichas sin marcar.

**Trampa típica.** «Por refuerzo» no significa «con más datos etiquetados»: aprende de recompensas tras actuar, no de ejemplos con la respuesta.

#### Ciclo de vida del aprendizaje automático

La guía del examen distingue cinco etapas y pide conocer las herramientas de Google Cloud de cada una, pero no las enumera. La guía de estudio junta la ingesta y la preparación en una sola etapa. La tabla recoge las herramientas que la documentación oficial asocia a cada etapa:

| Etapa | Qué se hace | Herramientas de Google Cloud |
|---|---|---|
| Ingesta de datos | Recoger los datos en bruto | Cloud Storage, como origen de los conjuntos de datos |
| Preparación | Limpiarlos y transformarlos a un formato útil | Conjuntos de datos gestionados de Agent Platform (*managed datasets*) |
| Entrenamiento | Crear el modelo con los datos | Agent Platform: AutoML (poco conocimiento técnico) o entrenamiento a medida |
| Despliegue | Poner el modelo a disposición de quien lo usa | Agent Platform |
| Gestión | Mantenerlo en el tiempo | Model Registry (versiones), Model Monitoring (deriva), Feature Store (características), Pipelines (automatización) |

```mermaid
flowchart LR
    I["📥 <b>Ingesta</b>"] --> P["🧹 <b>Preparación</b>"]
    P --> T["🏋️ <b>Entrenamiento</b>"]
    T --> D["🚀 <b>Despliegue</b>"]
    D --> G["🔧 <b>Gestión</b>"]
    G -.->|"reentrenar"| T
    class I,P dato
    class T,D proceso
    class G accion
```

```nodos
I:
  titulo: Ingesta de datos
  texto: Recoger los datos en bruto; en Google Cloud suelen guardarse en Cloud Storage.
  concepto: cloud-storage
P:
  titulo: Preparación
  texto: Limpiar y transformar los datos a un formato útil para entrenar.
T:
  titulo: Entrenamiento
  texto: Crear el modelo. Con AutoML, sin conocimientos técnicos profundos; a medida, con un marco de ML.
  concepto: automl
D:
  titulo: Despliegue
  texto: Publicar el modelo para que lo usen otras aplicaciones.
  concepto: agent-platform
G:
  titulo: Gestión
  texto: Versiones, vigilancia de la deriva y reentrenamiento.
  concepto: model-monitoring
```

**Ejemplo de principio a fin.** Una aseguradora guarda los partes de accidente en Cloud Storage (ingesta), elimina duplicados y unifica los formatos de fecha (preparación), entrena un clasificador de fraude con AutoML (entrenamiento), lo publica para su web (despliegue) y registra cada versión y vigila si su acierto baja con el tiempo (gestión). Cuando baja, vuelve a entrenar.

**Trampa típica.** Pensar que el ciclo termina en el despliegue: la gestión (versiones, deriva, reentrenamiento) es una etapa más.

> 🔎 **Investiga tú:** las fuentes oficiales consultadas (guía del examen, guía de estudio y la [introducción a Agent Platform](https://docs.cloud.google.com/vertex-ai/docs/start/introduction-unified-platform), el 4 de diciembre de 2026) no dicen qué otros productos corresponden a la ingesta y a la preparación. Busca en la documentación de Google Cloud qué papel dan a Pub/Sub, Dataflow, BigQuery y Feature Store en un proyecto de aprendizaje automático y decide en qué etapa encaja cada uno.

#### Elegir un modelo fundacional

La guía de estudio da estos factores:

| Factor | Pregunta que responde | Compromiso |
|---|---|---|
| **Modalidad** | ¿Qué tipos de datos entran y salen: texto, imagen, audio, vídeo? | Debe coincidir con la aplicación |
| **Ventana de contexto** | ¿Cuánta información debe considerar a la vez? | Más contexto, respuestas más coherentes, pero más coste de cómputo |
| **Seguridad** | ¿Qué datos va a tratar y con qué controles? | Datos sensibles exigen controles de empresa |
| **Disponibilidad y fiabilidad** | ¿Funciona de forma constante bajo carga? | Garantías de servicio, redundancia, recuperación ante desastres |
| **Coste** | ¿Qué presupuesto hay? | Un modelo más capaz suele costar más |
| **Rendimiento** | ¿Qué acierto, velocidad y eficiencia hacen falta? | Rendimiento frente a coste |
| **Ajuste y personalización** | ¿Hace falta adaptarlo al dominio? | Más adaptación, más esfuerzo |

**Ejemplo resuelto.** Un despacho necesita analizar contratos de 300 páginas de una vez. El factor que decide es la **ventana de contexto**: un modelo que no admita ese volumen obligaría a trocear el contrato. Para un chat de preguntas frecuentes de una tienda, en cambio, pesa más el **coste** por consulta y la **velocidad**, y basta un modelo pequeño.

**Trampa típica.** «El modelo con más contexto o más grande es siempre el mejor». Se elige el que cumple la necesidad con el menor coste; el más grande puede ser más lento y caro sin aportar nada.

#### Casos de uso de negocio

La guía de estudio agrupa lo que hace la IA generativa en cuatro verbos:

| Verbo | Qué hace | Ejemplos |
|---|---|---|
| **Crear** | Genera contenido nuevo | Texto de campañas, imágenes, código, vídeo |
| **Resumir** | Condensa información | Actas de reuniones, resumen de reseñas |
| **Descubrir** | Encuentra la información adecuada en el momento justo | Buscar en la documentación interna, análisis de datos |
| **Automatizar** | Hace tareas que antes eran manuales | Rellenar formularios a partir de correos, experiencias personalizadas |

**Ejemplo de negocio.** Una agencia de viajes usa la IA para **crear** itinerarios a medida (experiencia personalizada), **resumir** las opiniones de cada hotel, **descubrir** en sus manuales internos las condiciones de cancelación y **automatizar** la respuesta a los cambios de reserva.

**Trampa típica.** Confundir «resumir» (condensar lo que ya existe) con «descubrir» (encontrar lo que no sabes dónde está).

### Tarea 1.2: los datos

#### Tipos de datos

Los datos pueden ser números, fechas, textos, imágenes o sonidos. Para la IA generativa importan dos clasificaciones **independientes**: por su estructura y por si están etiquetados.

| Tipo de dato | Uso en la IA generativa | Implicación de negocio |
|---|---|---|
| Texto | Entrenar y consultar LLM, fundamentar respuestas | Correos, contratos y manuales pasan a ser aprovechables |
| Imágenes y vídeo | Modelos multimodales y de difusión | Catálogos, inspección visual, contenido de marketing |
| Audio | Transcripción y voz | Llamadas, reuniones |
| Tablas | Análisis y predicción | Ventas, inventario |

**Trampa típica.** Creer que la IA generativa solo usa texto: los modelos multimodales trabajan con varios tipos a la vez.

#### Estructurados y no estructurados

| Tipo | Qué es | Ejemplos reales |
|---|---|---|
| **Estructurados** | Organizados y fáciles de buscar, a menudo en bases de datos relacionales | Tabla de ventas, registro de pedidos, hoja de nóminas |
| **No estructurados** | Sin estructura predefinida; exigen técnicas de análisis más sofisticadas | Correos, PDF, fotos, vídeos, grabaciones de llamadas |

**Criterio.** Si cabe en filas y columnas con un significado fijo, es estructurado. Un correo tiene remitente y fecha (algo de estructura), pero su cuerpo es texto libre: se trata como no estructurado.

**Ejemplo de negocio.** Un banco tiene los movimientos de cuenta (estructurados) y las reclamaciones por correo (no estructuradas). La IA generativa aporta sobre todo en las segundas, que antes había que leer a mano.

#### Etiquetados y no etiquetados

| Tipo | Qué es | Ejemplo | Se usa para |
|---|---|---|---|
| **Etiquetados** | Tienen asociada una marca: un nombre, un tipo o un número | Fotos con «defectuosa / correcta» | Aprendizaje supervisado; etiquetar cuesta tiempo y dinero |
| **No etiquetados** | Información en bruto, sin marcas | Fotos sin ordenar, grabaciones de audio | Aprendizaje no supervisado y entrenamiento de modelos fundacionales |

**Ejemplo resuelto.** Una foto de una pieza con la marca «defectuosa» es un dato **no estructurado** y **etiquetado** a la vez. Una tabla de ventas sin la columna que se quiere predecir es **estructurada** y **no etiquetada** para ese problema.

**Trampa típica.** Pensar que «no estructurado» equivale a «sin etiquetar»: son ejes distintos.

#### Calidad y accesibilidad

Un dato de **calidad** es exacto, completo, coherente y relevante. Un dato **accesible** está disponible, se puede usar y tiene el formato adecuado.

| Característica | Qué significa | Si falla |
|---|---|---|
| **Completitud** | No faltan casos ni campos | El modelo ignora lo que no vio; por ejemplo, un grupo de clientes |
| **Coherencia** | El mismo dato se representa igual | «Madrid», «MADRID» y «Mad.» cuentan como tres ciudades |
| **Relevancia** | Los datos sirven para el problema | El modelo aprende patrones que no importan |
| **Disponibilidad** | Se puede acceder a ellos cuando hace falta | El proyecto se para esperando permisos |
| **Coste** | Obtenerlos y prepararlos compensa | Etiquetar sale más caro que el beneficio |
| **Formato** | Están en una forma utilizable | Hay que transformarlos antes de usarlos |

**Ejemplo resuelto.** Un modelo de recomendación se entrena con las compras de un año, pero el 30 % de los registros no tiene la categoría del producto (completitud) y las tallas aparecen como «M», «m» y «Mediana» (coherencia). Antes de entrenar hay que completar y normalizar: si no, el modelo recomendará peor justo en esas categorías.

**Trampa típica.** Un dato de calidad al que no se puede acceder no sirve, y uno accesible pero erróneo hace daño: hacen falta las dos cosas.

### Tarea 1.3: el panorama

La guía de estudio describe cinco capas. Cada una se apoya en la de abajo.

```mermaid
flowchart TB
    APP["📱 <b>Aplicaciones</b><br/>lo que usa la persona"] --> AG["🤖 <b>Agentes</b><br/>persiguen un objetivo con herramientas"]
    AG --> PL["🧰 <b>Plataformas</b><br/>API, datos y despliegue"]
    PL --> MO["🧠 <b>Modelos</b><br/>algoritmos entrenados"]
    MO --> INF["🏗️ <b>Infraestructura</b><br/>servidores, GPU y TPU"]
    class APP accion
    class AG gen
    class PL servicio
    class MO ml
    class INF dato
```

```nodos
APP:
  titulo: Aplicaciones
  texto: La parte de la IA generativa que ve la persona, como la aplicación Gemini o Gemini en Gmail.
  seccion: 01-fundamentos/teoria#aplicaciones
AG:
  concepto: agente
  seccion: 01-fundamentos/teoria#agentes
PL:
  concepto: agent-platform
  seccion: 01-fundamentos/teoria#plataformas
MO:
  concepto: modelo-fundacional
  seccion: 01-fundamentos/teoria#modelos
INF:
  concepto: tpu
  seccion: 01-fundamentos/teoria#infraestructura
```

#### Infraestructura

Recursos de cómputo para entrenar y ejecutar modelos: hardware (servidores, **GPU** y **TPU**) y el software necesario para guardar y ejecutar modelos y datos. **Implicación de negocio:** determina el coste, la escala y la velocidad. Alquilarla en la nube evita comprar equipos. *Ejemplo:* una empresa entrena un modelo durante una semana con TPU alquiladas en lugar de comprar servidores.

#### Modelos

Algoritmos complejos entrenados con grandes cantidades de datos que aprenden patrones y relaciones para generar contenido, traducir o responder. **Implicación:** su capacidad y su coste marcan lo que puede hacer la solución. *Ejemplo:* elegir Gemini para un asistente multimodal.

#### Plataformas

Ofrecen API, gestión de datos y herramientas de despliegue. Hacen de puente entre los modelos y los agentes y ocultan la complejidad de la infraestructura. **Implicación:** aceleran la construcción y aportan control y gobierno. *Ejemplo:* Gemini Enterprise Agent Platform.

#### Agentes

Software que aprende a conseguir un objetivo de la mejor manera a partir de sus entradas y de las herramientas que tiene. **Implicación:** permiten automatizar procesos completos, no solo responder. *Ejemplo:* un agente que recibe una reclamación, consulta el pedido y emite el reembolso.

#### Aplicaciones

La parte que ve el usuario: la capa que le permite aprovechar la IA. **Implicación:** es donde se percibe el valor. *Ejemplo:* la aplicación Gemini o Gemini en Gmail.

**Criterio de decisión.**

| Si la necesidad es… | La capa es… |
|---|---|
| Reducir el coste de entrenar o servir | Infraestructura |
| Mejorar la calidad de las respuestas | Modelos |
| Construir, desplegar y gobernar soluciones | Plataformas |
| Que el sistema actúe en varios pasos | Agentes |
| Que las personas lo usen en su trabajo | Aplicaciones |

**Trampa típica.** Confundir modelo y aplicación: Gemini es una familia de modelos y también da nombre a la aplicación Gemini, que usa esos modelos.

### Tarea 1.4: modelos de Google

| Modelo | Punto fuerte (guía de estudio) | Elígelo si… | Si no encaja, usa… |
|---|---|---|---|
| **Gemini** | Multimodal: entiende varios tipos de datos, conversa, crea contenido y responde preguntas | Necesitas un modelo general y multimodal | Gemma si necesitas ejecutarlo en tus equipos |
| **Gemma** | Modelos abiertos para desarrolladores, personalizables, para despliegues locales y aplicaciones especializadas | Quieres controlarlo, adaptarlo o ejecutarlo en tu equipo o dispositivo | Gemini si necesitas la máxima capacidad gestionada |
| **Imagen** | Modelo de difusión que genera imágenes de alta calidad a partir de texto | Necesitas imágenes a partir de una descripción | Veo si necesitas vídeo |
| **Veo** | Genera vídeo a partir de descripciones de texto o de imágenes fijas | Necesitas vídeo | Imagen o los modelos de imagen de Gemini si basta una imagen fija |

#### Gemini

Familia de modelos multimodales de Google; da servicio a muchas soluciones (la aplicación Gemini, Gemini para Google Workspace, Gemini Enterprise). La lista de modelos de Agent Platform incluye varias generaciones y tamaños (por ejemplo, versiones Pro, Flash y Flash-Lite), consultada el 4 de diciembre de 2026: los nombres cambian a menudo, así que para un proyecto consulta la [lista vigente](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models). *Ejemplo:* un asistente que lee la foto de un tique y responde por escrito cuánto se gastó.

#### Gemma

Familia de modelos **abiertos** pensada para desarrolladores. Algunas variantes, como Gemma 3n, están diseñadas para ejecutarse en dispositivos con pocos recursos, y hay variantes especializadas (por ejemplo, para código o medicina). *Ejemplo:* un fabricante ejecuta Gemma en sus servidores, sin enviar datos fuera, para clasificar incidencias.

#### Imagen

Modelo de **difusión** de texto a imagen. *Ejemplo:* generar fotos de ambiente para un catálogo.

> **Nombres vigentes (consultado el 4 de diciembre de 2026).** La guía del examen sigue citando Imagen, pero la [página de modelos de Google AI Studio](https://aistudio.google.com/docs/models) marca **Imagen 4 como cerrado** (*shut down*) y no indica un sustituto; los modelos de imagen que lista como vigentes son de la familia Gemini (Nano Banana). Para el examen, asocia Imagen a «texto a imagen»; para un proyecto nuevo, consulta la lista vigente.

#### Veo

Genera **vídeo** a partir de texto o de imágenes fijas. La lista de modelos de Agent Platform incluye Veo 3.1 como disponible de forma general (4 de diciembre de 2026). *Ejemplo:* una marca crea un anuncio corto a partir de una foto de producto y una descripción.

**Trampa típica.** Pensar que Gemma es «la versión pequeña de la aplicación Gemini». Gemma son modelos abiertos para que los desarrolladores los adapten y desplieguen; la aplicación Gemini es un producto para usuarios.

## Puntos clave para el examen

- La IA generativa es una aplicación del ML que crea contenido; los LLM son modelos fundacionales de lenguaje.
- Supervisado: con etiquetas. No supervisado: sin ellas. Por refuerzo: con recompensas y penalizaciones.
- Estructurado/no estructurado y etiquetado/no etiquetado son ejes distintos.
- Calidad (exactos, completos, coherentes, relevantes) y accesibilidad (disponibles, usables, con formato) van juntas.
- El ciclo: ingesta, preparación, entrenamiento, despliegue y gestión. Versiones con Model Registry; deriva con Model Monitoring.
- El modelo se elige por modalidad, contexto, seguridad, disponibilidad, coste, rendimiento y personalización, no por tamaño.
- Capas: infraestructura, modelos, plataformas, agentes y aplicaciones.
- Gemini: multimodal. Gemma: abierto y local. Imagen: imágenes por difusión. Veo: vídeo.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader).
- Google Cloud, [modelos de Agent Platform](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models).
- Google, [modelos en AI Studio](https://aistudio.google.com/docs/models).
