# Oferta de IA generativa de Google Cloud

Este módulo desarrolla la segunda sección, la de más peso: alrededor del **35 %** del examen. Lo importante es **asociar cada necesidad de negocio con el producto adecuado** y saber por qué no encajan los productos vecinos.

> **Nombres vigentes (consultado el 4 de diciembre de 2026).** La guía usa **Gemini Enterprise Agent Platform** (o solo «Agent Platform») para la plataforma que la documentación antigua llama **Vertex AI**; muchas direcciones y bibliotecas siguen diciendo «vertex-ai». **Agent Search** es el nombre actual del producto que antes se llamó Vertex AI Search, AI Applications o Agent Builder, según su [página de introducción](https://docs.cloud.google.com/generative-ai-app-builder/docs/introduction). La suite de atención al cliente aparece como **Customer Engagement Suite** en la guía del examen y como **Gemini Enterprise for Customer Experience** en la guía de estudio y en la documentación.

## Objetivos de aprendizaje

- **Task 2.1.** Describir los puntos fuertes de Google Cloud en la IA generativa.
- **Task 2.2.** Describir las soluciones de Google para mejorar la productividad en el trabajo.
- **Task 2.3.** Describir las soluciones para mejorar la experiencia del cliente.
- **Task 2.4.** Describir las soluciones para que los desarrolladores construyan con IA.
- **Task 2.5.** Describir cómo usan herramientas los agentes y qué servicios las proporcionan.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 2.1.1 | Enfoque centrado en la IA | [Centrado en la IA](#centrado-en-la-ia) |
| 2.1.2 | Plataforma preparada para la empresa | [Preparada para la empresa](#preparada-para-la-empresa) |
| 2.1.3 | Ecosistema integrado | [Ecosistema integrado](#ecosistema-integrado) |
| 2.1.4 | Enfoque abierto | [Enfoque abierto](#enfoque-abierto) |
| 2.1.5 | Infraestructura optimizada para la IA | [Infraestructura optimizada](#infraestructura-optimizada) |
| 2.1.6 | Control de los datos | [Control de los datos](#control-de-los-datos) |
| 2.1.7 | Democratizar el desarrollo | [Democratizar el desarrollo](#democratizar-el-desarrollo) |
| 2.2.1 | Aplicación Gemini, Gemini Advanced y Gems | [Aplicación Gemini y Gems](#aplicación-gemini-y-gems) |
| 2.2.2 | Gemini Enterprise | [Gemini Enterprise](#gemini-enterprise) |
| 2.2.3 | Gemini para Google Workspace | [Gemini para Google Workspace](#gemini-para-google-workspace) |
| 2.3.1 | Búsqueda externa | [Búsqueda para clientes](#búsqueda-para-clientes) |
| 2.3.2 | Customer Engagement Suite | [Atención al cliente](#atención-al-cliente) |
| 2.4.1 | Agent Platform | [Agent Platform](#agent-platform) |
| 2.4.2 | Oferta de RAG | [RAG en Google Cloud](#rag-en-google-cloud) |
| 2.4.3 | Agentes a medida | [Agentes a medida](#agentes-a-medida) |
| 2.5.1 | Cómo usan herramientas los agentes | [Tipos de herramientas](#tipos-de-herramientas) |
| 2.5.2 | Servicios y API para las herramientas | [Servicios y API](#servicios-y-api) |
| 2.5.3 | Agent Studio o Google AI Studio | [Agent Studio o Google AI Studio](#agent-studio-o-google-ai-studio) |

## Teoría

### Tarea 2.1: puntos fuertes de Google Cloud

La guía de estudio resume así la propuesta de Google: es una empresa centrada en la IA, integra la IA generativa en su ecosistema, mantiene a sus clientes al día con los últimos avances, pone la seguridad y la ética en primer plano, ofrece una base de nivel empresarial y un enfoque abierto.

#### Centrado en la IA

**Qué es.** Google se presenta como una empresa *AI-first*: la IA está en el núcleo de sus productos y sus avances de investigación llegan a la plataforma. **Valor:** acceso a modelos nuevos sin cambiar de proveedor ni de herramientas. **Ejemplo:** una empresa que empezó con un modelo Gemini cambia a una versión más reciente desde la misma plataforma. **Trampa:** «centrado en la IA» no significa que todo deba resolverse con IA generativa; el caso de uso sigue mandando.

#### Preparada para la empresa

**Qué es.** Una plataforma responsable, segura, privada, fiable y escalable. **Valor:** permite pasar de una prueba a producción con los controles que exige una empresa regulada. **Ejemplo:** un banco usa la plataforma con control de identidades, registros y sus datos sin compartir. **Trampa:** confundir «preparada para la empresa» con «gratuita»: la versión de empresa se paga por consumo.

#### Ecosistema integrado

**Qué es.** La IA generativa está integrada en los productos de Google: Workspace, Google Cloud, la búsqueda. **Valor:** las personas usan la IA donde ya trabajan, sin herramientas nuevas. **Ejemplo:** resumir una reunión en Meet y enviar el resumen desde Gmail. **Trampa:** creer que hay que construir una aplicación para aprovechar la IA en la ofimática; ya viene integrada.

#### Enfoque abierto

**Qué es.** Libertad para elegir modelos de Google, de terceros o abiertos, y herramientas abiertas. **Valor:** flexibilidad y menos dependencia de un solo proveedor. **Ejemplo:** una empresa usa Gemini para el chat y un modelo abierto de Model Garden para una tarea concreta. **Trampa:** pensar que en Agent Platform solo hay modelos de Google: Model Garden incluye también modelos de terceros y abiertos.

#### Infraestructura optimizada

| Componente | Qué es | Beneficio |
|---|---|---|
| **AI Hypercomputer** | Arquitectura de Google Cloud que combina hardware optimizado para IA, software abierto y modelos de consumo flexibles | Rendimiento y coste ajustados a cada carga |
| **TPU** (*Tensor Processing Unit*) | Chips diseñados por Google para acelerar el aprendizaje automático | Entrenar y servir modelos grandes de forma eficiente |
| **GPU** | Aceleradores de uso más general | Flexibilidad y compatibilidad con muchos marcos |
| **Centros de datos y nube** | Infraestructura global gestionada por Google | Escala sin comprar equipos |
| **En el borde** (*edge*) | Ejecutar la IA cerca de donde ocurre la acción, con herramientas como LiteRT o con **Gemini Nano**, el modelo más compacto de Google, diseñado para ejecutarse en dispositivos | Baja latencia y funcionamiento sin conexión |

**Ejemplo.** Una cadena de tiendas analiza en la nube las ventas de todo el país, pero ejecuta en el borde, dentro de cada cámara, el modelo que cuenta clientes, porque necesita respuesta inmediata aunque falle la conexión. **Trampa:** las TPU no son «GPU de Google»: son chips diseñados específicamente para el aprendizaje automático.

> **Fuente vigente (consultada el 6 de diciembre de 2026).** La [documentación de AI Hypercomputer](https://docs.cloud.google.com/ai-hypercomputer/docs/overview) lo define como un sistema de supercomputación integrado y optimizado para las cargas de IA y aprendizaje automático, que reúne tres capas: infraestructura optimizada (aceleradores, es decir, GPU de NVIDIA y TPU de Google, además de red y almacenamiento), software abierto (versiones optimizadas de PyTorch, JAX y TensorFlow, y plataformas de orquestación) y opciones de consumo flexibles (por ejemplo, reservas o máquinas virtuales de corta duración). En abril de 2026 Google [anunció](https://cloud.google.com/blog/products/compute/ai-infrastructure-at-next26) la octava generación de TPU, con dos variantes: **TPU 8t**, para el entrenamiento, y **TPU 8i**, para la inferencia y el aprendizaje por refuerzo, que según el anuncio «estarán disponibles pronto» para los clientes de Google Cloud.

#### Control de los datos

**Qué es.** La plataforma da a la empresa el control de sus datos: seguridad, privacidad y gobierno, y la elección entre modelos propios de Google (*first-party*) o abiertos y entre soluciones listas o personalizables, incluidos los agentes. **Valor:** usar la IA sin renunciar a la confidencialidad. **Ejemplo:** en Google Workspace, Google indica que los datos de la empresa no se usan para entrenar modelos de IA ni para anuncios ([página de IA de Workspace](https://workspace.google.com/solutions/ai/), 4 de diciembre de 2026). En Google AI Studio, el nivel **gratuito** sí puede usar el contenido para mejorar los productos, y el de pago no ([precios de AI Studio](https://aistudio.google.com/docs/pricing)). **Trampa:** suponer que todas las ofertas tratan los datos igual: depende del producto y del plan.

#### Democratizar el desarrollo

**Qué es.** Herramientas de **poco o ningún código**, **modelos preentrenados** y **API** para que más personas construyan con IA. **Valor:** no hace falta un equipo de científicos de datos para empezar. **Ejemplo:** un analista crea con AppSheet o Apps Script una aplicación que llama a Gemini, y otro entrena un clasificador con AutoML. **Trampa:** «democratizar» no quiere decir que ya no haga falta gobierno: siguen aplicando la seguridad y la IA responsable.

### Tarea 2.2: productividad en el trabajo

| Producto | Qué hace | Elígelo si… | No encaja si… y entonces |
|---|---|---|---|
| **Aplicación Gemini** | Asistente conversacional para escribir, resumir, traducir y crear imágenes | Cada persona necesita un asistente general | Hay que buscar en los datos internos de la empresa: Gemini Enterprise |
| **Gemini Advanced** | Según la guía de estudio, da a las empresas funciones extra y protecciones de nivel empresarial | Hace falta más capacidad que la versión básica | — (ver el aviso) |
| **Gems** | Asistentes personalizados dentro de Gemini con instrucciones fijas | Repites la misma tarea con las mismas instrucciones | La tarea exige acceder a sistemas: un agente |
| **Gemini Enterprise** | Búsqueda en la intranet, asistente y plataforma de agentes sobre los datos de la empresa | La información está repartida en sistemas internos | Buscar en tu web pública para clientes: Agent Search |
| **Gemini Notebook** | Asistente de investigación que trabaja con las fuentes que subes | Quieres respuestas apoyadas solo en tus documentos | Buscar en todos los sistemas internos: Gemini Enterprise |
| **Gemini para Google Workspace** | IA dentro de Gmail, Docs, Sheets, Slides o Meet | El equipo ya trabaja en Workspace | Construir una aplicación propia: Agent Platform |
| **Gemini para Google Cloud** | Ayuda a programar, gestionar aplicaciones, analizar datos en BigQuery y reforzar la seguridad | El equipo técnico trabaja en Google Cloud | El usuario no es técnico: Gemini para Google Workspace |

#### Aplicación Gemini y Gems

La **aplicación Gemini** es el asistente conversacional de Google. Los **Gems** son asistentes personalizados dentro de Gemini: guardan instrucciones para dar respuestas adaptadas y agilizan flujos con plantillas, *prompts* e interacciones guiadas. La guía de estudio menciona también la información guardada en Gemini (*saved info*), que el modelo usa de forma constante.

**Ejemplo de negocio.** Un equipo de ventas crea un Gem «Revisor de propuestas» con las instrucciones de estilo de la empresa; cada comercial pega su borrador y recibe la revisión con el mismo criterio. **Trampa:** un Gem no se conecta por sí solo a los sistemas de la empresa; para buscar en ellos está Gemini Enterprise.

> **Nombre vigente (consultado el 6 de diciembre de 2026).** La guía del examen y la guía de estudio usan el nombre «Gemini Advanced», pero la [página de planes de Gemini](https://gemini.google/subscriptions/) ya no lo menciona: los planes de pago que ofrece hoy son Google AI Plus, Google AI Pro y Google AI Ultra, y la página no dice cuál corresponde al antiguo Gemini Advanced. Para el examen, reconoce el nombre como la versión de pago de la aplicación Gemini, con más funciones que la gratuita; para contratar, consulta los planes actuales.

#### Gemini Enterprise

Según su [documentación](https://docs.cloud.google.com/gemini/enterprise/docs), es «una búsqueda de intranet, un asistente de IA y una plataforma de agentes». Incluye conectores preparados (por ejemplo, Confluence, Jira, SharePoint o ServiceNow), búsqueda que **respeta los permisos** de cada usuario, una galería de agentes listos para usar (*Agent Gallery*), la creación de agentes propios y **Gemini Notebook for business**, un asistente de investigación. Tiene varias ediciones.

La guía del examen cita la **API de Gemini Notebook**, la **búsqueda multimodal** y la **creación de agentes propios** como funciones de ejemplo.

**Ejemplo de negocio.** Un empleado pregunta «¿cuál es la política de teletrabajo para el equipo de Lisboa?» y recibe la respuesta de SharePoint y de Confluence, sin ver documentos para los que no tiene permiso. **Trampa:** confundirlo con Agent Search: Gemini Enterprise es para los empleados y los datos internos; Agent Search, para la web o la aplicación de cara al cliente.

La [API de los cuadernos](https://docs.cloud.google.com/gemini/enterprise/notebooklm-enterprise/docs/api-notebooks) (en versión preliminar, *Preview*, consultada el 6 de diciembre de 2026) permite gestionarlos desde otra aplicación: crearlos, consultarlos, listar los vistos recientemente, borrarlos y compartirlos con otros usuarios. **Ejemplo:** la intranet de una consultora crea un cuaderno por cada proyecto nuevo y lo comparte con su equipo sin que nadie tenga que hacerlo a mano.

#### Gemini para Google Workspace

La IA generativa integrada en las aplicaciones de Workspace: redactar correos en Gmail, generar imágenes en Slides, resumir notas en Meet, analizar en Sheets. **Valor:** productividad sin cambiar de herramienta. **Ejemplo:** tras una reunión en Meet, el responsable recibe el resumen y las tareas, y redacta en Gmail el seguimiento a partir de él. **Trampa:** no es una plataforma para construir aplicaciones; para eso está Agent Platform.

### Tarea 2.3: experiencia del cliente

#### Búsqueda para clientes

| Oferta | Qué hace | Elígela si… |
|---|---|---|
| **Agent Search en Gemini Enterprise Agent Platform** | Búsqueda y recomendaciones de calidad Google para la web, la aplicación o los datos propios de la empresa | Tus clientes deben encontrar productos o respuestas en tu web o tu aplicación |
| **Google Search** (como fuente de *grounding*) | Información pública y actual de la web | La respuesta depende de información pública reciente |

**Ejemplo.** Una tienda en línea sustituye su buscador por Agent Search: un cliente escribe «zapatillas para correr por montaña con lluvia» y obtiene los productos adecuados aunque ninguna ficha use esas palabras exactas. **Trampa:** usar Gemini Enterprise para la web pública; es para los empleados.

#### Atención al cliente

| Necesidad | Guía del examen | Guía de estudio |
|---|---|---|
| Un agente virtual que conversa con los clientes | Conversational Agents | Customer Experience Agent Studio |
| Ayudar en directo a la persona del centro de contacto | Agent Assist | Agent Assist |
| Analizar todas las conversaciones con clientes | Conversational Insights | Customer Experience Insights |
| El centro de contacto completo, nativo en la nube | Google Cloud Contact Center as a Service | Contact Center as a Service (CCaaS) |

La documentación actual describe el centro de contacto como **CCAI Platform**, «una plataforma de centro de contacto como servicio basada en IA, nativa de Google Cloud», que usa los productos de Gemini Enterprise for Customer Experience ([documentación](https://docs.cloud.google.com/contact-center/ccai-platform/docs), 4 de diciembre de 2026).

```mermaid
flowchart LR
    C["👤 <b>Cliente</b>"] --> V["🤖 <b>Agente virtual</b><br/>resuelve lo habitual"]
    V -->|"caso complejo"| H["🧑‍💼 <b>Persona</b>"]
    A["💡 <b>Agent Assist</b><br/>sugiere en directo"] --> H
    V --> I["📊 <b>Insights</b><br/>analiza conversaciones"]
    H --> I
    subgraph CC["☁️ <b>Contact Center as a Service</b>"]
        V
        H
        A
        I
    end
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
CC:
  concepto: ccaas
```

**Ejemplo de principio a fin.** Una eléctrica recibe 50 000 llamadas al mes. El agente virtual resuelve las consultas de lectura y factura; cuando un cliente reclama un corte, pasa a una persona, a la que Agent Assist muestra el historial y una respuesta sugerida; Insights detecta que el 20 % de las llamadas son por la misma confusión en la factura, y la empresa la rediseña. **Trampa:** Agent Assist no habla con el cliente: ayuda a la persona que atiende.

### Tarea 2.4: soluciones para desarrolladores

#### Agent Platform

**Gemini Enterprise Agent Platform** es la plataforma unificada de ML de Google Cloud para construir, entrenar, desplegar y gestionar modelos y agentes, incluidos los modelos generativos como Gemini.

| Pieza | Para qué | Ejemplo |
|---|---|---|
| **Model Garden** | Elegir modelos de Google, de terceros o abiertos | Probar Gemini y un modelo abierto para la misma tarea |
| **AutoML** | Entrenar modelos con poco conocimiento técnico | Un clasificador de fotos de productos |
| **Entrenamiento a medida** | Control total con un marco de ML | Un equipo de ciencia de datos con su propio código |
| **Agent Search** | Búsqueda y RAG ya montados | Buscador del sitio web |
| **RAG Engine** | Servicio gestionado y configurable de RAG | Asistente sobre manuales internos con control de la recuperación |
| **Agent Studio** | Lienzo de poco código para diseñar agentes | Un equipo de negocio diseña un agente con varios pasos |
| **Agent Development Kit** (ADK) | Kit para crear agentes con código | Un equipo de desarrollo programa un agente propio |
| **MLOps**: Feature Store, Pipelines, Model Registry, Model Monitoring | Operar los modelos | Versionar y vigilar un modelo en producción |

**Criterio.** Si el equipo no tiene expertos en ML y quiere un modelo propio con sus datos: **AutoML**. Si quiere usar un modelo ya hecho: **Model Garden**. Si necesita control total: entrenamiento a medida. **Trampa:** creer que AutoML sirve para cualquier tipo de dato; la [guía de iniciación](https://docs.cloud.google.com/vertex-ai/docs/beginner/beginners-guide) trata datos de imagen y tabulares.

#### RAG en Google Cloud

| Opción | Qué ofrece | Elígela si… |
|---|---|---|
| **RAG ya montado con Agent Search** | Búsqueda y recuperación gestionadas listas para usar | Quieres resultados rápidos con poco trabajo |
| **API de RAG (RAG Engine)** | Un servicio de RAG gestionado y configurable: ingesta, troceado, *embeddings*, indexación, recuperación y generación | Necesitas controlar cómo se trocea, indexa y recupera |

**Ejemplo.** Una aseguradora quiere un asistente sobre sus 2 000 pólizas en una semana: Agent Search. Su equipo técnico necesita después ajustar el tamaño de los fragmentos y el índice para mejorar la precisión: RAG Engine. **Trampa:** pensar que RAG entrena el modelo; solo añade información al *prompt*.

#### Agentes a medida

Un **agente** es una aplicación que intenta conseguir un objetivo observando el mundo y actuando con las herramientas que tiene. Sus componentes:

```mermaid
flowchart LR
    subgraph AGENTE["🤖 <b>Agente</b>"]
        M["🧠 <b>Modelo</b><br/>el cerebro"]
        B["🔁 <b>Bucle de razonamiento</b><br/>observa, interpreta, razona, actúa"]
        T["🔧 <b>Herramientas</b><br/>datos y acciones"]
    end
    M --> B
    B --> T
    T -->|"resultado"| B
    class M ml
    class B proceso
    class T servicio
```

```nodos
AGENTE:
  concepto: agente
M:
  titulo: Modelo
  texto: El cerebro del sistema; aprende patrones y genera las decisiones y respuestas.
B:
  titulo: Bucle de razonamiento
  texto: Proceso iterativo en el que el agente observa, interpreta, razona y actúa, a menudo guiado por prompt engineering.
T:
  titulo: Herramientas
  texto: Funcionalidades que permiten al agente interactuar con su entorno, como acceder a datos o actuar sobre sistemas.
  seccion: 02-oferta-google-cloud/teoria#tipos-de-herramientas
```

| Tipo de agente | Cómo se define | Cuándo |
|---|---|---|
| **Determinista** (tradicional) | Caminos y acciones predefinidos | Procesos regulados que deben seguir siempre el mismo guion |
| **Generativo** | Lenguaje natural con un LLM, con sensación de conversación real | Conversaciones abiertas |
| **Híbrido** | Combina los dos | Conversación natural con pasos obligatorios (por ejemplo, verificar identidad) |

**Ejemplo.** Un banco construye un agente híbrido: conversa con naturalidad, pero el paso de verificar la identidad sigue un camino fijo. **Trampa:** un agente generativo no es «más seguro» que uno determinista para un proceso regulado; ahí conviene fijar los pasos críticos.

### Tarea 2.5: herramientas de los agentes

#### Tipos de herramientas

| Tipo | Para qué | Ejemplo |
|---|---|---|
| **Extensiones** | Conectar con servicios externos mediante API | Consultar el tiempo o el estado de un vuelo |
| **Funciones** | Definir acciones o tareas concretas | Crear un pedido en el sistema de la empresa |
| **Almacenes de datos** (*data stores*) | Dar acceso a información | El catálogo de productos o los manuales |
| **Complementos** (*plugins*) | Añadir habilidades e integraciones nuevas | Integrar una aplicación de terceros |

**Ejemplo.** Un agente de viajes usa un almacén de datos para conocer las políticas de la empresa, una extensión para consultar vuelos y una función para reservar. **Trampa:** un almacén de datos da información; no ejecuta acciones.

#### Servicios y API

| Necesidad | Servicio |
|---|---|
| Guardar ficheros y conjuntos de datos | Cloud Storage |
| Guardar y consultar datos de la aplicación | Bases de datos de Google Cloud |
| Ejecutar código sin gestionar servidores | Cloud Run y Cloud Run functions (en la guía, Cloud Functions) |
| Construir y desplegar modelos y agentes | Agent Platform |
| Pasar voz a texto, también de audio y vídeo | Speech-to-Text API |
| Pasar texto a voz natural | Text-to-Speech API |
| Traducir texto, documentos, webs, audio y vídeo | Translation API |
| Traducir documentos **conservando la maquetación** | Document Translation API |
| Extraer datos de documentos y automatizar su proceso | Document AI API |
| Analizar imágenes: objetos, texto, caras, lugares | Cloud Vision API |
| Analizar vídeo: búsqueda, recomendación, análisis | Cloud Video Intelligence API |
| Sentimiento, entidades y clasificación de texto | Natural Language API |
| Descubrir y activar las API | Google Cloud API Library |

La guía de estudio añade que la API de Gemini se puede usar desde Cloud Run y Cloud Run functions, y desde herramientas de poco o ningún código como **Apps Script** y **AppSheet**.

**Ejemplo.** Una gestoría recibe facturas escaneadas en varios idiomas: Document AI extrae los importes y, si hay que enviar una copia traducida al cliente con el mismo formato, Document Translation API la traduce. **Trampa:** Translation API traduce, pero cuando el requisito es conservar la maquetación del documento, la opción es Document Translation API.

#### Agent Studio o Google AI Studio

| | Google AI Studio | Agent Studio |
|---|---|---|
| Para qué | Prototipos rápidos con la API de Gemini | Construir y desplegar aplicaciones de IA listas para producción a escala |
| Coste de entrada | Gratuito para prototipar, según la guía de estudio; tiene también planes de pago | Consumo de Google Cloud |
| Datos | En el nivel gratuito, el contenido se usa para mejorar los productos de Google; en el de pago, no | Controles de empresa de Agent Platform |
| Elígelo si… | Estás probando una idea | Necesitas seguridad, gobierno y escala de empresa |

Fuentes: guía de estudio y [precios de AI Studio](https://aistudio.google.com/docs/pricing), donde el nivel empresarial se ofrece a través de Gemini Enterprise Agent Platform (4 de diciembre de 2026).

**Ejemplo.** Una analista prueba en AI Studio un *prompt* que resume reclamaciones con datos ficticios; cuando funciona, el equipo lo lleva a Agent Platform para usarlo con datos reales y controles de acceso. **Trampa:** usar el nivel gratuito de AI Studio con datos confidenciales de clientes.

## Puntos clave para el examen

- Agent Platform es el nombre actual de la plataforma que la documentación antigua llama Vertex AI.
- Gemini Enterprise: empleados y datos internos. Agent Search: clientes y tu web o aplicación.
- Gemini para Workspace: IA en las aplicaciones de oficina. Gemini para Google Cloud: ayuda al equipo técnico.
- Gems: asistentes personalizados con instrucciones fijas.
- Conversational Agents habla con el cliente; Agent Assist ayuda a la persona; Insights analiza.
- Model Garden: elegir modelos. AutoML: entrenar con poco conocimiento técnico.
- RAG montado con Agent Search: poco trabajo. RAG Engine: más control.
- Extensiones (API externas), funciones (acciones), almacenes de datos (información) y complementos (integraciones).
- Document Translation conserva la maquetación; Document AI extrae datos.
- AI Studio para prototipos; Agent Studio para producción.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [Gemini Enterprise](https://docs.cloud.google.com/gemini/enterprise/docs) y [Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/).
- Google Cloud, [Agent Search](https://docs.cloud.google.com/generative-ai-app-builder/docs/introduction) y [RAG Engine](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview).
- Google Cloud, [CCAI Platform](https://docs.cloud.google.com/contact-center/ccai-platform/docs).
- Google, [precios de AI Studio](https://aistudio.google.com/docs/pricing).
