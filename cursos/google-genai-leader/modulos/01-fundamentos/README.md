# Fundamentos de la IA generativa

Este módulo desarrolla la primera sección del examen, que pesa alrededor del **30 %**. El perfil es de negocio: hay que reconocer conceptos y decidir qué conviene, no programar.

El examen dura 90 minutos, tiene entre 50 y 60 preguntas, cuesta 99 $ más impuestos, no exige requisitos previos y la certificación vale tres años (página oficial, consultada el 2026-11-28).

## Objetivos de aprendizaje

- **Task 1.1.** Describir los conceptos y casos de uso de la IA generativa.
- **Task 1.2.** Describir cómo se usan los tipos de datos y sus implicaciones de negocio.
- **Task 1.3.** Identificar las capas del panorama de la IA generativa.
- **Task 1.4.** Identificar los usos y puntos fuertes de los modelos fundacionales de Google.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 1.1.1 | Conceptos básicos | [Conceptos básicos](#conceptos-básicos) |
| 1.1.2 | Enfoques de aprendizaje automático | [Enfoques de aprendizaje](#enfoques-de-aprendizaje) |
| 1.1.3 | Ciclo de vida y herramientas de Google Cloud | [Ciclo de vida del aprendizaje automático](#ciclo-de-vida-del-aprendizaje-automático) |
| 1.1.4 | Elegir un modelo fundacional | [Elegir un modelo fundacional](#elegir-un-modelo-fundacional) |
| 1.1.5 | Casos de uso: crear, resumir, descubrir y automatizar | [Casos de uso de negocio](#casos-de-uso-de-negocio) |
| 1.1.6 | Tipos de datos en la IA generativa | [Tipos de datos](#tipos-de-datos) |
| 1.1.7 | Calidad y accesibilidad de los datos | [Calidad y accesibilidad](#calidad-y-accesibilidad) |
| 1.1.8 | Datos estructurados y no estructurados | [Tipos de datos](#tipos-de-datos) |
| 1.1.9 | Datos etiquetados y no etiquetados | [Tipos de datos](#tipos-de-datos) |
| 1.2.1 | Calidad y accesibilidad de los datos (la guía lo repite) | [Calidad y accesibilidad](#calidad-y-accesibilidad) |
| 1.2.2 | Datos estructurados y no estructurados (la guía lo repite) | [Tipos de datos](#tipos-de-datos) |
| 1.2.3 | Datos etiquetados y no etiquetados (la guía lo repite) | [Tipos de datos](#tipos-de-datos) |
| 1.3.1 | Infraestructura | [Las capas](#las-capas) |
| 1.3.2 | Modelos | [Las capas](#las-capas) |
| 1.3.3 | Plataformas | [Las capas](#las-capas) |
| 1.3.4 | Agentes | [Las capas](#las-capas) |
| 1.3.5 | Aplicaciones | [Las capas](#las-capas) |
| 1.4.1 | Gemini | [Los modelos de Google](#los-modelos-de-google) |
| 1.4.2 | Gemma | [Los modelos de Google](#los-modelos-de-google) |
| 1.4.3 | Imagen | [Los modelos de Google](#los-modelos-de-google) |
| 1.4.4 | Veo | [Los modelos de Google](#los-modelos-de-google) |

## Teoría

### Tarea 1.1: conceptos y casos de uso

#### Conceptos básicos

| Término | Definición | Ejemplo de negocio |
|---|---|---|
| **Inteligencia artificial** (IA) | Máquinas que hacen tareas que suelen requerir inteligencia humana | Un sistema que detecta fraude |
| **Aprendizaje automático** (ML) | Rama de la IA en la que la máquina aprende de datos | Predecir qué clientes se irán |
| **Aprendizaje profundo** | ML con redes neuronales de muchas capas | Reconocer defectos en fotos |
| **Procesamiento del lenguaje natural** (NLP) | Trabajar con el lenguaje humano | Clasificar correos |
| **IA generativa** | ML que crea contenido nuevo | Redactar descripciones de producto |
| **Modelo fundacional** | Modelo entrenado con muchísimos datos y adaptable a muchas tareas | Un mismo modelo para resumir y traducir |
| **LLM** | Modelo fundacional especializado en lenguaje | Un asistente de atención |
| **Modelo multimodal** | Procesa o genera varios tipos de datos | Describir una foto |
| **Modelo de difusión** | Genera, sobre todo imágenes, refinando ruido paso a paso | Crear imágenes de campaña |
| ***Prompt engineering*** | Escribir buenas entradas | Dar contexto, rol y formato |
| ***Prompt tuning*** | Ajustar el modelo aprendiendo una representación de la entrada, sin reentrenarlo entero | Adaptarlo a un tono con pocos recursos |

```mermaid
flowchart TB
    subgraph IA["🤖 <b>Inteligencia artificial</b>"]
        subgraph ML["📈 <b>Aprendizaje automático</b>"]
            subgraph GEN["✨ <b>IA generativa</b>"]
                FM["🧱 <b>Modelos fundacionales</b><br/>adaptables a muchas tareas"]
                LLM["💬 <b>LLM</b><br/>especializados en lenguaje"]
                FM --> LLM
            end
        end
    end
    class FM,LLM gen
```

```nodos
IA:
  titulo: Inteligencia artificial
  texto: El campo completo. Incluye sistemas de reglas que no aprenden.
ML:
  titulo: Aprendizaje automático
  texto: Sistemas que aprenden de datos en lugar de seguir solo reglas escritas a mano.
GEN:
  titulo: IA generativa
  texto: Aplicación del aprendizaje automático que crea contenido nuevo.
FM:
  concepto: modelo-fundacional
LLM:
  concepto: llm
```

#### Enfoques de aprendizaje

| Enfoque | Con qué aprende | Cuándo | Ejemplo |
|---|---|---|---|
| **Supervisado** | Datos etiquetados | Predecir una salida conocida | Estimar el precio de una vivienda |
| **No supervisado** | Datos sin etiquetar | Encontrar grupos o patrones | Segmentar clientes |
| **Por refuerzo** | Recompensas y penalizaciones | Decidir una secuencia de acciones | Optimizar rutas de reparto |

#### Ciclo de vida del aprendizaje automático

La guía del examen distingue cinco etapas y pide conocer las herramientas de Google Cloud de cada una, pero no las enumera. El cuaderno de estudio oficial junta la ingesta y la preparación en una sola etapa. La tabla recoge las herramientas que la documentación oficial asocia a cada etapa:

| Etapa | Qué se hace | Herramientas de Google Cloud |
|---|---|---|
| Ingesta de datos | Recogerlos | Cloud Storage, como origen de los conjuntos de datos |
| Preparación | Limpiarlos y transformarlos | Conjuntos de datos gestionados de Agent Platform (*managed datasets*) |
| Entrenamiento | Crear el modelo | Agent Platform, con AutoML o entrenamiento a medida |
| Despliegue | Ponerlo a disposición | Agent Platform |
| Gestión | Mantenerlo en el tiempo | Model Registry (versiones), Model Monitoring (deriva), Pipelines (automatización) |

**Ejemplo de principio a fin.** Una aseguradora recoge partes (ingesta), elimina duplicados (preparación), entrena un clasificador con AutoML (entrenamiento), lo publica para su web (despliegue) y vigila si su acierto baja (gestión).

> 🔎 **Investiga tú:** las fuentes oficiales consultadas (guía del examen, cuaderno de estudio y la [introducción a Agent Platform](https://docs.cloud.google.com/vertex-ai/docs/start/introduction-unified-platform), el 4 de diciembre de 2026) no dicen qué otros productos corresponden a la ingesta y a la preparación. Busca en la documentación de Google Cloud qué papel dan a Pub/Sub, Dataflow, BigQuery y Feature Store en un proyecto de aprendizaje automático y decide en qué etapa encaja cada uno.

#### Elegir un modelo fundacional

| Factor | Pregunta que responde |
|---|---|
| Modalidad | ¿Texto, imagen, audio o vídeo? |
| Ventana de contexto | ¿Cuánta información debe tener en cuenta? Más contexto cuesta más |
| Seguridad | ¿Qué datos va a tratar? |
| Disponibilidad y fiabilidad | ¿Qué garantías bajo carga? |
| Coste | ¿Qué presupuesto hay? |
| Rendimiento | ¿Qué equilibrio entre acierto, velocidad y eficiencia? |
| Ajuste y personalización | ¿Hace falta adaptarlo al dominio? |

#### Casos de uso de negocio

| Verbo | Qué hace | Ejemplo |
|---|---|---|
| **Crear** | Genera contenido nuevo: texto, imágenes, código o vídeo | Borradores de campaña |
| **Resumir** | Condensa información | Actas de reuniones |
| **Descubrir** | Encuentra la información en el momento justo | Buscar en la documentación interna |
| **Automatizar** | Hace tareas antes manuales | Rellenar formularios desde correos |

### Tarea 1.2: los datos

#### Tipos de datos

| Tipo | Qué es | Ejemplo | Implicación |
|---|---|---|---|
| **Estructurados** | Organizados y fáciles de buscar, a menudo en bases relacionales | Tabla de ventas | Listos para analizar |
| **No estructurados** | Sin estructura predefinida | Correos, fotos, vídeos | Suelen ser la mayoría y la IA generativa los aprovecha |
| **Etiquetados** | Con una marca asociada | Fotos con el nombre del producto | Sirven para aprendizaje supervisado; etiquetar cuesta |
| **No etiquetados** | Sin marcas | Grabaciones sin clasificar | Sirven para aprendizaje no supervisado y para entrenar modelos fundacionales |

Son dos clasificaciones **independientes**: una foto puede ser no estructurada y estar etiquetada.

#### Calidad y accesibilidad

| Característica | Si falla |
|---|---|
| Completitud | Faltan casos y el modelo los ignora |
| Coherencia | El mismo dato aparece de formas distintas |
| Relevancia | Los datos no sirven para el problema |
| Disponibilidad | No se puede acceder cuando hace falta |
| Coste | Obtenerlos sale más caro que el beneficio |
| Formato | Hay que transformarlos antes de usarlos |

Un dato de calidad al que no se puede acceder no sirve, y uno accesible pero erróneo hace daño.

### Tarea 1.3: el panorama

#### Las capas

| Capa | Qué es | Implicación de negocio |
|---|---|---|
| **Infraestructura** | Servidores, GPU, TPU y software básico | Coste, escala y rendimiento |
| **Modelos** | Los algoritmos entrenados | Capacidad y calidad |
| **Plataformas** | API, datos y despliegue | Velocidad para construir y controlar |
| **Agentes** | Software que persigue un objetivo con herramientas | Automatizar procesos completos |
| **Aplicaciones** | Lo que usa la persona | Valor visible |

### Tarea 1.4: modelos de Google

#### Los modelos de Google

| Modelo | Punto fuerte | Elígelo si… |
|---|---|---|
| **Gemini** | Multimodal: conversación, creación y preguntas | Necesitas un modelo general y multimodal |
| **Gemma** | Modelos que los desarrolladores pueden adaptar y ejecutar en local | Quieres controlarlo o desplegarlo en tu equipo |
| **Imagen** | Genera imágenes a partir de texto (difusión) | Necesitas imágenes |
| **Veo** | Genera vídeo a partir de texto o imágenes | Necesitas vídeo |

> **Nombres vigentes (2026-11-28).** La guía del examen sigue citando Imagen, pero la página de modelos de Google AI Studio marca **Imagen 4 como cerrado** y ofrece otros modelos de imagen. Para el examen, asocia Imagen a texto a imagen; para un proyecto, consulta la lista vigente.

## Puntos clave para el examen

- La IA generativa es parte del ML, y los LLM son modelos fundacionales de lenguaje.
- Supervisado: con etiquetas. No supervisado: sin ellas. Por refuerzo: con recompensas.
- Estructurado/no estructurado y etiquetado/no etiquetado son ejes distintos.
- El ciclo: ingesta, preparación, entrenamiento, despliegue y gestión.
- Capas: infraestructura, modelos, plataformas, agentes y aplicaciones.
- Gemini es multimodal; Gemma, adaptable y local; Imagen, imágenes; Veo, vídeo.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader).
- Google, [modelos en AI Studio](https://aistudio.google.com/docs/models).
