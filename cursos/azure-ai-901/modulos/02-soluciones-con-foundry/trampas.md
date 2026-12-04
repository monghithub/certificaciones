# Trampas habituales del módulo 02

Una por objetivo oficial. Cada una dice qué confunde y qué elegir en su lugar.

## Tarea 2.1: aplicaciones y agentes

- **2.1.1 Instrucciones de comportamiento en el mensaje de usuario.** El papel, los límites y el formato que valen para toda la conversación van en el **mensaje de sistema**. El mensaje de usuario lleva la petición de cada turno.
- **2.1.1 Pedir «piensa paso a paso» a un modelo de razonamiento.** Microsoft no recomienda esas técnicas con los modelos de razonamiento, que ya razonan; úsalas con modelos de chat normales.
- **2.1.2 El nombre del modelo en la llamada.** El código usa el **nombre del despliegue**, que puede ser distinto del nombre del modelo.
- **2.1.3 Claves en el código.** Usa `DefaultAzureCredential` con una identidad de Microsoft Entra (en local, tras `az login`). Y no mezcles el SDK 1.x (Foundry clásico) con el 2.x: no son compatibles.
- **2.1.4 Un agente para una sola respuesta.** Si basta con que el modelo responda, sin herramientas ni pasos, usa la **API Responses** directamente. Y si necesitas tu propio código o marco, el agente es **alojado**, no de *prompt*.
- **2.1.5 Threads y Runs.** En el Foundry nuevo son **Conversations** y **Responses**; el agente se identifica por nombre y versión.

## Tarea 2.2: texto y voz

- **2.2.1 Azure Language para el sentimiento en un proyecto nuevo.** El sentimiento, las frases clave y el resumen son funciones heredadas: usa un **modelo generativo** con una lista cerrada y un formato. Language sigue siendo la opción para PII, idioma, entidades y salud.
- **2.2.2 Encadenar tres servicios para conversar.** Para una conversación hablada no hace falta encadenar transcripción, modelo y síntesis: usa un **modelo de audio en tiempo real** o **Voice Live** si además hay ruido, interrupciones o avatar.
- **2.2.3 `recognize_once_async` para una hora de audio.** Reconoce una sola frase. Para audios largos, **reconocimiento continuo**; para miles de grabaciones, **transcripción por lotes**.

## Tarea 2.3: visión

- **2.3.1 La imagen en el mensaje de sistema o como ruta local.** Va en el **mensaje de usuario**, como URL accesible públicamente o en base64.
- **2.3.2 DALL-E 3 para imágenes nuevas.** Está retirado: usa **GPT-image** (GPT-Image-2 o 2.5, disponibles de forma general).
- **2.3.3 Image Analysis 4.0 en un proyecto nuevo.** Está obsoleto: usa un **modelo multimodal** o **Content Understanding**. Y Azure Face no se activa sin más: es de **acceso limitado**.

## Tarea 2.4: extracción de información

- **2.4.1 Usar el analizador predefinido directamente en producción.** Microsoft recomienda **copiarlo**, porque su definición puede cambiar entre versiones.
- **2.4.2 Extract en una imagen.** Extract solo existe en analizadores de **documentos**; en imágenes, audio y vídeo, **Generate** o **Classify**.
- **2.4.3 Esperar confianza en un campo de vídeo.** La puntuación de confianza solo la dan los analizadores de **documentos**. Para revisar vídeo o audio, otra regla (por ejemplo, revisar las categorías dudosas).
- **2.4.4 Esperar el resultado en la respuesta del POST.** El análisis es **asíncrono**: el POST devuelve `202` y `Operation-Location`; el resultado se obtiene con GET hasta `Succeeded`.
