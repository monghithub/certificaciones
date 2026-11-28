# Glosario: Google Cloud Generative AI Leader

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 20 términos.

## A

- **Agent Assist**. *Servicio.* Apoyo en directo a las personas de un centro de contacto.
  - Usar cuando: Hay personas atendiendo.
  - No usar cuando: El cliente debe hablar con un agente virtual; usa Conversational Agents.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Agent Search**. *Servicio.* Búsqueda y RAG ya montados para la web, la aplicación o los documentos de la empresa.
  - Usar cuando: Quieres resultados con poco desarrollo.
  - No usar cuando: Necesitas controlar la recuperación; usa las API de RAG.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Agent Studio**. *Servicio.* Espacio de Agent Platform para diseñar prompts y agentes destinados a producción.
  - Usar cuando: Aplicaciones de empresa a escala.
  - No usar cuando: Un prototipo rápido; usa Google AI Studio.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Ajuste fino** (fine-tuning). *Técnica.* Entrenamiento adicional de un modelo para mejorar en una tarea o dominio.
  - Usar cuando: Tarea o estilo especializados.
  - No usar cuando: Los datos cambian a menudo; ahí conviene RAG.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## C

- **Conversational Agents** (Customer Experience Agent Studio). *Servicio.* Agentes virtuales para atender a clientes. La guía de estudio lo llama Customer Experience Agent Studio.
  - Usar cuando: Resolver consultas habituales.
  - No usar cuando: Ayudar a quien atiende; usa Agent Assist.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>
- **Conversational Insights** (Customer Experience Insights). *Servicio.* Análisis de las conversaciones con clientes.
  - Usar cuando: Quieres descubrir temas y mejorar.
  - No usar cuando: Responder al cliente; usa Conversational Agents.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>

## D

- **Document AI** (Document AI API). *Servicio.* API que extrae datos de documentos de distintos formatos.
  - Usar cuando: Capturar datos de facturas o formularios.
  - No usar cuando: Traducirlos; usa Document Translation API.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## G

- **Gem** (Gems). *Concepto.* Asistente personalizado dentro de la aplicación Gemini.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Gemini Enterprise**. *Servicio.* Búsqueda interna, asistente y plataforma de agentes sobre los datos de la organización.
  - Usar cuando: La información está repartida en sistemas internos.
  - No usar cuando: Búsqueda en tu web pública; usa Agent Search.
  - Referencia: <https://docs.cloud.google.com/gemini/enterprise/docs>
- **Gemini Enterprise Agent Platform** (Agent Platform). *Servicio.* Plataforma unificada de Google Cloud para construir, entrenar, desplegar y gestionar modelos y agentes. La documentación antigua la llama Vertex AI.
  - Usar cuando: Quieres construir una solución propia.
  - No usar cuando: Solo necesitas productividad personal; usa Gemini para Google Workspace.
  - Referencia: <https://docs.cloud.google.com/gemini-enterprise-agent-platform/>
- **Generación aumentada por recuperación** (RAG). *Técnica.* Técnica que recupera información externa, la añade al prompt y genera la respuesta con ella.
  - Usar cuando: Los datos son propios o cambian a menudo.
  - No usar cuando: Se busca un estilo muy especializado; ahí conviene el ajuste fino.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Google AI Studio**. *Servicio.* Herramienta para hacer prototipos rápidos con la API de Gemini.
  - Usar cuando: Estás probando una idea.
  - No usar cuando: Vas a producción; usa Agent Studio.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Grounding**. *Técnica.* Conectar la salida del modelo con fuentes de información verificables.
  - Usar cuando: Las respuestas deben poder comprobarse.
  - No usar cuando: La tarea es creativa y no depende de hechos; basta un buen prompt.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## M

- **Modelo de lenguaje grande** (LLM). *Concepto.* Modelo fundacional diseñado para entender y generar lenguaje humano.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- **Modelo fundacional** (modelos fundacionales). *Concepto.* Modelo de ML entrenado con enormes cantidades de datos y adaptable a muchas tareas. Es la base de la IA generativa.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## P

- **Persona en el bucle** (HITL, human in the loop). *Técnica.* Integración de la revisión humana en el proceso de un sistema de IA.
  - Referencia: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>

## S

- **Secure AI Framework** (SAIF). *Concepto.* Marco de Google con seis elementos para gestionar la seguridad de los sistemas de IA.
  - Referencia: <https://safety.google/intl/en/safety/saif/>

## T

- **Temperatura**. *Concepto.* Parámetro que controla la aleatoriedad de la respuesta de un modelo.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values>
- **Top-p** (nucleus sampling). *Concepto.* Parámetro que limita los tokens considerados a los más probables hasta sumar una probabilidad.
  - Referencia: <https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values>
- **TPU** (Tensor Processing Unit). *Concepto.* Chip diseñado por Google para acelerar el aprendizaje automático.
  - Referencia: <https://cloud.google.com/tpu>
