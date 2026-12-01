# Técnicas para mejorar los resultados

Este módulo desarrolla la tercera sección, alrededor del **20 %** del examen: por qué fallan los modelos y qué se hace para que respondan mejor.

## Objetivos de aprendizaje

- **Task 3.1.** Describir cómo superar las limitaciones de los modelos fundacionales.
- **Task 3.2.** Describir las técnicas de *prompt engineering*.
- **Task 3.3.** Identificar las técnicas de *grounding* y sus usos.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 3.1.1 | Limitaciones | [Limitaciones de los modelos](#limitaciones-de-los-modelos) |
| 3.1.2 | Prácticas para abordarlas | [Qué hacer con cada limitación](#qué-hacer-con-cada-limitación) |
| 3.1.3 | Vigilancia y evaluación | [Vigilar y evaluar](#vigilar-y-evaluar) |
| 3.2.1 | Qué es prompt engineering | [Qué es el prompt engineering](#qué-es-el-prompt-engineering) |
| 3.2.2 | Técnicas | [Técnicas de prompting](#técnicas-de-prompting) |
| 3.2.3 | Técnicas avanzadas | [Técnicas avanzadas](#técnicas-avanzadas) |
| 3.3.1 | Grounding y sus fuentes | [Grounding](#grounding) |
| 3.3.2 | Cómo afecta RAG | [RAG](#rag) |
| 3.3.3 | Oferta de grounding de Google Cloud | [Grounding en Google Cloud](#grounding-en-google-cloud) |
| 3.3.4 | Parámetros | [Parámetros de muestreo](#parámetros-de-muestreo) |

## Teoría

### Tarea 3.1: limitaciones

#### Limitaciones de los modelos

| Limitación | Qué es | Ejemplo |
|---|---|---|
| Dependencia de los datos | Con datos sesgados o incompletos, peores salidas | Ignora un mercado que no estaba en los datos |
| Fecha de corte | No conoce lo posterior a su entrenamiento | No sabe el precio de hoy |
| Sesgo | Amplifica los de los datos | Anuncios de empleo con lenguaje sesgado |
| Equidad | Trato desigual entre grupos | Peores respuestas en un idioma |
| Alucinaciones | Salidas que no son correctas ni se basan en información real | Cita una ley inexistente |
| Casos límite | Situaciones raras que muestran sus debilidades | Una fecha poco habitual |

#### Qué hacer con cada limitación

| Práctica | Qué hace | Encaja con |
|---|---|---|
| **Grounding** | Conecta la salida con fuentes verificables | Alucinaciones, fecha de corte |
| **RAG** | Recupera información y la añade al *prompt* | Datos internos o cambiantes |
| ***Prompt engineering*** | Mejora las instrucciones | Formato, tono, precisión |
| **Ajuste fino** (*fine-tuning*) | Mejora el modelo en una tarea o dominio | Estilo o tarea muy especializados |
| **Persona en el bucle** (HITL) | Revisión humana | Decisiones de alto riesgo, contenido sensible |

Orden razonable: primero el *prompt*, luego grounding o RAG, y el ajuste fino cuando lo anterior no basta. El ajuste fino **no** es la forma de mantener al día datos que cambian cada hora: para eso está RAG.

La revisión humana puede ser **antes** de publicar o **después**, con comentarios que mejoran el sistema.

#### Vigilar y evaluar

- **Indicadores clave** (KPI) y seguimiento del rendimiento.
- **Versiones** con Model Registry.
- **Deriva** (*drift*) con Model Monitoring: el acierto cambia con el tiempo.
- **Feature Store** para gestionar las características.
- **Pipelines** para automatizar.
- **Parches de seguridad** y **actualización automática** de modelos.

### Tarea 3.2: prompts

#### Qué es el prompt engineering

Es el arte y la ciencia de crear entradas eficaces para sacar más partido a un modelo. Es la palanca más barata: no cambia el modelo.

#### Técnicas de prompting

| Técnica | Cómo | Cuándo |
|---|---|---|
| ***Zero-shot*** | Sin ejemplos | Tarea sencilla |
| ***One-shot*** | Un ejemplo | Mostrar el formato |
| ***Few-shot*** | Varios ejemplos | Formato o criterio con matices |
| **De rol** | Asignar una personalidad | Fijar tono y enfoque |
| **Encadenado** | Conversación en varios pasos | Tareas largas |

#### Técnicas avanzadas

| Técnica | Cómo | Cuándo |
|---|---|---|
| **Cadena de razonamiento** (*chain-of-thought*) | Guiar con pasos intermedios | Problemas de varios pasos |
| **ReAct** | Alternar razonar y actuar con herramientas | Agentes que consultan datos |
| ***Metaprompting*** | Usar un *prompt* para crear o mejorar otros | Estandarizar plantillas |

### Tarea 3.3: grounding

#### Grounding

| Fuente | Qué es | Ejemplo |
|---|---|---|
| **Propia** (*first-party*) | Datos de la empresa | Políticas internas |
| **De terceros** | Datos de otra organización | Datos de mercado contratados |
| **Del mundo** | Información pública | Noticias con Google Search |

#### RAG

```mermaid
flowchart LR
    P["❓ <b>Pregunta</b>"] --> R["🔎 <b>Recuperar</b><br/>información relevante"]
    R --> A["🧩 <b>Aumentar</b><br/>añadirla al prompt"]
    A --> G["✨ <b>Generar</b><br/>respuesta apoyada en ella"]
    G -.->|"opcional"| R
    class P dato
    class R,A proceso
    class G gen
```

```nodos
P:
  titulo: Pregunta
  texto: Lo que pide la persona.
R:
  titulo: Recuperación
  texto: Busca en fuentes externas lo relevante para la pregunta.
A:
  titulo: Aumento
  texto: Incorpora lo recuperado al prompt.
G:
  concepto: rag
```

RAG hace las respuestas más actuales y verificables, pero su calidad depende de lo que recupera: si el documento es erróneo, la respuesta también.

#### Grounding en Google Cloud

| Opción | Elígela si… |
|---|---|
| **RAG ya montado con Agent Search** | Tienes documentos o una web y quieres poco trabajo |
| **API de RAG** | Necesitas controlar la recuperación |
| **Grounding con Google Search** | Necesitas información pública y actual |

#### Parámetros de muestreo

| Parámetro | Qué controla |
|---|---|
| **Recuento de *tokens*** | Trozos de texto que procesa. Un *token* equivale a unos cuatro caracteres |
| **Temperatura** | Aleatoriedad. En Gemini va de 0 a 2, con 1 como valor inicial recomendado. Con 0 elige lo más probable |
| **Top-p** | Considera los *tokens* más probables hasta sumar esa probabilidad. Más bajo, menos aleatorio |
| **Filtros de seguridad** | Bloquean contenido dañino |
| **Longitud de salida** | Máximo de *tokens* generados |

**Ejemplo de top-p.** Si las opciones son «casa» (0,5), «piso» (0,3), «villa» (0,15) y «nave» (0,05), con top-p 0,8 solo se consideran «casa» y «piso» (0,5 + 0,3).

**Trampa**: subir la temperatura no hace al modelo más inteligente, sino más variado.

## Puntos clave para el examen

- Fecha de corte: se aborda con grounding o RAG.
- El ajuste fino no mantiene al día datos que cambian.
- Zero, one y few-shot: ninguno, uno o varios ejemplos.
- ReAct razona y actúa; chain-of-thought razona por pasos.
- Grounding: datos propios, de terceros o del mundo.
- Temperatura y top-p controlan la aleatoriedad.
- HITL para decisiones de alto riesgo.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader).
- Google Cloud, [grounding](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview) y [parámetros](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values).
