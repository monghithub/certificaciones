# Glosario: Google Cloud Generative AI Leader

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 78 términos.

## A

- **Agent Assist**. *Servicio.* Apoyo en directo a las personas de un centro de contacto.
  - Usar cuando: Las personas del centro de contacto necesitan sugerencias en directo.
  - No usar cuando: El cliente debe ser atendido sin personas; ahí conviene Conversational Agents.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Agent Search** (Vertex AI Search). *Servicio.* Búsqueda y recomendaciones gestionadas sobre la web, la aplicación o los datos propios de la empresa, con RAG ya montado. Antes se llamó Vertex AI Search, AI Applications o Agent Builder.
  - Usar cuando: Los clientes deben encontrar productos o respuestas en tu web o aplicación con poco trabajo.
  - No usar cuando: Necesitas controlar troceado, índice y recuperación; ahí conviene RAG Engine.
  - Referencia: <https://docs.cloud.google.com/generative-ai-app-builder/docs/introduction>
- **Agent Studio**. *Servicio.* Lienzo de poco código de Agent Platform para diseñar agentes y llevarlos a producción a escala.
  - Usar cuando: Construir agentes para producción con poco código.
  - No usar cuando: Solo quieres probar una idea sin coste; ahí conviene Google AI Studio.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Agente** (agentes). *Concepto.* Aplicación que intenta conseguir un objetivo observando el mundo y actuando con las herramientas que tiene. Se compone de modelo, herramientas y bucle de razonamiento.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **AI Hypercomputer**. *Servicio.* Arquitectura de Google Cloud que combina hardware optimizado para IA, software abierto y modelos de consumo flexibles.
  - Usar cuando: Entrenar o servir modelos grandes con rendimiento y coste ajustados.
  - No usar cuando: Solo usas modelos gestionados por API; no necesitas gestionar infraestructura.
  - Referencia: <https://docs.cloud.google.com/ai-hypercomputer/docs/overview>
- **Ajuste fino** (fine-tuning). *Técnica.* Entrenamiento adicional de un modelo para mejorar en una tarea o dominio.
  - Usar cuando: Tarea o estilo especializados.
  - No usar cuando: Los datos cambian a menudo; ahí conviene RAG.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Alucinación** (alucinaciones). *Concepto.* Salida de un modelo que no es correcta ni se basa en información real, presentada como cierta.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Anonimización** (anonimizar). *Técnica.* Eliminar la identidad de forma que no se pueda recuperar.
  - Usar cuando: No hará falta volver a identificar a la persona.
  - No usar cuando: Hay que poder contactar después con ella; ahí conviene la seudonimización.
  - Referencia: <https://docs.cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview>
- **Aplicación Gemini** (app de Gemini). *Servicio.* Asistente conversacional de Google para escribir, resumir, traducir y crear imágenes.
  - Usar cuando: Cada persona necesita un asistente general.
  - No usar cuando: Hay que buscar en los datos internos; ahí conviene Gemini Enterprise.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Aprendizaje automático** (machine learning, ML). *Concepto.* Parte de la IA en la que las máquinas aprenden de datos a hacer tareas concretas.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Aprendizaje no supervisado**. *Técnica.* Usa datos sin etiquetar para encontrar grupos y patrones naturales.
  - Usar cuando: Quieres descubrir grupos sin saber cuáles son.
  - No usar cuando: Hay que predecir una salida conocida; ahí conviene el supervisado.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Aprendizaje por refuerzo**. *Técnica.* Aprende interactuando y recibiendo retroalimentación para maximizar recompensas y minimizar penalizaciones.
  - Usar cuando: Hay que aprender una secuencia de decisiones.
  - No usar cuando: Tienes ejemplos etiquetados de la respuesta; ahí conviene el supervisado.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Aprendizaje profundo** (deep learning). *Concepto.* Parte del aprendizaje automático que usa redes neuronales de muchas capas para extraer patrones complejos de los datos.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Aprendizaje supervisado**. *Técnica.* Entrena modelos con datos etiquetados para predecir la salida de entradas nuevas.
  - Usar cuando: Hay ejemplos con la respuesta correcta.
  - No usar cuando: No hay etiquetas; ahí conviene el aprendizaje no supervisado.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **AutoML** (Agent Platform AutoML). *Servicio.* Opción de Agent Platform para crear y entrenar modelos con poco conocimiento técnico y esfuerzo.
  - Usar cuando: El equipo no tiene expertos en ML y tiene datos propios.
  - No usar cuando: Necesitas control total del entrenamiento; ahí conviene el entrenamiento a medida.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## C

- **Cadena de razonamiento** (chain-of-thought, CoT). *Técnica.* Técnica que guía al modelo con ejemplos que muestran pasos intermedios de razonamiento.
  - Usar cuando: Problemas de varios pasos.
  - No usar cuando: El modelo necesita consultar datos externos; ahí conviene ReAct.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Cloud Run** (Cloud Run functions, Cloud Functions). *Servicio.* Servicio para ejecutar código y API en contenedores sin gestionar servidores; incluye Cloud Run functions.
  - Usar cuando: Hay que exponer una herramienta o API para un agente.
  - No usar cuando: Hay que entrenar modelos; ahí conviene Agent Platform.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Cloud Storage**. *Servicio.* Almacenamiento de objetos de Google Cloud para ficheros y conjuntos de datos.
  - Usar cuando: Hay que guardar ficheros o datos para entrenar.
  - No usar cuando: Hacen falta consultas transaccionales; ahí conviene una base de datos.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Cloud Video Intelligence API**. *Servicio.* API que analiza vídeo y extrae información para búsqueda, recomendación y análisis.
  - Usar cuando: Hay que analizar vídeo.
  - No usar cuando: Hay que analizar imágenes fijas; ahí conviene Cloud Vision API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Cloud Vision API**. *Servicio.* API que analiza imágenes: detecta objetos, texto, caras y lugares.
  - Usar cuando: Hay que analizar imágenes fijas.
  - No usar cuando: Hay que analizar vídeo; ahí conviene Cloud Video Intelligence API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Contact Center as a Service** (CCaaS, CCAI Platform). *Servicio.* Centro de contacto completo, de nivel empresarial y nativo de la nube; la documentación lo describe como CCAI Platform.
  - Usar cuando: Hace falta el centro de contacto completo en la nube.
  - No usar cuando: Solo quieres un asistente en la web; ahí conviene Conversational Agents.
  - Referencia: <https://docs.cloud.google.com/contact-center/ccai-platform/docs>
- **Conversational Agents** (Customer Experience Agent Studio). *Servicio.* Agentes virtuales para atender a clientes. La guía de estudio lo llama Customer Experience Agent Studio.
  - Usar cuando: Un agente virtual debe conversar con los clientes.
  - No usar cuando: Hay que analizar las conversaciones; ahí conviene Conversational Insights.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>
- **Conversational Insights** (Customer Experience Insights). *Servicio.* Análisis de las conversaciones con clientes.
  - Usar cuando: Hay que encontrar patrones en las conversaciones con clientes.
  - No usar cuando: Hay que responder al cliente; ahí conviene Conversational Agents.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>

## D

- **Datos etiquetados**. *Concepto.* Datos que llevan asociada una marca, como un nombre, un tipo o un número.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Datos no estructurados**. *Concepto.* Datos sin estructura predefinida, como correos, PDF, fotos o grabaciones, que exigen técnicas de análisis más sofisticadas.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Deriva** (drift). *Concepto.* Cambio significativo en el tiempo de los datos de producción de un modelo, que suele bajar su acierto.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/overview>
- **Document AI** (Document AI API). *Servicio.* API que extrae datos de documentos de distintos formatos.
  - Usar cuando: Hay que extraer datos de facturas, formularios o contratos.
  - No usar cuando: Hay que traducir el documento; ahí conviene Document Translation API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Document Translation API**. *Servicio.* API que traduce documentos con formato conservando la maquetación original.
  - Usar cuando: Hay que traducir documentos sin perder el formato.
  - No usar cuando: Hay que extraer datos; ahí conviene Document AI.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## E

- **Explicabilidad**. *Concepto.* Capacidad de entender por qué un sistema de IA dio un resultado.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## F

- **Feature Store** (Agent Platform Feature Store). *Servicio.* Herramienta de Agent Platform para gestionar las características (datos) que usa un modelo.
  - Usar cuando: Varios modelos comparten características que hay que gestionar.
  - No usar cuando: Hay que automatizar el flujo; ahí conviene Pipelines.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Fecha de corte** (knowledge cutoff). *Concepto.* Fecha hasta la que se entrenó un modelo; no conoce lo ocurrido después.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Few-shot** (few-shot prompting). *Técnica.* Técnica de prompting que da varios ejemplos al modelo para que aprenda el formato o el criterio.
  - Usar cuando: El formato o el criterio tienen matices.
  - No usar cuando: La tarea es sencilla; basta zero-shot.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## G

- **Gem** (Gems). *Concepto.* Asistente personalizado dentro de la aplicación Gemini.
  - Usar cuando: Repites la misma tarea con las mismas instrucciones.
  - No usar cuando: La tarea exige buscar en sistemas internos o actuar; ahí conviene Gemini Enterprise o un agente.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini**. *Servicio.* Familia de modelos multimodales de Google: entiende varios tipos de datos, conversa, crea contenido y responde preguntas.
  - Usar cuando: Necesitas un modelo general y multimodal.
  - No usar cuando: Debes ejecutarlo en tus equipos o adaptarlo libremente; ahí conviene Gemma.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini Enterprise**. *Servicio.* Búsqueda de intranet, asistente de IA y plataforma de agentes sobre los datos de la organización, con conectores y búsqueda que respeta los permisos.
  - Usar cuando: Los empleados deben encontrar información repartida en sistemas internos.
  - No usar cuando: El buscador es para clientes en la web pública; ahí conviene Agent Search.
  - Referencia: <https://docs.cloud.google.com/gemini/enterprise/docs>
- **Gemini Enterprise Agent Platform** (Agent Platform, Vertex AI). *Servicio.* Plataforma unificada de Google Cloud para construir, entrenar, desplegar y gestionar modelos y agentes. La documentación antigua la llama Vertex AI.
  - Usar cuando: Hay que construir una aplicación o un agente propios con control y gobierno.
  - No usar cuando: Basta con productividad en la ofimática; ahí conviene Gemini para Google Workspace.
  - Referencia: <https://docs.cloud.google.com/gemini-enterprise-agent-platform/>
- **Gemini Nano**. *Servicio.* El modelo más eficiente y compacto de Google, diseñado para ejecutarse en dispositivos.
  - Usar cuando: La IA debe funcionar en el dispositivo o sin conexión.
  - No usar cuando: Hace falta la máxima capacidad; ahí conviene Gemini en la nube.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini Notebook** (NotebookLM). *Servicio.* Asistente de investigación que trabaja sobre las fuentes que subes: resume, responde y genera ideas sin salirse de ellas. Su web sigue en notebooklm.google.com.
  - Usar cuando: Quieres respuestas apoyadas solo en tus documentos.
  - No usar cuando: Hay que buscar en todos los sistemas de la empresa; ahí conviene Gemini Enterprise.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini para Google Cloud**. *Servicio.* Asistente para el equipo técnico: ayuda a programar, gestionar aplicaciones, analizar datos en BigQuery y reforzar la seguridad.
  - Usar cuando: El equipo técnico trabaja en Google Cloud.
  - No usar cuando: El usuario no es técnico; ahí conviene Gemini para Google Workspace.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini para Google Workspace** (Google Workspace with Gemini). *Servicio.* IA generativa integrada en Gmail, Docs, Sheets, Slides y Meet.
  - Usar cuando: El equipo ya trabaja en Workspace.
  - No usar cuando: Hay que construir una aplicación propia; ahí conviene Agent Platform.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemma**. *Servicio.* Familia de modelos abiertos de Google para desarrolladores, personalizables y pensados para despliegues locales y aplicaciones especializadas.
  - Usar cuando: Quieres controlar, adaptar o ejecutar el modelo en tu equipo o dispositivo.
  - No usar cuando: Necesitas la máxima capacidad gestionada; ahí conviene Gemini.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models>
- **Generación aumentada por recuperación** (RAG). *Técnica.* Técnica que recupera información externa, la añade al prompt y genera la respuesta con ella.
  - Usar cuando: Los datos son propios o cambian a menudo.
  - No usar cuando: Se busca un estilo muy especializado; ahí conviene el ajuste fino.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Google AI Studio**. *Servicio.* Herramienta para hacer prototipos rápidos con la API de Gemini. Tiene un nivel gratuito, en el que el contenido puede usarse para mejorar los productos de Google, y planes de pago.
  - Usar cuando: Probar una idea o un prompt rápidamente.
  - No usar cuando: Producción con datos confidenciales y controles de empresa; ahí conviene Agent Studio en Agent Platform.
  - Referencia: <https://aistudio.google.com/docs/pricing>
- **Google Cloud API Library**. *Servicio.* Catálogo para descubrir y activar las API de Google Cloud.
  - Usar cuando: Hay que encontrar y activar una API.
  - No usar cuando: Hay que construir un agente; ahí conviene Agent Platform.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Grounding**. *Técnica.* Conectar la salida del modelo con fuentes de información verificables.
  - Usar cuando: Las respuestas deben poder comprobarse.
  - No usar cuando: La tarea es creativa y no depende de hechos; basta un buen prompt.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## I

- **IA generativa** (gen AI). *Concepto.* Aplicación del aprendizaje automático centrada en crear contenido nuevo: texto, imágenes, código, audio o vídeo.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Identity and Access Management** (IAM). *Servicio.* Servicio de Google Cloud que controla quién puede hacer qué en qué recursos.
  - Usar cuando: Hay que dar o limitar permisos.
  - No usar cuando: Hay que ver la postura de seguridad; ahí conviene Security Command Center.
  - Referencia: <https://docs.cloud.google.com/iam/docs/overview>
- **Imagen (modelo de Google)** (modelo Imagen, Imagen 4). *Servicio.* Modelo de difusión de Google que genera imágenes a partir de texto. AI Studio marca Imagen 4 como cerrado.
  - Usar cuando: Reconocer en el examen el caso «texto a imagen».
  - No usar cuando: Proyecto nuevo de imágenes: consulta los modelos de imagen vigentes de Gemini; para vídeo, Veo.
  - Referencia: <https://aistudio.google.com/docs/models>
- **Inteligencia artificial** (IA). *Concepto.* Construir máquinas que hacen tareas que suelen requerir inteligencia humana, como aprender, resolver problemas o decidir.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## M

- **Metaprompting**. *Técnica.* Usar prompts para que el modelo genere, modifique o interprete otros prompts.
  - Usar cuando: Crear y estandarizar plantillas de prompts.
  - No usar cuando: Hay que resolver directamente la tarea; ahí conviene un prompt normal.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Model Armor**. *Servicio.* Servicio de Google Cloud que revisa las instrucciones y las respuestas de una aplicación de IA. Bloquea la inyección de instrucciones y los jailbreaks, oculta datos sensibles, detecta URL maliciosas y filtra contenido dañino.
  - Usar cuando: Hay que proteger una aplicación de IA frente a entradas malintencionadas o fugas de datos en las respuestas.
  - No usar cuando: Hay que controlar quién accede a los recursos; ahí conviene IAM. Para ver la postura de seguridad global, Security Command Center.
  - Referencia: <https://docs.cloud.google.com/security-command-center/docs/model-armor-overview>
- **Model Garden**. *Servicio.* Catálogo de Agent Platform para elegir modelos de Google, de terceros o abiertos.
  - Usar cuando: Quieres usar un modelo ya hecho.
  - No usar cuando: Debes entrenar un modelo con tus datos sin expertos; ahí conviene AutoML.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Model Monitoring**. *Servicio.* Herramienta de Agent Platform que vigila la deriva y el desajuste entre entrenamiento y producción.
  - Usar cuando: Hay que detectar que el acierto cambia con el tiempo.
  - No usar cuando: Hay que versionar el modelo; ahí conviene Model Registry.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/overview>
- **Model Registry**. *Servicio.* Herramienta de Agent Platform para registrar y gestionar las versiones de los modelos.
  - Usar cuando: Hay que saber qué versión está en producción y poder volver atrás.
  - No usar cuando: Hay que detectar la deriva; ahí conviene Model Monitoring.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Modelo de difusión** (modelos de difusión, diffusion model). *Concepto.* Modelo generativo, usado sobre todo para imágenes, que parte de ruido y lo refina paso a paso hasta obtener el resultado.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Modelo de lenguaje grande** (LLM). *Concepto.* Modelo fundacional diseñado para entender y generar lenguaje humano.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Modelo fundacional** (modelos fundacionales). *Concepto.* Modelo de ML entrenado con enormes cantidades de datos, sobre todo sin etiquetar, que puede adaptarse a muchas tareas. Es la base de la IA generativa.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Modelo multimodal** (modelos multimodales, modelo fundacional multimodal). *Concepto.* Modelo que procesa o genera varios tipos de datos a la vez, como texto, imágenes, audio y código.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## N

- **Natural Language API**. *Servicio.* API que analiza texto: sentimiento, entidades y clasificación.
  - Usar cuando: Hay que analizar texto existente.
  - No usar cuando: Hay que generar texto nuevo; ahí conviene Gemini.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## P

- **Persona en el bucle** (HITL, human in the loop). *Técnica.* Proceso en el que la revisión y la opinión humanas se integran en el flujo de un sistema de IA, antes de publicar sus salidas o después.
  - Usar cuando: Decisiones de alto riesgo, sanidad, finanzas o moderación de contenido.
  - No usar cuando: Volúmenes enormes de bajo riesgo; ahí conviene automatizar y revisar por muestreo.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Pipelines** (Agent Platform Pipelines). *Servicio.* Herramienta de Agent Platform para automatizar las tareas de aprendizaje automático.
  - Usar cuando: Entrenamiento, evaluación y despliegue se repiten.
  - No usar cuando: Solo hay que versionar; ahí conviene Model Registry.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Procesamiento del lenguaje natural** (NLP, natural language processing). *Concepto.* Técnicas para que una máquina entienda y produzca lenguaje humano.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>
- **Prompt engineering**. *Técnica.* El arte y la ciencia de crear entradas eficaces (prompts) para sacar el máximo partido a un modelo generativo.
  - Usar cuando: Es lo primero que se prueba: no cambia el modelo y es lo más barato.
  - No usar cuando: El modelo necesita datos que no conoce; ahí conviene RAG o grounding.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Prompt tuning**. *Técnica.* Adaptar un modelo a una tarea aprendiendo una pequeña parte añadida a la entrada, sin reentrenar todo el modelo.
  - Usar cuando: Adaptar el modelo con pocos recursos.
  - No usar cuando: Basta con cambiar las instrucciones; ahí conviene prompt engineering.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>

## R

- **RAG Engine** (API de RAG, RAG APIs). *Servicio.* Servicio de RAG gestionado y configurable de Agent Platform: ingesta, troceado, embeddings, indexación, recuperación y generación.
  - Usar cuando: Necesitas controlar cómo se recupera la información.
  - No usar cuando: Quieres resultados rápidos con poco trabajo; ahí conviene Agent Search.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview>
- **ReAct** (reason and act). *Técnica.* Técnica en la que el modelo razona y actúa (por ejemplo, consulta una herramienta) en un bucle.
  - Usar cuando: Agentes que necesitan datos o acciones externas.
  - No usar cuando: Basta razonar sin datos externos; ahí conviene la cadena de razonamiento.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## S

- **Secure AI Framework** (SAIF). *Concepto.* Marco de Google con seis elementos para gestionar la seguridad de los sistemas de IA.
  - Referencia: <https://safety.google/intl/en/safety/saif/>
- **Security Command Center**. *Servicio.* Servicio que da visibilidad de la postura de seguridad en Google Cloud.
  - Usar cuando: Hay que ver y priorizar los riesgos de seguridad.
  - No usar cuando: Hay que dar permisos; ahí conviene IAM.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Seudonimización** (seudonimizar, pseudonymization). *Técnica.* Sustituir la identidad por un identificador. Con un token criptográfico se puede revertir con la clave; con un hash, no.
  - Usar cuando: Hay que poder volver a identificar a la persona más adelante.
  - No usar cuando: No hará falta identificarla nunca; ahí conviene anonimizar.
  - Referencia: <https://docs.cloud.google.com/sensitive-data-protection/docs/transformations-reference>
- **Speech-to-Text API**. *Servicio.* API que convierte la voz en texto, también de audio y vídeo.
  - Usar cuando: Hay que transcribir.
  - No usar cuando: Hay que generar voz; ahí conviene Text-to-Speech API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## T

- **Temperatura**. *Concepto.* Parámetro que controla la aleatoriedad al elegir palabras. En Gemini va de 0 a 2, con 1 por defecto; con 0 elige casi siempre lo más probable. Los modelos Gemini 4 y Gemini 3.6 o posteriores de la API de Gemini ignoran el valor que se les pase (consultado el 2026-12-04).
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values>
- **Text-to-Speech API**. *Servicio.* API que convierte texto en voz natural.
  - Usar cuando: Hay que leer texto en voz alta o crear interfaces de voz.
  - No usar cuando: Hay que transcribir; ahí conviene Speech-to-Text API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Token** (tokens). *Concepto.* Fragmento de texto con significado que procesa un modelo. Un token son unos cuatro caracteres; 100 tokens, unas 60–80 palabras.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values>
- **Top-p** (nucleus sampling). *Concepto.* Parámetro que limita los tokens considerados a los más probables hasta sumar una probabilidad.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values>
- **TPU** (Tensor Processing Unit, TPUs). *Concepto.* Tensor Processing Unit: chip diseñado por Google específicamente para acelerar el aprendizaje automático.
  - Referencia: <https://cloud.google.com/tpu>
- **Translation API**. *Servicio.* API que traduce texto, documentos, webs, audio y vídeo.
  - Usar cuando: Hay que traducir contenido.
  - No usar cuando: Hay que conservar la maquetación del documento; ahí conviene Document Translation API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## V

- **Ventana de contexto**. *Concepto.* Cantidad de información que un modelo puede considerar a la vez. Más contexto permite respuestas más coherentes, pero cuesta más cómputo.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Veo**. *Servicio.* Modelo de Google que genera vídeo a partir de texto o de imágenes fijas.
  - Usar cuando: Necesitas generar vídeo.
  - No usar cuando: Basta una imagen fija; ahí conviene un modelo de imagen.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models>
