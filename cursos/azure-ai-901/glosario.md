# Glosario: Microsoft Azure AI Fundamentals (AI-901)

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 39 términos.

## A

- **Alucinación** (alucinar, alucinaciones). *Concepto.* Respuesta convincente pero falsa de un modelo generativo, que predice texto probable en lugar de consultar datos.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Análisis de sentimiento** (sentimiento). *Técnica.* Técnica que clasifica la opinión de un texto como positiva, negativa, neutra o mixta. En Azure Language es una función heredada.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>
- **Analizador predefinido** (analizadores predefinidos). *Concepto.* Analizador de Content Understanding ya preparado para un tipo de contenido (prebuilt-invoice, prebuilt-read, prebuilt-video…). Para producción se recomienda copiarlo.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/prebuilt-analyzers>
- **API Realtime** (gpt-realtime). *Servicio.* API de Foundry para conversaciones de voz a voz de baja latencia con modelos de audio como gpt-realtime, por WebSocket, WebRTC o SIP.
  - Usar cuando: La aplicación conversa por voz con un modelo.
  - No usar cuando: Solo transcribir grabaciones; usa Azure Speech.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio>
- **API Responses** (Responses). *Concepto.* API compatible con OpenAI con la que la aplicación pide respuestas a un modelo o a un agente de Foundry (responses.create). Sustituye a los Runs de la API Assistants.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code>
- **Azure Content Understanding** (Content Understanding). *Servicio.* Herramienta de Foundry que convierte documentos, imágenes, audio y vídeo en Markdown o JSON con un esquema.
  - Usar cuando: Necesitas campos estructurados.
  - No usar cuando: Preguntas abiertas sobre una imagen; usa un modelo multimodal.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview>
- **Azure Document Intelligence** (Document Intelligence). *Servicio.* Servicio que extrae texto, estructura y campos de documentos con modelos predefinidos o entrenados con ejemplos etiquetados; tiene contenedores locales.
  - Usar cuando: Formularios estándar, modelos etiquetados o ejecución local.
  - No usar cuando: Documentos variados o no estructurados, audio o vídeo; usa Content Understanding.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview>
- **Azure Face**. *Servicio.* Servicio de detección y comparación de caras de acceso limitado. Microsoft retiró la detección de emociones y de género y limita la de edad, sonrisa, vello facial, pelo y maquillaje.
  - Usar cuando: Comprobar identidad o presencia de caras con la aprobación de Microsoft.
  - No usar cuando: Deducir emociones o género: Microsoft retiró esas funciones y no indica sustituto.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity>
- **Azure Language**. *Servicio.* Servicio de procesamiento del lenguaje: datos personales, idioma, entidades y textos de salud; conserva otras funciones como heredadas.
  - Usar cuando: Quieres resultados estructurados y especializados.
  - No usar cuando: La tarea es abierta; usa un modelo generativo.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>
- **Azure Speech**. *Servicio.* Servicio de voz a texto, texto a voz y traducción de voz.
  - Usar cuando: Transcribir o sintetizar.
  - No usar cuando: Conversación hablada completa; usa Voice Live.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview>
- **Azure Vision**. *Servicio.* Servicio de Foundry Tools con funciones heredadas de análisis de imagen y OCR. Image Analysis 4.0 está obsoleto y se retira el 25 de septiembre de 2028.
  - Usar cuando: Mantienes una solución existente.
  - No usar cuando: Proyecto nuevo; usa un modelo multimodal o Content Understanding.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview>

## C

- **Conversación de Foundry** (Conversations). *Concepto.* Objeto que guarda el historial de items (mensajes, llamadas a herramientas y resultados) entre turnos con un agente. Sustituye a los Threads del Foundry clásico.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/runtime-components>

## D

- **Despliegue de un modelo** (tipo de despliegue). *Concepto.* Instancia de un modelo con un nombre propio y un tipo (Global Standard, Data Zone, Standard, Provisioned, Batch o Developer) que fija dónde se procesan los datos y cómo se paga. La aplicación llama al nombre del despliegue.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types>
- **Detección de datos personales** (PII). *Técnica.* Función de Azure Language que identifica la información asociada a personas en textos y conversaciones para enmascararla o protegerla.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>
- **Detección de entidades** (NER, reconocimiento de entidades). *Técnica.* Técnica de análisis de texto que identifica y clasifica elementos: personas, lugares, fechas, organizaciones o importes.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>
- **Detección de objetos**. *Técnica.* Técnica de visión que localiza los objetos de una imagen con un cuadro delimitador y una confianza. La clasificación, en cambio, da una etiqueta a toda la imagen.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview>

## E

- **Embedding** (embeddings). *Concepto.* Vector de números que representa el significado de un texto o una imagen: los contenidos parecidos quedan cerca. Base de la búsqueda semántica.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/embeddings>

## F

- **Few-shot**. *Técnica.* Técnica que incluye ejemplos de entrada y salida en el prompt.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Foundry Agent Service**. *Servicio.* Servicio de Foundry para crear y ejecutar agentes de prompt o alojados, con herramientas.
  - Usar cuando: La tarea requiere herramientas o varios pasos.
  - No usar cuando: Basta una respuesta; usa la API Responses.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/agents/overview>
- **Foundry Models**. *Servicio.* Catálogo de Microsoft Foundry con más de 10 000 modelos: los vendidos por Azure (alojados y con soporte de Microsoft) y los de socios y comunidad. Incluye fichas y una clasificación para comparar.
  - Usar cuando: Elegir y desplegar un modelo para una aplicación.
  - No usar cuando: Necesitas una función especializada ya hecha (transcribir, extraer facturas); usa Foundry Tools como Azure Speech o Content Understanding.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview>
- **Fundamentación** (grounding). *Técnica.* Dar al modelo, en el prompt, los datos en los que debe basar su respuesta (por ejemplo, documentos recuperados) para reducir las alucinaciones.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>

## G

- **GPT-image** (GPT-Image-2). *Servicio.* Serie de modelos de Foundry que crea y edita imágenes a partir de una descripción y devuelve base64. Sustituye a dall-e-3, retirado el 4 de marzo de 2026.
  - Usar cuando: Crear o editar imágenes en una aplicación.
  - No usar cuando: Describir o analizar una imagen existente; usa un modelo multimodal con visión.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e>
- **Guardarraíl de Foundry** (guardarraíles). *Concepto.* Conjunto de controles con riesgo, punto de intervención y acción sobre la entrada y la salida de un modelo o agente.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview>

## I

- **IA responsable** (Responsible AI). *Concepto.* Marco de Microsoft para diseñar y usar sistemas de IA con seis principios: equidad, fiabilidad y seguridad, privacidad y seguridad, inclusión, transparencia y responsabilidad.
  - Referencia: <https://learn.microsoft.com/en-us/azure/machine-learning/concept-responsible-ai>

## M

- **Mensaje de sistema**. *Técnica.* Instrucciones que fijan el papel, los límites y el formato de toda la conversación.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Microsoft Foundry** (Foundry). *Servicio.* Plataforma de Microsoft que reúne modelos, agentes y herramientas de IA en un recurso de Azure con proyectos. Antes, Azure AI Foundry.
  - Usar cuando: Construir aplicaciones generativas y agentes.
  - No usar cuando: Entrenar ML clásico a medida; usa Azure Machine Learning.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry>
- **Modelo de razonamiento** (modelos de razonamiento). *Concepto.* Modelo que dedica tokens a razonar antes de responder; esos tokens se facturan como salida. La mayoría no admiten temperatura ni top\_p.
  - Usar cuando: Problemas de varios pasos: matemáticas, planificación, código.
  - No usar cuando: Respuestas rápidas y baratas a mucho volumen; usa un modelo pequeño.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning>
- **Modelo multimodal** (modelos multimodales). *Concepto.* Modelo que acepta o genera más de un tipo de contenido, por ejemplo texto e imágenes o texto y audio.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-with-vision>

## N

- **Nota de transparencia** (transparency note, notas de transparencia). *Concepto.* Documento que Microsoft publica para un servicio de IA con cómo funciona, sus usos previstos y sus limitaciones.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/transparency-note>

## O

- **OCR**. *Técnica.* Reconocimiento óptico de caracteres: leer el texto impreso o manuscrito de una imagen o un documento.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview>

## P

- **Prompt Shields**. *Concepto.* Control de los guardarraíles que detecta ataques en el prompt del usuario (jailbreak, activado por defecto) y en documentos (instrucciones ocultas en los datos, desactivado por defecto).
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields>
- **Puntuación de confianza**. *Métrica.* Valor de 0 a 1 que indica la fiabilidad de un dato extraído y ayuda a decidir qué revisa una persona. En Content Understanding solo lo dan los analizadores de documentos.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview>

## R

- **Resumen extractivo**. *Técnica.* Resumen que selecciona las frases más importantes del texto original. El resumen abstractivo, en cambio, redacta frases nuevas.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview>

## S

- **SSML**. *Concepto.* Lenguaje de marcado de síntesis de voz con el que se ajustan el tono, la pronunciación, la velocidad y el volumen de una voz.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview>

## T

- **Temperatura** (temperature). *Concepto.* Parámetro de 0 a 2 que controla la variedad de las respuestas: más alta, más aleatoria; más baja, más previsible. Microsoft recomienda cambiarla o cambiar top\_p, no los dos.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Token** (tokens). *Concepto.* Fragmento de texto que el modelo procesa como unidad.
  - Referencia: <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901>
- **top\_p**. *Concepto.* Parámetro que limita la elección a los tokens más probables hasta sumar esa probabilidad. Otra forma de controlar la variedad, alternativa a la temperatura.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>

## V

- **Ventana de contexto**. *Concepto.* Número máximo de tokens, de entrada y salida, que un modelo puede manejar en una petición.
  - Referencia: <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering>
- **Voice Live**. *Servicio.* API de Azure Speech para agentes de voz: une reconocimiento, modelo generativo y síntesis, con supresión de ruido, cancelación de eco, detección de interrupciones y de fin de turno, avatares y llamadas a funciones.
  - Usar cuando: Un agente conversa por voz en condiciones reales (ruido, interrupciones).
  - No usar cuando: Solo transcribir o leer un texto en voz alta; usa Azure Speech.
  - Referencia: <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live>
