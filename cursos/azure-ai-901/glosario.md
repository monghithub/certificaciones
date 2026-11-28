# Glosario: Microsoft Azure AI Fundamentals (AI-901)

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 13 términos.

## A

- **Azure Content Understanding** (Content Understanding). *Servicio.* Herramienta de Foundry que convierte documentos, imágenes, audio y vídeo en Markdown o JSON con un esquema.
  - Usar cuando: Necesitas campos estructurados.
  - No usar cuando: Preguntas abiertas sobre una imagen; usa un modelo multimodal.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview>
- **Azure Language**. *Servicio.* Servicio de procesamiento del lenguaje: datos personales, idioma, entidades y textos de salud; conserva otras funciones como heredadas.
  - Usar cuando: Quieres resultados estructurados y especializados.
  - No usar cuando: La tarea es abierta; usa un modelo generativo.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>
- **Azure Speech**. *Servicio.* Servicio de voz a texto, texto a voz y traducción de voz.
  - Usar cuando: Transcribir o sintetizar.
  - No usar cuando: Conversación hablada completa; usa Voice Live.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview>
- **Azure Vision**. *Servicio.* Servicio con funciones de cara y funciones heredadas de imagen y OCR. Image Analysis 4.0 se retira el 25 de septiembre de 2028.
  - Usar cuando: Mantienes una solución existente.
  - No usar cuando: Proyecto nuevo; usa un modelo multimodal o Content Understanding.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview>

## D

- **Despliegue de un modelo** (tipo de despliegue). *Concepto.* Instancia de un modelo con nombre y forma de procesamiento (Standard, Provisioned, Batch…) a la que llama la aplicación.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types>

## F

- **Few-shot**. *Técnica.* Técnica que incluye ejemplos de entrada y salida en el prompt.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Foundry Agent Service**. *Servicio.* Servicio de Foundry para crear y ejecutar agentes de prompt o alojados, con herramientas.
  - Usar cuando: La tarea requiere herramientas o varios pasos.
  - No usar cuando: Basta una respuesta; usa la API Responses.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/agents/overview>

## G

- **Guardarraíl de Foundry** (guardarraíles). *Concepto.* Conjunto de controles con riesgo, punto de intervención y acción sobre la entrada y la salida de un modelo o agente.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview>

## M

- **Mensaje de sistema**. *Técnica.* Instrucciones que fijan el papel, los límites y el formato de toda la conversación.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Microsoft Foundry** (Foundry). *Servicio.* Plataforma de Microsoft que reúne modelos, agentes y herramientas de IA en un recurso de Azure con proyectos. Antes, Azure AI Foundry.
  - Usar cuando: Construir aplicaciones generativas y agentes.
  - No usar cuando: Entrenar ML clásico a medida; usa Azure Machine Learning.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry>

## P

- **Puntuación de confianza**. *Métrica.* Valor que indica la fiabilidad de un dato extraído y ayuda a decidir qué revisa una persona.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview>

## T

- **Token** (tokens). *Concepto.* Fragmento de texto que el modelo procesa como unidad.
  - Referencia: <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901>

## V

- **Voice Live**. *Concepto.* Función para conversaciones de voz en tiempo real, con reconocimiento, turnos, modelo y síntesis.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/agents/overview>
