# Oferta de IA generativa de Google Cloud

Este módulo desarrolla la segunda sección, la de más peso: alrededor del **35 %**. Lo importante es asociar cada necesidad de negocio con el producto adecuado.

Los nombres son los de la guía vigente, que ya usa **Gemini Enterprise Agent Platform**. La documentación de Vertex AI se presenta hoy con ese nombre, y en algunas direcciones y bibliotecas todavía aparece «Vertex AI».

## Objetivos de aprendizaje

- **Task 2.1.** Describir los puntos fuertes de Google Cloud.
- **Task 2.2.** Describir las soluciones listas para usar en el trabajo.
- **Task 2.3.** Describir las que mejoran la experiencia del cliente.
- **Task 2.4.** Describir las que usan los desarrolladores.
- **Task 2.5.** Definir las herramientas de los agentes.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 2.1.1 | Enfoque centrado en la IA | [Por qué Google Cloud](#por-qué-google-cloud) |
| 2.1.2 | Plataforma preparada para la empresa | [Por qué Google Cloud](#por-qué-google-cloud) |
| 2.1.3 | Ecosistema integrado | [Por qué Google Cloud](#por-qué-google-cloud) |
| 2.1.4 | Enfoque abierto | [Por qué Google Cloud](#por-qué-google-cloud) |
| 2.1.5 | Infraestructura optimizada | [Infraestructura](#infraestructura) |
| 2.1.6 | Control de los datos | [Control y democratización](#control-y-democratización) |
| 2.1.7 | Democratizar el desarrollo | [Control y democratización](#control-y-democratización) |
| 2.2.1 | Aplicación Gemini y Gems | [Productividad](#productividad) |
| 2.2.2 | Gemini Enterprise | [Productividad](#productividad) |
| 2.2.3 | Gemini para Google Workspace | [Productividad](#productividad) |
| 2.3.1 | Búsqueda externa | [Búsqueda](#búsqueda) |
| 2.3.2 | Experiencia del cliente | [Atención al cliente](#atención-al-cliente) |
| 2.4.1 | Agent Platform | [Agent Platform](#agent-platform) |
| 2.4.2 | Oferta de RAG | [RAG en Google Cloud](#rag-en-google-cloud) |
| 2.4.3 | Agentes a medida | [Agentes a medida](#agentes-a-medida) |
| 2.5.1 | Cómo usan herramientas los agentes | [Tipos de herramientas](#tipos-de-herramientas) |
| 2.5.2 | Servicios y API | [Servicios y API](#servicios-y-api) |
| 2.5.3 | Agent Studio o Google AI Studio | [Agent Studio o Google AI Studio](#agent-studio-o-google-ai-studio) |

## Teoría

### Tarea 2.1: puntos fuertes

#### Por qué Google Cloud

| Punto fuerte | Qué significa | Ejemplo |
|---|---|---|
| **Centrado en la IA** | La IA está en el núcleo de sus productos y se actualiza con sus avances | Acceso a modelos nuevos sin cambiar de plataforma |
| **Preparado para la empresa** | Responsable, seguro, privado, fiable y escalable | Un banco puede usarlo con sus controles |
| **Ecosistema** | IA integrada en Workspace, la nube y la búsqueda | Resumir una reunión en Meet |
| **Enfoque abierto** | Elegir modelos propios, de terceros o abiertos | Combinar Gemini con un modelo abierto |

#### Infraestructura

- **AI Hypercomputer**: conjunto de hardware especializado, software abierto y modelos de consumo flexibles.
- **TPU** (*Tensor Processing Unit*): chips diseñados por Google para acelerar el aprendizaje automático. Encajan con modelos grandes y muchas operaciones con matrices.
- **GPU**: aceleradores de uso más general.
- **Centros de datos y nube**: escala sin comprar equipos.
- **En el borde** (*edge*): ejecutar cerca de donde ocurre la acción, con LiteRT o con Gemini Nano en el dispositivo.

#### Control y democratización

- **Control**: seguridad, privacidad, gobierno y elección entre soluciones listas o a medida. La empresa controla sus datos.
- **Democratización**: herramientas de poco o ningún código, modelos preentrenados y API, para que más personas construyan.

### Tarea 2.2: trabajo con IA

#### Productividad

| Producto | Qué hace | Elígelo si… |
|---|---|---|
| **Aplicación Gemini** | Asistente conversacional: escribir, resumir, traducir, crear imágenes | Cada persona necesita un asistente |
| **Gemini Advanced** | Más funciones y protección empresarial, según la guía de estudio | Hace falta más capacidad |
| **Gems** | Asistentes personalizados dentro de Gemini | Repites la misma tarea con las mismas instrucciones |
| **Gemini Enterprise** | Búsqueda interna, asistente y plataforma de agentes sobre los datos de la empresa | Hay que encontrar información repartida en sistemas internos |
| **Gemini Notebook** | Asistente de investigación basado en las fuentes que subes | Quieres respuestas apoyadas en tus documentos |
| **Gemini para Google Workspace** | IA dentro de Gmail, Docs, Slides o Meet | Ya trabajas en Workspace |
| **Gemini para Google Cloud** | Ayuda a programar, operar, analizar y proteger en la nube | Tu equipo técnico usa Google Cloud |

Gemini Notebook es el nombre que usa la guía; su web sigue en `notebooklm.google.com`.

### Tarea 2.3: experiencia del cliente

#### Búsqueda

- **Agent Search en Gemini Enterprise Agent Platform**: búsqueda y recomendaciones para la web o la aplicación de la empresa.
- **Google Search**: información pública y actual.

#### Atención al cliente

La guía del examen lo llama **Customer Engagement Suite**; la guía de estudio usa **Gemini Enterprise for Customer Experience**. Conviene reconocer los dos nombres.

| Necesidad | Guía del examen | Guía de estudio |
|---|---|---|
| Un agente virtual que conversa con clientes | Conversational Agents | Customer Experience Agent Studio |
| Ayudar en directo a una persona del centro de contacto | Agent Assist | Agent Assist |
| Analizar las conversaciones | Conversational Insights | Customer Experience Insights |
| El centro de contacto completo en la nube | Contact Center as a Service | Contact Center as a Service (CCaaS) |

```mermaid
flowchart LR
    C["👤 <b>Cliente</b>"] --> V["🤖 <b>Agente virtual</b><br/>resuelve lo habitual"]
    V -->|"caso complejo"| H["🧑‍💼 <b>Persona</b>"]
    A["💡 <b>Agent Assist</b><br/>sugiere en directo"] --> H
    V --> I["📊 <b>Insights</b><br/>analiza conversaciones"]
    H --> I
    class C dato
    class V,A,I servicio
    class H accion
```

```nodos
C:
  titulo: Cliente
  texto: Llega por teléfono, chat u otro canal.
V:
  concepto: conversational-agents
H:
  titulo: Persona del centro de contacto
  texto: Atiende los casos que requieren criterio o empatía.
A:
  concepto: agent-assist
I:
  concepto: conversational-insights
```

### Tarea 2.4: desarrolladores

#### Agent Platform

**Gemini Enterprise Agent Platform** es la plataforma unificada para construir, entrenar, desplegar y gestionar modelos y agentes.

| Pieza | Para qué |
|---|---|
| **Model Garden** | Elegir modelos de Google, de terceros o abiertos |
| **Agent Platform AutoML** | Entrenar con pocos conocimientos técnicos |
| **Entrenamiento a medida** | Control total con un marco de ML |
| **Agent Search** | Búsqueda y RAG ya montados |
| **Feature Store, Pipelines, Model Registry, Model Monitoring** | Operar los modelos (MLOps) |

#### RAG en Google Cloud

| Opción | Elígela si… |
|---|---|
| **RAG ya montado con Agent Search** | Quieres resultados rápidos con poco trabajo |
| **API de RAG (RAG Engine)** | Necesitas controlar cómo se recupera, con un servicio gestionado |

#### Agentes a medida

Un **agente** persigue un objetivo observando y actuando con herramientas. Se compone de **modelo**, **herramientas** y un **bucle de razonamiento** (observar, interpretar, razonar y actuar).

| Tipo | Cómo se define |
|---|---|
| Determinista | Caminos predefinidos |
| Generativo | Lenguaje natural con un LLM |
| Híbrido | Combina los dos |

**Agent Studio** ofrece un lienzo de poco código, y Agent Platform incluye también un kit de desarrollo para agentes en código.

### Tarea 2.5: herramientas de los agentes

#### Tipos de herramientas

| Tipo | Para qué | Ejemplo |
|---|---|---|
| **Extensiones** | Conectar con servicios externos por API | Consultar el tiempo |
| **Funciones** | Acciones concretas definidas por la empresa | Crear un pedido |
| **Almacenes de datos** | Dar acceso a información | Catálogo de productos |
| **Complementos** | Añadir capacidades e integraciones | Integrar una aplicación |

#### Servicios y API

| Necesidad | Servicio |
|---|---|
| Guardar ficheros | Cloud Storage |
| Ejecutar código sin gestionar servidores | Cloud Run y Cloud Run functions (en la guía, Cloud Functions) |
| Pasar voz a texto | Speech-to-Text API |
| Pasar texto a voz | Text-to-Speech API |
| Traducir texto | Translation API |
| Traducir documentos y conservar el formato | Document Translation API |
| Extraer datos de documentos | Document AI API |
| Analizar imágenes | Cloud Vision API |
| Analizar vídeo | Cloud Video Intelligence API |
| Sentimiento, entidades y clasificación de texto | Natural Language API |
| Descubrir y activar API | Google Cloud API Library |

#### Agent Studio o Google AI Studio

| | Google AI Studio | Agent Studio |
|---|---|---|
| Para qué | Prototipos rápidos con la API de Gemini | Aplicaciones de producción a escala |
| Coste de entrada | Gratuito, según la guía de estudio | Según el consumo en Google Cloud |
| Elígelo si… | Estás probando una idea | Necesitas seguridad, gobierno y escala de empresa |

## Puntos clave para el examen

- Agent Platform es el nombre actual de la plataforma que la documentación antigua llama Vertex AI.
- Gemini Enterprise busca en los datos internos; Agent Search, en tu web o aplicación.
- Agent Assist ayuda a la persona; Conversational Agents habla con el cliente; Insights analiza.
- AI Studio para prototipos; Agent Studio para producción.
- Document Translation conserva el formato; Document AI extrae datos.
- Extensiones, funciones, almacenes de datos y complementos son las herramientas de los agentes.
- RAG montado con Agent Search: poco trabajo. API de RAG: más control.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader).
- Google Cloud, [Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs) y [Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/).
- Google Cloud, [TPU](https://cloud.google.com/tpu).
