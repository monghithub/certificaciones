# Soluciones de IA con Microsoft Foundry

Este módulo desarrolla el segundo dominio (**55–60 %**), el más práctico: usar Foundry para generar texto, crear un agente y trabajar con voz, imágenes y documentos. El examen no pide escribir programas largos, pero sí **reconocer** el paso, la clase o la opción correctos en un fragmento de código o en el portal.

El código procede de los ejemplos de la documentación oficial (consultada el 2026-11-28 y revisada el 2026-12-04) y **no se ha ejecutado** al escribir el módulo: ejecutarlo forma parte del [laboratorio](laboratorio.md).

## Objetivos de aprendizaje

- **Task 2.1.** Crear aplicaciones generativas y agentes con Foundry.
- **Task 2.2.** Crear soluciones de texto y voz.
- **Task 2.3.** Crear soluciones de visión y generación de imágenes.
- **Task 2.4.** Crear soluciones de extracción de información con Content Understanding.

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
| 2.4.1 | Documentos y formularios | [Documentos y formularios](#documentos-y-formularios) |
| 2.4.2 | Imágenes | [Imágenes, audio y vídeo](#imágenes-audio-y-vídeo) |
| 2.4.3 | Audio y vídeo | [Imágenes, audio y vídeo](#imágenes-audio-y-vídeo) |
| 2.4.4 | Aplicación de extracción | [Aplicación de extracción](#aplicación-de-extracción) |

## Teoría

### Microsoft Foundry

**Microsoft Foundry** (antes Azure AI Studio y Azure AI Foundry) reúne modelos, agentes y herramientas. Su portal es `ai.azure.com`. Los antiguos *Azure AI Services* se llaman ahora **Foundry Tools**.

- **Recurso de Foundry:** el ámbito superior. Marca la frontera de administración, seguridad y supervisión.
- **Proyecto:** un subámbito del recurso para organizar el trabajo y controlar el acceso. Tiene su propio punto de conexión. Microsoft recomienda **proyectos separados** como frontera de confianza entre equipos ([control de acceso](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)).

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
  texto: Subámbito del recurso que agrupa modelos desplegados, agentes y datos de una solución, con su propio punto de conexión y control de acceso.
M:
  concepto: despliegue
A:
  concepto: foundry-agent-service
T:
  titulo: Foundry Tools
  texto: Servicios especializados (Speech, Language, Vision, Content Understanding), antes llamados Azure AI Services.
C:
  titulo: Aplicación
  texto: Usa el SDK con una identidad de Microsoft Entra en lugar de claves siempre que sea posible.
```

**Permisos.** Para desarrollar en un proyecto basta el rol **Foundry User** (antes *Azure AI User*). Quien solo usa un agente publicado necesita **Foundry Agent Consumer**.

### Tarea 2.1: aplicaciones y agentes

#### Prompts eficaces

En una conversación con un modelo hay dos tipos de mensaje que el examen distingue:

- **Mensaje de sistema:** define el papel, los límites, el tono y el formato. Se aplica a **toda la conversación** y lo escribe quien desarrolla la aplicación.
- **Mensaje de usuario:** la petición concreta de cada turno.

Microsoft describe los componentes de un buen *prompt*: **instrucciones** (en el mensaje de sistema), **contenido principal** (el texto que hay que procesar), **ejemplos**, **pistas** (*cues*, el inicio de la respuesta esperada) y **contenido de apoyo** (datos que fundamentan la respuesta) ([ingeniería de prompts](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)).

| Técnica | Para qué | Ejemplo |
|---|---|---|
| Ser específico | Reducir la ambigüedad | «Resume en 3 viñetas de menos de 15 palabras» |
| Dar ejemplos (*few-shot*) | Mostrar el formato o el estilo | Dos reseñas ya clasificadas antes de la nueva |
| Dividir la tarea | Problemas complejos | Primero extrae los datos, luego redacta |
| Repetir la instrucción al final | Los modelos dan más peso a lo último (*recency bias*) | Recordar el formato tras un documento largo |
| Dar una salida | Reducir invenciones | «Si la respuesta no está en el texto, responde "no encontrado"» |
| Fundamentar | Basar la respuesta en datos propios | Incluir el fragmento del manual |
| Pedir el razonamiento paso a paso | Problemas de varios pasos | Solo con modelos **que no son de razonamiento** |

**Ejemplo de mensaje de sistema.** «Eres el asistente de reservas de Hoteles Sur. Responde solo sobre reservas, en español y en un máximo de 80 palabras. Si te preguntan otra cosa, indica el teléfono de atención. Nunca confirmes una reserva sin el número de localizador.» Define papel, ámbito, idioma, formato y un límite.

#### Desplegar y probar un modelo

1. Crear un **proyecto** en el portal de Foundry.
2. Buscar el modelo en el **catálogo**, revisar su ficha y compararlo en la clasificación.
3. **Desplegarlo**: elegir el tipo de despliegue (módulo 01) y darle un **nombre de despliegue**.
4. Probarlo en el **área de pruebas** (*playground*) con un mensaje de sistema, mensajes de usuario y parámetros (temperatura, máximo de *tokens*).
5. Pasar al código con el punto de conexión del proyecto.

El código usa el **nombre del despliegue**, que puede no coincidir con el del modelo: si despliegas `gpt-5-mini` como `chat-soporte`, en la llamada va `chat-soporte`.

#### Cliente de chat

```bash
pip install "azure-ai-projects>=2.3.0" "openai>=3.0.0" azure-identity
az login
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

| Pieza | Qué hace |
|---|---|
| `AIProjectClient` | Conecta con el **proyecto** a través de su punto de conexión |
| `DefaultAzureCredential` | Usa la identidad de Microsoft Entra (tras `az login` en local), sin claves en el código |
| `get_openai_client()` | Devuelve un cliente compatible con OpenAI, apuntado al proyecto |
| `responses.create` | Pide la respuesta con la API **Responses**; `model` lleva el nombre del despliegue |
| `output_text` | El texto de la respuesta |

La versión 2 de `azure-ai-projects` corresponde al Foundry nuevo y **no es compatible** con la 1.x (Foundry clásico) ([SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview)).

**Conversación con varios turnos.** Para que el modelo recuerde lo anterior se usa una **conversación** (siguiente apartado); sin ella, cada llamada es independiente.

#### Agentes

Un **agente** combina **modelo**, **instrucciones** y **herramientas** para cumplir un objetivo en varios pasos. **Foundry Agent Service** ofrece tres tipos ([agentes](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)):

| Tipo | Cómo se define | Elígelo si… |
|---|---|---|
| **De *prompt*** | De forma declarativa (modelo, instrucciones, herramientas), sin código; Foundry lo ejecuta | Quieres empezar rápido en el portal |
| **De *prompt* con voz** | Igual, con conversación hablada en tiempo real | El usuario habla en lugar de escribir |
| **Alojado** (*hosted*) | Tu código y tu marco (Agent Framework, LangGraph…) empaquetados en un contenedor | Necesitas lógica propia o control total |

**Herramientas** que puede usar un agente ([herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)):

| Necesidad | Herramienta |
|---|---|
| Datos actuales de Internet | Búsqueda web (o *Grounding with Bing*) |
| Responder con documentos propios subidos | Búsqueda de ficheros (*file search*) |
| Buscar en un índice de la empresa | Foundry IQ (Azure AI Search) |
| Hacer cálculos o gráficos con código | Intérprete de código (*code interpreter*) |
| Llamar a una API propia | OpenAPI o llamadas a funciones (*function calling*) |
| Conectar con herramientas estándar | Servidores MCP |
| Hablar con otro agente | Agente a agente (A2A) |

**En el portal:** crear el agente, elegir el modelo desplegado, escribir las instrucciones, añadir herramientas y probarlo en el área de pruebas. Foundry guarda **versiones** del agente, que se pueden comparar o revertir. Ofrece **trazas** y **evaluaciones** para ver qué herramientas usó, y permite **publicarlo** con un punto de conexión estable, por ejemplo para Microsoft 365 Copilot y Teams.

**Ejemplo de negocio.** Una agencia de viajes crea un agente de *prompt* con instrucciones («planifica viajes de hasta 7 días, con presupuesto»), la búsqueda web para horarios actualizados y una herramienta OpenAPI que consulta su sistema de reservas. El agente decide cuándo buscar y cuándo reservar.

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

1. `agents.create_version` crea (o versiona) el agente con su definición.
2. `get_openai_client(agent_name=…)` devuelve un cliente que habla con **ese agente**.
3. `conversations.create()` abre una **conversación**, que guarda el contexto entre turnos.
4. `responses.create(conversation=…)` envía cada turno y obtiene la respuesta.

La conversación guarda ***items***: mensajes, llamadas a herramientas y sus resultados. Los agentes se identifican por **nombre y versión**, no por un identificador único. Equivalencias con el Foundry clásico ([migración](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/migrate)):

| Foundry clásico | Foundry nuevo |
|---|---|
| Assistants | Agentes (con versiones) |
| Threads | Conversations |
| Runs | Responses |
| Messages | Uno de los tipos de *item* de la conversación |

### Tarea 2.2: texto y voz

#### Análisis de texto en una aplicación

| Opción | Elígela si… |
|---|---|
| **Azure Language** | Necesitas una función especializada, con resultados estructurados y recomendada para trabajo nuevo: datos personales (PII), idioma, entidades, textos de salud |
| **Modelo generativo** con instrucciones y formato | La tarea es flexible, combina varias técnicas o es de las heredadas de Language (sentimiento, frases clave, resumen) |

```python
response = openai.responses.create(
    model="gpt-5-mini",
    input="Clasifica el sentimiento (positivo, negativo o neutro) y responde solo con la palabra: 'El envío llegó tarde'",
)
```

Las claves para que la salida sirva a un programa: **una lista cerrada** de valores, el **formato** exacto («responde solo con la palabra» o un JSON) y una temperatura baja.

**Ejemplo de negocio.** Una tienda en línea analiza 10 000 reseñas al día: un modelo generativo devuelve `{"sentimiento": …, "tema": …}` por reseña, y Azure Language detecta antes los datos personales (PII) para no guardarlos.

#### Responder a la voz

Un **modelo multimodal con audio** recibe la voz y responde con voz, sin encadenar por separado transcripción, modelo de texto y síntesis. La **API Realtime** de Foundry ofrece conversaciones de «voz a voz» de baja latencia con modelos como `gpt-realtime`, por WebSocket, WebRTC o SIP ([Realtime](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio)).

**Voice Live** es una API para **agentes de voz** que une en una sola interfaz el reconocimiento, el modelo generativo y la síntesis, y añade supresión de ruido, cancelación de eco, detección de interrupciones y de fin de turno, avatares y llamadas a funciones ([Voice Live](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live)).

| Necesidad | Opción |
|---|---|
| Conversación hablada natural con un modelo | Modelo de audio en tiempo real (API Realtime) |
| Agente de voz con ruido ambiente, interrupciones o avatar | Voice Live |
| Solo transcribir | Reconocimiento de voz de Azure Speech |
| Solo leer un texto en voz alta | Síntesis de voz de Azure Speech |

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

| Pieza | Qué hace |
|---|---|
| `SpeechConfig` | El recurso (clave y punto de conexión) y el idioma |
| `AudioConfig` | El origen del audio: un fichero o el micrófono |
| `SpeechRecognizer` | Reconoce voz (voz → texto) |
| `recognize_once_async` | Reconoce **una sola frase**: se detiene al detectar silencio |
| `SpeechSynthesizer` | El equivalente para la síntesis (texto → voz) |

Para audios largos se usa el **reconocimiento continuo**: `start_continuous_recognition()` arranca, el evento `recognized` entrega cada frase reconocida, `canceled` y `session_stopped` avisan del final, y `stop_continuous_recognition()` lo detiene ([reconocer voz](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-recognize-speech?pivots=programming-language-python)). Para miles de grabaciones, la **transcripción por lotes**.

> **Duración de una frase.** Según la [referencia del SDK](https://learn.microsoft.com/en-us/python/api/azure-cognitiveservices-speech/azure.cognitiveservices.speech.speechrecognizer) y el [inicio rápido](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text?pivots=programming-language-python), `recognize_once_async` termina al detectar silencio o al procesar como máximo unos 30 segundos de audio (consultados el 6 de diciembre de 2026). La [guía de reconocimiento](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-recognize-speech?pivots=programming-language-python) habla de 15 segundos, pero la referencia del método y el inicio rápido coinciden en unos 30. Para el examen basta saber que reconoce una frase y que para audios largos se usa el reconocimiento continuo.

### Tarea 2.3: visión

#### Imágenes en la pregunta

La imagen va en el **contenido del mensaje de usuario**, junto al texto, como **URL** accesible públicamente o como datos en **base64** (`data:image/jpeg;base64,…`). Se necesita un modelo **con visión** (por ejemplo, de las series GPT-5, GPT-4.1 o GPT-4o) ([visión](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-with-vision)).

| Valor de `detail` | Efecto | Elígelo si… |
|---|---|---|
| `low` | Procesa una versión reducida de la imagen: más rápido y menos *tokens* | Basta una idea general («¿es un coche o una moto?») |
| `high` | Analiza la imagen con más detalle: más *tokens* | Hay que leer texto pequeño o ver detalles |
| `auto` | El modelo decide | No sabes de antemano |

**Ejemplo de negocio.** Una aseguradora envía la foto de un parachoques con la pregunta «¿Qué daños ves y en qué zona?». Con `low` puede responder «golpe en el lateral»; para leer la matrícula hace falta `high`.

#### Generar imágenes

Se usa un modelo de la serie **GPT-image**: se describe la imagen y se fijan el tamaño, la calidad y el número de imágenes (de 1 a 10). Los modelos devuelven la imagen en **base64**. El cliente `client` de este fragmento es uno de Azure OpenAI ya configurado.

```python
result = client.images.generate(model="<despliegue-gpt-image>", prompt="Un faro al amanecer, acuarela", n=1)
image_base64 = result.data[0].b64_json
```

> **Disponibilidad (2026-12-04).** `dall-e-3` se **retiró el 4 de marzo de 2026**. GPT-Image-2 y GPT-Image-2.5 están disponibles de forma general; GPT-Image-1, GPT-Image-1.5 y GPT-Image-1-Mini están en versión preliminar de acceso limitado ([generación de imágenes](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e)).

Además de crear, estos modelos **editan**: con una imagen y una **máscara** se repinta solo una zona (*inpainting*). Las API de imagen tienen un **filtro de contenido**: si detecta contenido dañino, no devuelve imagen y la llamada falla con un error de filtro.

#### Aplicación con visión

| Necesidad | Opción |
|---|---|
| Responder preguntas abiertas sobre una foto | Modelo multimodal con visión |
| Sacar campos estructurados de muchas imágenes | Content Understanding (`prebuilt-image` o un analizador propio) |
| Leer el texto de un documento | Content Understanding (`prebuilt-read`) o Document Intelligence (Read) |
| Detectar o comparar caras | Azure Face, de **acceso limitado** (requiere aprobación de Microsoft) |
| Crear o editar imágenes | Modelo GPT-image |

> **Disponibilidad.** *Image Analysis 4.0* de Azure Vision está **obsoleto** y se retirará el 25 de septiembre de 2028: no se usa en proyectos nuevos.

### Tarea 2.4: extracción de información

#### Documentos y formularios

**Azure Content Understanding** es una herramienta de Foundry que convierte documentos, imágenes, audio y vídeo en un resultado definido por ti: Markdown o JSON con un **esquema** de campos. Su versión de API **2025-11-01** está disponible de forma general ([Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview)).

Para documentos se parte de un **analizador predefinido** ([analizadores](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/prebuilt-analyzers)):

| Necesidad | Analizador |
|---|---|
| Solo el texto | `prebuilt-read` (no usa modelo generativo) |
| Texto con estructura: tablas, párrafos, figuras | `prebuilt-layout` (no usa modelo generativo) |
| Base para un analizador de documentos propio | `prebuilt-document` |
| Facturas, recibos, contratos, documentos de identidad | `prebuilt-invoice`, `prebuilt-receipt`, `prebuilt-contract`, `prebuilt-idDocument` |
| Preparar documentos para RAG | `prebuilt-documentSearch` |

Cada **campo** del esquema se obtiene con un método:

| Método | Qué hace | Ejemplo | Dónde |
|---|---|---|---|
| **Extract** | Copia un valor que aparece en el documento | Importe total | **Solo documentos** |
| **Classify** | Elige una categoría de una lista | Tipo de documento | Todas las modalidades |
| **Generate** | Produce un valor nuevo a partir del contenido | Resumen de la cláusula | Todas las modalidades |

En los analizadores de **documentos**, cada campo puede llevar su **confianza** (de 0 a 1) y su **origen** (página y posición). Para producción, Microsoft recomienda **copiar** el analizador predefinido y usar la copia, porque la definición del predefinido puede cambiar entre versiones.

**Content Understanding o Document Intelligence.** Para formularios estándar con modelos ya hechos, para modelos entrenados con ejemplos etiquetados o para ejecutar en local con contenedores, Microsoft recomienda **Document Intelligence**; para documentos variados o no estructurados, **Content Understanding** ([elegir la herramienta](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/choosing-right-ai-tool)).

#### Imágenes, audio y vídeo

| Contenido | Analizador | Qué obtiene |
|---|---|---|
| Imágenes | `prebuilt-image` (base), `prebuilt-imageSearch` | Descripción y campos generados o clasificados |
| Audio | `prebuilt-audio` (base), `prebuilt-audioSearch` | Transcripción y resumen de la conversación |
| Llamadas de un centro de atención | `prebuilt-callCenter` | Temas, sentimiento y puntos clave |
| Vídeo | `prebuilt-video` (base), `prebuilt-videoSearch` | Segmentos por cambio de tema o escena, con transcripción y descripción de cada uno |

En imágenes, audio y vídeo los campos se obtienen con **Generate** o **Classify** (no con Extract), y no llevan puntuación de confianza. Para clasificar o dividir un vídeo en partes se usan las **categorías de contenido** con segmentación.

**Ejemplo de negocio.** Un centro de formación sube 300 vídeos de cursos y quiere un índice por temas: `prebuilt-videoSearch` divide cada vídeo en segmentos y describe cada uno, y con esos segmentos se alimenta un buscador.

#### Aplicación de extracción

Content Understanding necesita un **modelo de chat desplegado** en Foundry para las funciones generativas (y uno de *embeddings* si se mejora el analizador con ejemplos etiquetados). `prebuilt-read` y `prebuilt-layout` no usan modelo ([modelos](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/models-deployments)).

El análisis es **asíncrono**: se envía el contenido, se recibe una operación, se consulta hasta que termina y se lee el resultado.

```text
POST {punto}/contentunderstanding/analyzers/prebuilt-invoice:analyze?api-version=2025-11-01
```

La respuesta es `202 Accepted` con la cabecera `Operation-Location`, que apunta al resultado. Se consulta con `GET {punto}/contentunderstanding/analyzerResults/<id>?api-version=2025-11-01` hasta que `status` vale `Succeeded` ([inicio rápido con REST](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/quickstart/use-rest-api), consultado el 4 de diciembre de 2026).

```mermaid
flowchart LR
    E["📤 <b>Enviar</b><br/>POST analyze"] --> O["🎫 <b>202 Accepted</b><br/>Operation-Location"]
    O --> C{"🔁 <b>¿Terminado?</b><br/>GET analyzerResults"}
    C -->|"Running"| C
    C -->|"Succeeded"| R["📋 <b>Resultado</b><br/>campos y confianza"]
    R --> U{"⚖️ <b>¿Supera el umbral?</b>"}
    U -->|"sí"| A["✅ <b>Registrar</b>"]
    U -->|"no"| H["🧑 <b>Revisión humana</b>"]
    class E,O proceso
    class C,U decision
    class R dato
    class A accion
    class H aviso
```

```nodos
E:
  titulo: Enviar el contenido
  texto: POST al analizador con el documento (URL o datos en base64).
O:
  titulo: Operación aceptada
  texto: El servicio responde 202 y la cabecera Operation-Location con la dirección del resultado.
C:
  titulo: Consultar el estado
  texto: GET a analyzerResults hasta que el estado sea Succeeded (o falle).
R:
  concepto: puntuacion-confianza
  texto: El resultado trae los campos del esquema y, en documentos, su confianza y su origen.
U:
  titulo: Umbral de confianza
  texto: Decide qué se procesa solo y qué revisa una persona. Microsoft propone empezar con 0,90 para campos críticos.
A:
  titulo: Registrar
  texto: Los campos con confianza suficiente pasan al sistema de la empresa.
H:
  titulo: Revisión humana
  texto: Una persona comprueba los campos dudosos antes de registrarlos.
```

**Ejemplo de principio a fin.** Una gestoría recibe 1 000 facturas al mes: (1) las envía a una copia de `prebuilt-invoice`, (2) espera el resultado, (3) si la confianza del importe es menor de 0,80 las pasa a una persona (unas 120), (4) registra el resto. Se factura la extracción de contenido por páginas y, aparte, los *tokens* del modelo desplegado ([precios](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/pricing-explainer)).

## Puntos clave para el examen

- Foundry: recurso (frontera de administración) y proyectos (frontera de acceso); Foundry Tools son los antiguos Azure AI Services.
- Mensaje de sistema: papel, límites y formato para toda la conversación. Repite la instrucción al final y da una salida («no encontrado»).
- `AIProjectClient` + `DefaultAzureCredential`; `get_openai_client()`; `responses.create` con el **nombre del despliegue**.
- Agente = modelo + instrucciones + herramientas. Tipos: de *prompt*, de *prompt* con voz y alojado.
- Conversations sustituye a Threads; Responses, a Runs; los agentes tienen versiones.
- Voz a voz: API Realtime; agente de voz con ruido e interrupciones: Voice Live; solo transcribir o leer: Azure Speech.
- `recognize_once_async`, una frase; audios largos, reconocimiento continuo o por lotes.
- Imágenes en el mensaje de usuario, por URL o base64; `detail` low, high o auto.
- `dall-e-3` está retirado: se usa GPT-image. *Image Analysis 4.0* está obsoleto.
- Content Understanding: Extract (solo documentos), Classify y Generate; confianza solo en documentos; análisis asíncrono con `Operation-Location`.

## Referencias

- Microsoft, [guía de estudio de AI-901](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901).
- Microsoft, [Foundry](https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry), [inicio rápido](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), [SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview), [control de acceso](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry), [agentes](https://learn.microsoft.com/en-us/azure/foundry/agents/overview), [herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) y [migración](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/migrate).
- Microsoft, [Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text), [Realtime](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/realtime-audio), [Voice Live](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live), [visión](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/gpt-with-vision) e [imágenes](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e).
- Microsoft, [Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview), [analizadores](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/prebuilt-analyzers), [buenas prácticas](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/best-practices) y [elegir la herramienta](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/choosing-right-ai-tool).
