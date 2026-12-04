# Soluciones de IA con Microsoft Foundry

Este módulo desarrolla el segundo dominio (**55–60 %**), el más práctico: usar Foundry para generar texto, crear un agente y trabajar con voz, imágenes y documentos.

El código procede de los ejemplos de la documentación oficial (consultada el 2026-11-28) y **no se ha ejecutado** al escribir el módulo: ejecutarlo forma parte del laboratorio.

## Objetivos de aprendizaje

- **Task 2.1.** Crear aplicaciones generativas y agentes.
- **Task 2.2.** Crear soluciones de texto y voz.
- **Task 2.3.** Crear soluciones de visión y generación de imágenes.
- **Task 2.4.** Crear soluciones de extracción de información.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 2.1.1 | Prompts de sistema y de usuario | [Prompts eficaces](#prompts-eficaces) |
| 2.1.2 | Desplegar un modelo en el portal | [Desplegar y probar un modelo](#desplegar-y-probar-un-modelo) |
| 2.1.3 | Cliente de chat con el SDK | [Cliente de chat](#cliente-de-chat) |
| 2.1.4 | Agente en el portal | [Agentes](#agentes) |
| 2.1.5 | Cliente para un agente | [Cliente para un agente](#cliente-para-un-agente) |
| 2.2.1 | Aplicación con análisis de texto | [Análisis de texto en una aplicación](#análisis-de-texto-en-una-aplicación) |
| 2.2.2 | Responder a voz con un modelo multimodal | [Responder a la voz](#responder-a-la-voz) |
| 2.2.3 | Aplicación con Azure Speech | [Azure Speech](#azure-speech) |
| 2.3.1 | Interpretar imágenes | [Imágenes en la pregunta](#imágenes-en-la-pregunta) |
| 2.3.2 | Crear imágenes | [Generar imágenes](#generar-imágenes) |
| 2.3.3 | Aplicación con visión | [Aplicación con visión](#aplicación-con-visión) |
| 2.4.1 | Documentos y formularios | [Content Understanding](#content-understanding) |
| 2.4.2 | Imágenes | [Content Understanding](#content-understanding) |
| 2.4.3 | Audio y vídeo | [Content Understanding](#content-understanding) |
| 2.4.4 | Aplicación de extracción | [Aplicación de extracción](#aplicación-de-extracción) |

## Teoría

### Microsoft Foundry

**Microsoft Foundry** (antes Azure AI Studio y Azure AI Foundry) reúne modelos, agentes y herramientas en un recurso de Azure con **proyectos**. Su portal es `ai.azure.com`. Los antiguos *Azure AI Services* se llaman ahora **Foundry Tools**.

```mermaid
flowchart LR
    subgraph F["🏭 <b>Recurso de Foundry</b>"]
        subgraph P["📁 <b>Proyecto</b>"]
            M["🧠 <b>Modelo desplegado</b>"]
            A["🤖 <b>Agente</b>"]
        end
        T["🧰 <b>Foundry Tools</b><br/>Speech, Language, Content Understanding"]
    end
    C["💻 <b>Aplicación</b><br/>SDK"] --> M
    C --> A
    C --> T
    class C proceso
    class M gen
    class A,T servicio
```

```nodos
F:
  concepto: microsoft-foundry
P:
  titulo: Proyecto
  texto: Agrupa los modelos desplegados, los agentes y los datos de una solución. Tiene su propio punto de conexión.
M:
  titulo: Modelo desplegado
  texto: Un modelo del catálogo con un nombre de despliegue, al que llama la aplicación.
A:
  concepto: foundry-agent-service
T:
  titulo: Foundry Tools
  texto: Servicios especializados, antes llamados Azure AI Services.
C:
  titulo: Aplicación
  texto: Usa el SDK con una identidad de Microsoft Entra en lugar de claves siempre que sea posible.
```

### Tarea 2.1: aplicaciones y agentes

#### Prompts eficaces

- **Mensaje de sistema**: papel, límites y formato. Se aplica a toda la conversación.
- **Mensaje de usuario**: la petición concreta.

| Técnica | Para qué |
|---|---|
| Ser específico | Reducir ambigüedad |
| Dar ejemplos (*few-shot*) | Mostrar el formato |
| Dividir la tarea | Problemas complejos |
| Repetir la instrucción al final | Reforzarla |
| Dar una salida («si no lo sabes, dilo») | Reducir invenciones |

#### Desplegar y probar un modelo

1. Crear un proyecto en el portal.
2. Buscar un modelo en el catálogo y compararlo.
3. Desplegarlo, con su tipo de despliegue y un nombre.
4. Probarlo en el área de pruebas con un mensaje de sistema y parámetros.

El código usa el **nombre del despliegue**.

#### Cliente de chat

```bash
pip install "azure-ai-projects>=2.3.0" "openai>=3.0.0" azure-identity
```

```python
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

PUNTO = "https://<recurso>.services.ai.azure.com/api/projects/<proyecto>"
project = AIProjectClient(endpoint=PUNTO, credential=DefaultAzureCredential())
openai = project.get_openai_client()

response = openai.responses.create(model="gpt-5-mini", input="¿Qué es Microsoft Foundry?")
print(response.output_text)
```

- `AIProjectClient`: conecta con el proyecto.
- `DefaultAzureCredential`: usa la identidad de Microsoft Entra, sin claves en el código.
- `get_openai_client()`: devuelve un cliente compatible con OpenAI.
- `responses.create`: pide la respuesta. Es la API **Responses**, que sustituye a la de *Assistants*.

La versión 2 del paquete **no es compatible** con la 1.x, que corresponde a Foundry (clásico).

#### Agentes

| Tipo | Cómo se define | Elígelo si… |
|---|---|---|
| **De *prompt*** | De forma declarativa, sin código | Quieres empezar en el portal |
| **De *prompt* con voz** | Igual, en tiempo real con Voice Live | La conversación es hablada |
| **Alojado** (*hosted*) | Tu código empaquetado, que ejecuta Foundry | Necesitas control total |

Un agente combina **modelo, instrucciones y herramientas**: búsqueda web, búsqueda en ficheros, intérprete de código, memoria, funciones propias, API descritas con OpenAPI y servidores MCP.

En el portal: crear el agente, elegir modelo, escribir instrucciones, añadir herramientas y probarlo.

#### Cliente para un agente

```python
from azure.ai.projects.models import PromptAgentDefinition

agent = project.agents.create_version(
    agent_name="asistente-viajes",
    definition=PromptAgentDefinition(model="gpt-5-mini", instructions="Ayudas a planificar viajes. Sé breve."),
)

openai = project.get_openai_client(agent_name="asistente-viajes")
conversation = openai.conversations.create()
response = openai.responses.create(conversation=conversation.id, input="Tres días en Lisboa")
print(response.output_text)
```

La **conversación** guarda el contexto entre turnos. Equivalencias con los nombres antiguos:

| Antes | Ahora |
|---|---|
| Threads | Conversations |
| Messages | Items |
| Runs | Responses |
| Assistants | Agent Versions |

### Tarea 2.2: texto y voz

#### Análisis de texto en una aplicación

| Opción | Elígela si… |
|---|---|
| **Azure Language** (por ejemplo, entidades o datos personales) | Quieres un servicio especializado y resultados estructurados |
| **Modelo generativo** con instrucciones y formato | La tarea es flexible o combina varias |

```python
response = openai.responses.create(
    model="gpt-5-mini",
    input="Clasifica el sentimiento (positivo, negativo o neutro) y responde solo con la palabra: 'El envío llegó tarde'",
)
```

#### Responder a la voz

Un **modelo multimodal con audio** recibe la voz y responde, sin encadenar por separado transcripción, texto y síntesis. **Voice Live** gestiona la conversación en tiempo real: reconocimiento, turnos, modelo y síntesis.

| Necesidad | Opción |
|---|---|
| Conversación hablada natural | Modelo multimodal o Voice Live |
| Solo transcribir | Speech to text |
| Solo leer en voz alta | Text to speech |

#### Azure Speech

```bash
pip install azure-cognitiveservices-speech
```

```python
import os
import azure.cognitiveservices.speech as speechsdk

speech_config = speechsdk.SpeechConfig(subscription=os.environ.get("SPEECH_KEY"), endpoint=os.environ.get("ENDPOINT"))
speech_config.speech_recognition_language = "es-ES"
audio_config = speechsdk.audio.AudioConfig(filename="audio.wav")
reconocedor = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
print(reconocedor.recognize_once_async().get().text)
```

- `SpeechConfig`: recurso e idioma. `AudioConfig`: origen del audio.
- `recognize_once_async` sirve para frases de **hasta 30 segundos**; para más, se usa reconocimiento continuo o por lotes.

### Tarea 2.3: visión

#### Imágenes en la pregunta

La imagen va en el **contenido del mensaje de usuario**, junto al texto, como **URL** pública o como datos en **base64**. Se necesita un modelo con visión. El detalle puede ser `auto`, `low` o `high`: más detalle, más *tokens*.

#### Generar imágenes

Se usa un modelo de la serie **gpt-image**. Se describe la imagen y se fijan tamaño, calidad y número. El cliente `client` de este fragmento es uno de Azure OpenAI ya configurado.

```python
result = client.images.generate(model="<despliegue-gpt-image>", prompt="Un faro al amanecer, acuarela", n=1)
image_base64 = result.data[0].b64_json
```

> **Disponibilidad (2026-11-28).** `dall-e-3` se **retiró el 4 de marzo de 2026**. La serie GPT-image-1 devuelve la imagen en base64. El filtro de contenido puede bloquear la petición o el resultado.

#### Aplicación con visión

| Necesidad | Opción |
|---|---|
| Responder preguntas abiertas sobre una foto | Modelo multimodal |
| Campos estructurados de muchas imágenes | Content Understanding |
| Leer texto de un documento | Content Understanding (`prebuilt-read`) |
| Reconocer caras | Azure Vision (Face), con sus condiciones de uso |

> **Disponibilidad (2026-11-28).** Image Analysis 4.0 de Azure Vision está **obsoleto** y se retirará el 25 de septiembre de 2028: no se usa en proyectos nuevos.

### Tarea 2.4: extracción de información

#### Content Understanding

**Azure Content Understanding** es una herramienta de Foundry que usa IA generativa para convertir documentos, imágenes, audio y vídeo en un resultado definido por ti (Markdown o JSON con un esquema). Su versión de API **2025-11-01** está disponible de forma general.

| Contenido | Analizador de partida |
|---|---|
| Documentos | `prebuilt-document`; `prebuilt-read` y `prebuilt-layout` para texto y estructura |
| Facturas y recibos | `prebuilt-invoice`, `prebuilt-receipt` |
| Documentos de identidad | `prebuilt-idDocument` |
| Imágenes | `prebuilt-image` |
| Audio | `prebuilt-audio`; `prebuilt-callCenter` para llamadas |
| Vídeo | `prebuilt-video` |
| Preparar contenido para RAG | `prebuilt-documentSearch`, `prebuilt-imageSearch`, `prebuilt-audioSearch`, `prebuilt-videoSearch` |

Los campos se obtienen de tres formas:

| Método | Qué hace | Ejemplo |
|---|---|---|
| **Extract** | Copia un valor que aparece | Importe total |
| **Classify** | Elige una categoría | Tipo de documento |
| **Generate** | Produce un valor nuevo | Resumen |

Cada campo puede llevar **confianza** y la **ubicación** en el origen. Para producción conviene copiar el analizador predefinido, porque su definición puede cambiar entre versiones.

#### Aplicación de extracción

El análisis es **asíncrono**: se envía el contenido, se recibe una operación, se consulta hasta que termina y se lee el resultado.

```text
POST {punto}/contentunderstanding/analyzers/prebuilt-invoice:analyze?api-version=2025-11-01
```

La respuesta es `202 Accepted` con la cabecera `Operation-Location`, que apunta al resultado. Se consulta con `GET {punto}/contentunderstanding/analyzerResults/<id>?api-version=2025-11-01` hasta que `status` vale `Succeeded` ([inicio rápido con REST](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/quickstart/use-rest-api), consultado el 4 de diciembre de 2026).

**Ejemplo de principio a fin.** Una gestoría recibe facturas: (1) las envía a `prebuilt-invoice`, (2) espera el resultado, (3) si la confianza del importe es menor de 0,80 las pasa a una persona, (4) registra el resto.

## Puntos clave para el examen

- Foundry: recurso, proyectos, modelos, agentes y Foundry Tools.
- AIProjectClient y DefaultAzureCredential; get_openai_client y responses.create.
- Conversations sustituye a Threads; Responses, a Runs.
- Agente: modelo, instrucciones y herramientas.
- recognize_once_async: hasta 30 segundos.
- Las imágenes van en el mensaje de usuario, por URL o base64.
- dall-e-3 está retirado: se usa gpt-image.
- Content Understanding: Extract, Classify y Generate, con confianza.

## Referencias

- Microsoft, [guía de estudio de AI-901](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901).
- Microsoft, [Foundry](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry), [inicio rápido](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), [SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview) y [agentes](https://learn.microsoft.com/en-us/azure/foundry/agents/overview).
- Microsoft, [Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text), [visión](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-with-vision) e [imágenes](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e).
- Microsoft, [Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview) y [analizadores](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/prebuilt-analyzers).
