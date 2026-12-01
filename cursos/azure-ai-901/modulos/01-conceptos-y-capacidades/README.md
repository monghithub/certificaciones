# Conceptos y capacidades de la IA

Este módulo desarrolla el primer dominio del examen AI-901 (**40–45 %**). AI-901 sustituye al AI-900, retirado el 30 de junio de 2026, y conduce a la misma certificación, *Azure AI Fundamentals*.

Se aprueba con **700** puntos. Microsoft pide conocimientos básicos de Python y familiaridad con los recursos de Azure. La guía de estudio, consultada el 2026-11-28, no indica duración ni número de preguntas.

## Objetivos de aprendizaje

- **Task 1.1.** Describir los principios de la IA responsable.
- **Task 1.2.** Identificar componentes y configuraciones de los modelos.
- **Task 1.3.** Identificar las cargas de trabajo de IA.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 1.1.1 | Equidad | [Los seis principios](#los-seis-principios) |
| 1.1.2 | Fiabilidad y seguridad | [Los seis principios](#los-seis-principios) |
| 1.1.3 | Privacidad y seguridad | [Los seis principios](#los-seis-principios) |
| 1.1.4 | Inclusión | [Los seis principios](#los-seis-principios) |
| 1.1.5 | Transparencia | [Los seis principios](#los-seis-principios) |
| 1.1.6 | Responsabilidad | [Los seis principios](#los-seis-principios) |
| 1.2.1 | Cómo funcionan los modelos generativos | [Cómo funcionan](#cómo-funcionan) |
| 1.2.2 | Elegir un modelo | [Elegir un modelo](#elegir-un-modelo) |
| 1.2.3 | Despliegue y parámetros | [Despliegue y parámetros](#despliegue-y-parámetros) |
| 1.3.1 | Escenarios | [Cargas de trabajo](#cargas-de-trabajo) |
| 1.3.2 | Análisis de texto | [Análisis de texto](#análisis-de-texto) |
| 1.3.3 | Voz | [Voz](#voz) |
| 1.3.4 | Visión e imágenes | [Visión e imágenes](#visión-e-imágenes) |
| 1.3.5 | Extracción de información | [Extracción de información](#extracción-de-información) |

## Teoría

### Tarea 1.1: IA responsable

#### Los seis principios

| Principio | Qué significa | Ejemplo de fallo |
|---|---|---|
| **Equidad** (*fairness*) | Tratar a todas las personas de forma justa | Un modelo de préstamos rechaza más a un grupo con el mismo perfil |
| **Fiabilidad y seguridad** (*reliability and safety*) | Funcionar de forma fiable, responder bien a lo inesperado y resistir manipulaciones | Un sistema médico falla ante un caso raro |
| **Privacidad y seguridad** (*privacy and security*) | Proteger los datos personales y de la empresa | El asistente revela datos de otro cliente |
| **Inclusión** (*inclusiveness*) | Que el sistema sirva a todas las personas | Un asistente de voz que no entiende ciertos acentos |
| **Transparencia** (*transparency*) | Entender cómo se decide y qué límites tiene | Nadie sabe que habla con una IA |
| **Responsabilidad** (*accountability*) | Las personas que lo diseñan y despliegan responden de él y mantienen el control | Nadie responde de un error |

**Trampa típica**: *reliability and safety* trata de que el sistema **funcione sin causar daño**; *privacy and security*, de **proteger los datos**.

En Foundry, los **guardarraíles** aplican parte de estos principios: controlan la entrada y la salida de los modelos (odio, contenido sexual, autolesiones, violencia, ataques en los *prompts* o material protegido). En los agentes están en versión preliminar.

### Tarea 1.2: modelos

#### Cómo funcionan

Un modelo generativo de lenguaje divide el texto en ***tokens***, los representa como vectores (*embeddings*), usa la **atención** para relacionarlos y **predice el siguiente *token***, una y otra vez. No consulta una base de datos: genera lo más probable, y por eso puede **alucinar**.

```mermaid
flowchart LR
    T["✂️ <b>Tokens</b><br/>el texto se divide"] --> E["🔢 <b>Embeddings</b><br/>vectores con significado"]
    E --> A["🎯 <b>Atención</b><br/>relaciona los tokens"]
    A --> P["🎲 <b>Predicción</b><br/>siguiente token"]
    P -.->|"se repite"| T
    class T dato
    class E,A dl
    class P gen
```

```nodos
T:
  concepto: token
E:
  titulo: Embeddings
  texto: Representación numérica que acerca los significados parecidos.
A:
  titulo: Atención
  texto: Mecanismo que pondera qué partes del texto importan para cada token.
P:
  titulo: Predicción
  texto: El modelo elige el siguiente token según su probabilidad y los parámetros.
```

#### Elegir un modelo

El catálogo de **Foundry Models** tiene más de 10 000 modelos, en dos grupos: los que **vende Azure** (alojados por Microsoft, con su soporte y acuerdos de servicio) y los de **socios y comunidad**.

| Necesidad | Capacidad que buscar |
|---|---|
| Conversar o redactar | Generación de texto |
| Entender fotos en la pregunta | Modelo multimodal con visión |
| Crear imágenes | Modelo de generación de imágenes |
| Responder de viva voz | Modelo con audio |
| Buscar por significado | Modelo de *embeddings* |
| Problemas de varios pasos | Modelo de razonamiento |
| Respuesta rápida y barata | Modelo pequeño |

Para comparar se usan la clasificación y las métricas del catálogo. Elegir un modelo adecuado es responsabilidad de quien lo usa.

#### Despliegue y parámetros

| Tipo de despliegue | Dónde se procesa | Elígelo si… |
|---|---|---|
| **Global Standard** | En cualquier región, pago por *token* | Punto de partida, con la cuota más alta |
| **Data Zone Standard** | En la zona de datos (por ejemplo, la UE), pago por *token* | Los datos no deben salir de la zona |
| **Standard** | En la geografía de Azure, pago por *token* | Hay requisitos de ubicación más estrictos |
| **Provisioned** (Global, Data Zone o Regional) | Capacidad reservada (PTU) | El tráfico es alto y previsible |
| **Batch** (Global o Data Zone) | Asíncrono, con objetivo de 24 horas; el Global cuesta un 50 % menos que Global Standard | El trabajo no urge |
| **Developer** | Solo para evaluar modelos ajustados; sin acuerdo de servicio | Pruebas de un ajuste fino |

| Parámetro | Efecto |
|---|---|
| **Temperatura** (0 a 2) | Más alta, más aleatoria; más baja, más centrada |
| **top_p** | Otra forma de controlar la aleatoriedad |
| **Máximo de *tokens*** | Limita la longitud |

Microsoft recomienda cambiar **temperatura o top_p, pero no los dos** a la vez. Estas técnicas no se recomiendan para modelos de razonamiento.

### Tarea 1.3: cargas de trabajo

#### Cargas de trabajo

| Escenario | Carga |
|---|---|
| Redactar respuestas | IA generativa |
| Completar una tarea con herramientas | IA con agentes |
| Medir la opinión de las reseñas | Análisis de texto |
| Transcribir reuniones | Voz |
| Detectar cascos en fotos de obra | Visión artificial |
| Sacar el importe de las facturas | Extracción de información |

#### Análisis de texto

| Técnica | Qué obtiene | Ejemplo |
|---|---|---|
| **Palabras clave** | Los temas principales | «entrega», «retraso» |
| **Entidades** | Personas, lugares, fechas, importes | «Madrid», «3 de mayo» |
| **Sentimiento** | Opinión positiva, negativa o neutra | Reseña negativa |
| **Resumen** | Texto más corto | Acta en cinco líneas |

> **Disponibilidad (2026-11-28).** En Azure Language, Microsoft clasifica la extracción de frases clave, el sentimiento y el resumen como **funciones heredadas**, con fin de soporte el 31 de marzo de 2029. Para trabajo nuevo recomienda la detección de datos personales, la de idioma, las entidades y el análisis de textos de salud. Las técnicas siguen en el examen y pueden hacerse con un modelo generativo.

#### Voz

- **Reconocimiento** (*speech to text*): en tiempo real, rápida para ficheros o por lotes, y con modelos a medida.
- **Síntesis** (*text to speech*): voces neuronales; con SSML se ajustan pausas, tono o velocidad.
- Además: traducción de voz, identificación del idioma y evaluación de la pronunciación.

#### Visión e imágenes

| Necesidad | Técnica |
|---|---|
| ¿Qué es esta imagen? | Clasificación |
| ¿Qué objetos hay y dónde? | Detección de objetos |
| ¿Qué texto contiene? | OCR |
| Describirla o responder sobre ella | Modelo multimodal |
| Crear una imagen | Modelo de generación |

#### Extracción de información

Consiste en convertir contenido no estructurado en **datos estructurados**: campos de un documento, texto de una imagen, transcripción y temas de un audio, escenas de un vídeo. El resultado suele llevar una **puntuación de confianza**, que sirve para decidir qué revisa una persona.

**Ejemplo.** Con un umbral de 0,80, una factura con el importe leído con confianza 0,62 va a revisión y otra con 0,97 se procesa sola.

## Puntos clave para el examen

- Seis principios: equidad, fiabilidad y seguridad, privacidad y seguridad, inclusión, transparencia y responsabilidad.
- El modelo predice tokens; por eso puede alucinar.
- Global Standard para empezar; Data Zone si los datos no deben salir; Provisioned para tráfico previsible; Batch si no urge.
- Cambia temperatura o top_p, no los dos.
- Clasificar dice qué es; detectar, qué hay y dónde.
- La confianza decide qué revisa una persona.

## Referencias

- Microsoft, [guía de estudio de AI-901](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901).
- Microsoft, [IA responsable](https://learn.microsoft.com/en-us/azure/machine-learning/concept-responsible-ai) y [guardarraíles](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview).
- Microsoft, [modelos](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview), [tipos de despliegue](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types) y [prompts](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering).
- Microsoft, [Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview), [Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview) y [Vision](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview).
