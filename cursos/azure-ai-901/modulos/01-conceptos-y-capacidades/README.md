# Conceptos y capacidades de la IA

Este módulo desarrolla el primer dominio del examen AI-901 (**40–45 %**): qué principios guían una IA responsable, cómo funcionan y se despliegan los modelos generativos y qué carga de trabajo resuelve cada problema. Es teoría de reconocimiento: el examen pide **elegir** el principio, el modelo, el despliegue o la técnica adecuados para un escenario, no programarlos (eso es el módulo 02).

## El examen

| Dato | Valor | Fuente |
|---|---|---|
| Certificación | *Microsoft Certified: Azure AI Fundamentals* | [Página de la certificación](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/) |
| Sustituye a | AI-900, retirado el 30 de junio de 2026 | [Página de AI-900](https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-900/) |
| Puntuación para aprobar | 700 | [Guía de estudio](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901) |
| Duración | 45 minutos de examen y 65 de asiento (los de todos los exámenes *Fundamentals*) | [Duración y experiencia del examen](https://learn.microsoft.com/en-us/credentials/support/exam-duration-exam-experience) |
| Número de preguntas | No se publica; Microsoft indica que la mayoría de sus exámenes tienen entre 40 y 60 | Ídem |
| Tipos de pregunta | No se anuncian; los ejemplos de Microsoft incluyen opción múltiple, construir una lista (ordenar), arrastrar y soltar (emparejar) y zona activa | Ídem |
| Práctica oficial | *Practice Assessment* gratuita y la demostración del examen (*exam sandbox*) | Guía de estudio |
| Requisitos | Conocimientos básicos de Python y familiaridad con los recursos de Azure | Guía de estudio |

Datos consultados el 4 de diciembre de 2026. En los exámenes *Fundamentals* no se puede consultar Microsoft Learn durante la prueba.

## Objetivos de aprendizaje

- **Task 1.1.** Describir los principios de la IA responsable y las consideraciones de cada uno.
- **Task 1.2.** Identificar cómo funcionan los modelos generativos, cómo elegir uno y cómo desplegarlo y configurarlo.
- **Task 1.3.** Identificar las cargas de trabajo de IA y las técnicas de texto, voz, visión y extracción de información.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 1.1.1 | Equidad | [Equidad](#equidad) |
| 1.1.2 | Fiabilidad y seguridad | [Fiabilidad y seguridad](#fiabilidad-y-seguridad) |
| 1.1.3 | Privacidad y seguridad | [Privacidad y seguridad](#privacidad-y-seguridad) |
| 1.1.4 | Inclusión | [Inclusión](#inclusión) |
| 1.1.5 | Transparencia | [Transparencia](#transparencia) |
| 1.1.6 | Responsabilidad | [Responsabilidad](#responsabilidad) |
| 1.2.1 | Cómo funcionan los modelos generativos | [Cómo funcionan](#cómo-funcionan) |
| 1.2.2 | Elegir un modelo por sus capacidades | [Elegir un modelo](#elegir-un-modelo) |
| 1.2.3 | Despliegue y parámetros | [Despliegue y parámetros](#despliegue-y-parámetros) |
| 1.3.1 | Escenarios de las cargas de trabajo | [Cargas de trabajo](#cargas-de-trabajo) |
| 1.3.2 | Técnicas de análisis de texto | [Análisis de texto](#análisis-de-texto) |
| 1.3.3 | Reconocimiento y síntesis de voz | [Voz](#voz) |
| 1.3.4 | Visión artificial y generación de imágenes | [Visión e imágenes](#visión-e-imágenes) |
| 1.3.5 | Extracción de información | [Extracción de información](#extracción-de-información) |

## Teoría

### Tarea 1.1: IA responsable

Microsoft basa su IA responsable en **seis principios**. El examen presenta un caso («un asistente revela datos de otro cliente») y pregunta qué principio está en juego. La clave es identificar **qué se ha roto**: el trato a un grupo, el funcionamiento, los datos, el acceso, la explicación o quién responde.

```mermaid
flowchart TB
    subgraph R["⚖️ <b>IA responsable de Microsoft</b>"]
        F["🤝 <b>Equidad</b><br/>trato justo"]
        S["🛡️ <b>Fiabilidad y seguridad</b><br/>funciona sin causar daño"]
        P["🔒 <b>Privacidad y seguridad</b><br/>protege los datos"]
        I["🌍 <b>Inclusión</b><br/>sirve a todas las personas"]
        T["🔍 <b>Transparencia</b><br/>se entiende cómo decide"]
        A["👤 <b>Responsabilidad</b><br/>alguien responde"]
    end
    class F,S,P,I,T,A accion
```

```nodos
R:
  concepto: ia-responsable
F:
  titulo: Equidad
  texto: El sistema trata a todas las personas de forma justa y no afecta de forma distinta a grupos comparables.
  seccion: 01-conceptos-y-capacidades/teoria#equidad
S:
  titulo: Fiabilidad y seguridad
  texto: Funciona de forma fiable, segura y coherente, también ante situaciones no previstas.
  seccion: 01-conceptos-y-capacidades/teoria#fiabilidad-y-seguridad
P:
  titulo: Privacidad y seguridad
  texto: Protege los datos personales y de la empresa que usa y genera.
  seccion: 01-conceptos-y-capacidades/teoria#privacidad-y-seguridad
I:
  titulo: Inclusión
  texto: Está pensado para que lo usen personas con capacidades y contextos distintos.
  seccion: 01-conceptos-y-capacidades/teoria#inclusión
T:
  titulo: Transparencia
  texto: Las personas entienden qué hace el sistema, cómo decide y qué límites tiene.
  seccion: 01-conceptos-y-capacidades/teoria#transparencia
A:
  titulo: Responsabilidad
  texto: Quienes diseñan y despliegan el sistema responden de cómo funciona.
  seccion: 01-conceptos-y-capacidades/teoria#responsabilidad
```

#### Equidad

**Definición.** Un sistema de IA debe tratar a todas las personas de forma justa y no afectar de manera distinta a grupos en situación parecida. El riesgo nace de los datos: si el histórico refleja decisiones sesgadas, el modelo las aprende.

**Consideraciones:** revisar si los datos de entrenamiento representan a todos los grupos, medir el resultado por grupo (no solo el acierto global) y corregir antes de desplegar.

**Ejemplo de negocio.** Un banco entrena un modelo de préstamos con diez años de decisiones. Aprueba al 70 % de los solicitantes de un barrio y al 45 % de otro con ingresos y deudas equivalentes. El acierto global es alto, pero el modelo no es equitativo: hay que revisar los datos y medir la tasa de aprobación por grupo.

#### Fiabilidad y seguridad

**Definición.** El sistema debe funcionar de forma fiable, segura y coherente: como se diseñó, también ante condiciones no previstas, y resistiendo la manipulación.

**Consideraciones:** probar con casos raros y extremos, vigilar el rendimiento después de desplegar y prever qué pasa cuando falla (por ejemplo, pasar el caso a una persona).

**Ejemplo de negocio.** Un asistente de triaje médico acierta en los casos frecuentes, pero ante síntomas poco comunes da indicaciones peligrosas. El problema no es de datos personales ni de trato a un grupo: el sistema no se comporta de forma segura ante lo inesperado.

#### Privacidad y seguridad

**Definición.** El sistema debe proteger los datos personales y de la empresa: los que usa para entrenar, los que recibe en cada petición y los que devuelve.

**Consideraciones:** minimizar los datos personales, controlar quién accede, cifrar y evitar que el modelo revele información de otras personas.

**Ejemplo de negocio.** El chatbot de una aseguradora, al preguntarle por «mi póliza», muestra la de otro cliente. Se incumple la privacidad: hay que restringir qué datos puede recuperar el asistente para cada usuario.

#### Inclusión

**Definición.** El sistema debe servir a todas las personas, con independencia de sus capacidades físicas, su idioma, su acento o su contexto.

**Consideraciones:** diseñar con personas diversas desde el principio, ofrecer varias formas de uso (voz, texto, subtítulos) y probar con usuarios reales de esos grupos.

**Ejemplo de negocio.** Un servicio de atención por voz entiende bien a los clientes de una región y falla con los de otra por su acento, o no ofrece alternativa a una persona sorda. El sistema excluye a una parte de los usuarios.

#### Transparencia

**Definición.** Las personas deben entender qué hace el sistema, cómo llega a sus decisiones y qué límites tiene. Incluye saber que se está hablando con una IA.

**Consideraciones:** explicar los factores que pesan en una decisión, avisar de que el contenido lo genera una IA y documentar los usos previstos y las limitaciones. Microsoft publica para sus servicios **notas de transparencia** (*transparency notes*), que describen cómo funciona cada tecnología, sus usos previstos y sus límites.

**Ejemplo de negocio.** Una empresa rechaza candidaturas con un modelo y nadie sabe explicar a los candidatos por qué. Aunque el modelo fuera justo, falta transparencia: hay que poder explicar qué factores pesaron.

#### Responsabilidad

**Definición.** Las personas que diseñan y despliegan un sistema de IA deben responder de cómo funciona. La IA no es «responsable» de nada: siempre hay una persona u organización que lo es.

**Consideraciones:** nombrar a un responsable, establecer revisiones y aprobaciones, conservar el control humano sobre las decisiones importantes y cumplir las normas del sector.

**Ejemplo de negocio.** Un algoritmo de precios sube las tarifas de forma abusiva durante una emergencia y nadie de la empresa sabe quién lo aprobó ni quién puede pararlo. Falta responsabilidad: un comité debería aprobar y supervisar el sistema.

#### Elegir el principio

| Si el escenario dice… | El principio es… |
|---|---|
| Grupos comparables reciben resultados distintos | Equidad |
| El sistema falla o hace daño ante un caso raro, o lo manipulan | Fiabilidad y seguridad |
| Se exponen datos de personas o de la empresa | Privacidad y seguridad |
| Una parte de los usuarios no puede usarlo (acento, discapacidad, idioma) | Inclusión |
| Nadie sabe cómo decide, o no se avisa de que es una IA | Transparencia |
| Nadie responde del sistema ni puede corregirlo | Responsabilidad |

#### Cómo ayuda Microsoft Foundry: los guardarraíles

Los **guardarraíles** de Foundry (antes «filtros de contenido») aplican parte de estos principios de forma automática. Revisan el contenido en varios **puntos de intervención**: la entrada del usuario y la salida del modelo y, solo en los agentes y en versión preliminar, la llamada a una herramienta y su respuesta.

```mermaid
flowchart LR
    U["💬 <b>Entrada del usuario</b>"] --> G1["🛡️ <b>Guardarraíl</b><br/>revisa la entrada"]
    G1 --> M["🧠 <b>Modelo</b>"]
    M --> G2["🛡️ <b>Guardarraíl</b><br/>revisa la salida"]
    G2 --> R["📤 <b>Respuesta</b>"]
    M -.->|"solo agentes, preliminar"| H["🧰 <b>Herramienta</b><br/>llamada y respuesta revisadas"]
    class U,R dato
    class G1,G2 aviso
    class M gen
    class H servicio
```

```nodos
U:
  titulo: Entrada del usuario
  texto: El prompt que envía la aplicación. Se revisa antes de llegar al modelo.
G1:
  concepto: guardarrail
  texto: En la entrada busca contenido dañino y, con Prompt Shields, intentos de manipular al modelo.
M:
  titulo: Modelo
  texto: El modelo desplegado en Foundry que genera la respuesta.
G2:
  concepto: guardarrail
  texto: En la salida busca contenido dañino y material protegido antes de devolver la respuesta.
R:
  titulo: Respuesta
  texto: Lo que recibe la aplicación si ningún guardarraíl la bloquea.
H:
  titulo: Herramienta de un agente
  texto: En los agentes, los guardarraíles también pueden revisar la llamada a una herramienta y lo que devuelve (versión preliminar).
```

| Control | Qué detecta | Para qué sirve |
|---|---|---|
| **Categorías de daño** | Odio, contenido sexual, autolesiones y violencia, con cuatro niveles de gravedad: seguro, bajo, medio y alto | Evitar respuestas dañinas |
| ***Prompt Shields*** (ataques en el *prompt* del usuario) | Intentos de saltarse las reglas del modelo (*jailbreak*); activado por defecto | Resistir la manipulación directa |
| ***Prompt Shields*** (ataques en documentos) | Instrucciones ocultas en documentos o datos que el modelo lee (ataque indirecto); **desactivado** por defecto | Resistir la manipulación a través de los datos |
| **Material protegido** | Texto o código protegido por derechos | No reproducir contenido ajeno |
| **Datos personales** (preliminar) | Información personal en las respuestas | No revelar datos de personas |

**Ejemplo numérico de umbral.** El umbral de bloqueo decide desde qué gravedad se bloquea. Con el umbral **medio** se bloquea el contenido de gravedad media y alta, y se deja pasar el bajo; con el umbral **bajo** se bloquea solo el de gravedad alta. Si en un día llegan 1 000 respuestas con violencia de gravedad baja, 40 de media y 5 de alta, un umbral medio bloquea 45 y deja pasar las 1 000 de gravedad baja. El contenido «seguro» nunca se bloquea.

Por defecto, los modelos llevan el guardarraíl `Microsoft.DefaultV2`. Desactivarlo en la salida de los modelos vendidos por Azure exige que Microsoft apruebe la modificación ([guardarraíles](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview)).

### Tarea 1.2: modelos

#### Cómo funcionan

Un modelo generativo de lenguaje es un modelo de *deep learning* (de la familia *transformer*) entrenado con enormes cantidades de texto. Funciona en cuatro pasos que se repiten:

1. **Tokens.** Divide el texto en fragmentos (*tokens*): palabras, partes de palabra o signos.
2. ***Embeddings*.** Convierte cada *token* en un vector de números. Los significados parecidos quedan cerca: «perro» y «cachorro» tienen vectores próximos.
3. **Atención.** Pondera qué *tokens* del contexto importan para cada uno: en «el banco del parque estaba mojado», la atención relaciona «banco» con «parque», no con dinero.
4. **Predicción.** Calcula la probabilidad de cada posible *token* siguiente, elige uno, lo añade al texto y repite.

```mermaid
flowchart LR
    T["✂️ <b>Tokens</b><br/>el texto se divide"] --> E["🔢 <b>Embeddings</b><br/>vectores con significado"]
    E --> A["🎯 <b>Atención</b><br/>relaciona los tokens"]
    A --> P["🎲 <b>Predicción</b><br/>siguiente token"]
    P -.->|"se repite"| T
    class T dato
    class E,A dl
    class P gen
```

```nodos
T:
  concepto: token
E:
  concepto: embedding
A:
  titulo: Atención
  texto: Mecanismo del transformer que pondera qué partes del texto importan para interpretar cada token.
P:
  titulo: Predicción
  texto: El modelo calcula la probabilidad de cada token siguiente y elige uno según esas probabilidades y los parámetros.
```

**Ejemplo numérico.** Ante «El cielo está…», el modelo podría calcular: «despejado» 0,55, «nublado» 0,30, «azul» 0,12 y «verde» 0,03. Con una temperatura baja elegirá casi siempre «despejado»; con una más alta, «nublado» o «azul» saldrán más a menudo. El modelo **no consulta una base de datos**: genera lo más probable. Por eso puede **alucinar**, es decir, dar una respuesta convincente pero falsa.

Otros conceptos que el examen da por sabidos:

- **Ventana de contexto:** cuántos *tokens* (entrada y salida) puede manejar el modelo en una petición.
- **Fundamentación** (*grounding*): dar al modelo los datos en los que debe basarse (por ejemplo, documentos recuperados de una búsqueda) para reducir las alucinaciones. Microsoft la recomienda expresamente.
- **Modelo multimodal:** acepta o genera más de un tipo de contenido (texto, imagen, audio).

#### Elegir un modelo

El catálogo de **Foundry Models** tiene más de 10 000 modelos y publica unos 50 nuevos cada mes. Se divide en dos grupos ([Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview)):

| Grupo | Quién lo aloja y da soporte | Cuándo elegirlo |
|---|---|---|
| **Vendidos por Azure** (*sold by Azure*) | Microsoft, con los términos de producto de Microsoft y su revisión de IA responsable | Quieres soporte y condiciones de Microsoft |
| **De socios y comunidad** | Terceros, laboratorios y la comunidad; se despliegan en proceso gestionado o sin servidor | Necesitas un modelo concreto que no vende Azure |

Cada modelo tiene una **ficha** (datos rápidos, detalles, despliegues, pruebas comparativas y licencia), y el catálogo ofrece una **clasificación** (*leaderboard*) con métricas de calidad, coste y rendimiento para comparar.

| Necesidad del caso | Capacidad que buscar |
|---|---|
| Conversar, redactar, resumir | Modelo de generación de texto (chat) |
| Responder sobre una foto o un gráfico | Modelo multimodal con visión |
| Crear imágenes a partir de una descripción | Modelo de generación de imágenes (serie GPT-image) |
| Conversación hablada en tiempo real | Modelo de audio en tiempo real |
| Buscar por significado o comparar textos | Modelo de *embeddings* |
| Problemas de varios pasos (matemáticas, planificación, código) | Modelo de razonamiento |
| Mucho volumen, respuesta rápida y barata | Modelo pequeño |

**Ejemplo de negocio.** Una cadena de tiendas quiere: (1) un buscador que encuentre productos por descripción («algo para la lluvia» → paraguas), (2) un chat que responda dudas y (3) que el chat entienda fotos de tickets. Necesita un modelo de *embeddings* para (1) y un modelo de chat **multimodal** para (2) y (3).

**Modelos de razonamiento.** Dedican *tokens* a «pensar» antes de responder. Esos *tokens* de razonamiento se facturan como salida. Microsoft no recomienda las técnicas clásicas de ingeniería de *prompts* con ellos (por ejemplo, pedir que piensen paso a paso), y la mayoría no admiten parámetros como la temperatura ([modelos de razonamiento](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning)).

#### Despliegue y parámetros

Para usar un modelo vendido por Azure hay que **desplegarlo**: darle un nombre y elegir un **tipo de despliegue**, que decide dónde se procesan los datos y cómo se paga ([tipos de despliegue](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types)).

| Tipo | Dónde se procesan los datos | Pago | Elígelo si… |
|---|---|---|---|
| **Global Standard** | En cualquier región de Azure | Por *token* | Empiezas: Microsoft lo recomienda para la mayoría de cargas |
| **Data Zone Standard** | Dentro de una zona de datos (EE. UU., UE o Asia-Pacífico) | Por *token* | Los datos no deben salir de la zona (por ejemplo, la UE) |
| **Standard** | Dentro de la geografía de Azure del recurso | Por *token* | Hay requisitos de ubicación más estrictos |
| **Provisioned** (Global, Data Zone o Regional) | Según su ámbito | Capacidad reservada (PTU) | El tráfico es alto y previsible y necesitas latencia estable |
| **Batch** (Global o Data Zone) | Según su ámbito | Un 50 % menos que Global Standard, con un objetivo de 24 horas | El trabajo no es urgente (procesar miles de documentos por la noche) |
| **Developer** | En cualquier región | Por *token* | Solo para **evaluar modelos ajustados**: dura 24 horas y no tiene acuerdo de servicio ni garantía de residencia |

**Ejemplo numérico.** Una empresa resume cada noche 200 000 correos. Si con Global Standard le cuesta 100 unidades, con Global Batch le cuesta 50, porque Batch es un 50 % más barato; a cambio, los resultados pueden tardar hasta 24 horas y no hay respuesta en tiempo real. Para el chat de su web, en cambio, Batch no sirve.

Parámetros principales al llamar al modelo:

| Parámetro | Efecto | Cuándo tocarlo |
|---|---|---|
| **Temperatura** (de 0 a 2) | Más alta, respuestas más variadas; más baja, más previsibles | Baja para datos y clasificación; más alta para ideas creativas |
| **top_p** | Limita la elección a los *tokens* más probables hasta sumar esa probabilidad | Otra forma de controlar la variedad |
| **Máximo de *tokens* de salida** | Limita la longitud de la respuesta (y su coste) | Respuestas cortas o presupuesto ajustado |

Microsoft recomienda **cambiar la temperatura o top_p, pero no los dos** a la vez ([ingeniería de prompts](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)).

### Tarea 1.3: cargas de trabajo

#### Cargas de trabajo

| Carga | Qué hace | Escenario típico |
|---|---|---|
| **IA generativa** | Crea contenido nuevo: texto, imágenes, código | Redactar respuestas a clientes |
| **IA con agentes** (*agentic AI*) | Persigue un objetivo en varios pasos, usando herramientas | Reservar un viaje consultando vuelos y calendario |
| **Análisis de texto** | Extrae significado de un texto | Medir la opinión de las reseñas |
| **Voz** | Convierte voz en texto y texto en voz | Transcribir reuniones; leer avisos en voz alta |
| **Visión artificial** | Interpreta imágenes y vídeo | Detectar si los operarios llevan casco |
| **Extracción de información** | Convierte contenido no estructurado en datos estructurados | Sacar el importe y la fecha de las facturas |

**Generativa o con agentes.** Un modelo generativo **responde** a una petición. Un **agente** combina un modelo, instrucciones y **herramientas** para **actuar**: decide qué pasos dar, llama a sistemas externos y comprueba el resultado. Si el escenario habla de «realizar una tarea», «consultar sistemas» o «tomar acciones», es un agente.

#### Análisis de texto

| Técnica | Qué obtiene | Ejemplo con «El envío a Sevilla del 3 de mayo llegó roto: un desastre» |
|---|---|---|
| **Extracción de palabras clave** | Los temas principales | «envío», «roto» |
| **Detección de entidades** (NER) | Personas, lugares, fechas, organizaciones, importes | «Sevilla» (lugar), «3 de mayo» (fecha) |
| **Análisis de sentimiento** | Opinión positiva, negativa, neutra o mixta | Negativo |
| **Resumen** | Una versión más corta | **Extractivo**: selecciona las frases originales más importantes. **Abstractivo**: redacta frases nuevas |

**Trampa típica.** La detección de entidades **identifica y clasifica** elementos (Sevilla es un lugar); la extracción de palabras clave saca **los temas** sin clasificarlos.

**Con qué se hace.** **Azure Language** ofrece estas técnicas como servicio especializado, con resultados estructurados. Microsoft recomienda para trabajo nuevo la detección de datos personales (PII), la detección de idioma, el reconocimiento de entidades y el análisis de textos de salud. La extracción de frases clave, el sentimiento, el resumen y la comprensión del lenguaje conversacional son ahora **funciones heredadas**: siguen funcionando para las implantaciones existentes ([Azure Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview)). Para un proyecto nuevo, esas técnicas se resuelven con un **modelo generativo** y unas buenas instrucciones (módulo 02).

#### Voz

| Capacidad | Qué hace | Ejemplo |
|---|---|---|
| **Reconocimiento de voz** (*speech to text*) | Convierte voz en texto: en **tiempo real** (audio en directo), **transcripción rápida** (ficheros) o **por lotes** (grandes volúmenes, asíncrono) | Subtítulos en directo; transcribir 5 000 llamadas grabadas |
| **Síntesis de voz** (*text to speech*) | Convierte texto en voz con voces neuronales; con **SSML** se ajustan tono, pronunciación, velocidad y volumen | Un contestador que lee el saldo |
| **Traducción de voz** | Traduce voz a texto o a voz en otro idioma | Reunión con clientes extranjeros |
| **Identificación del idioma** | Detecta qué idioma se habla | Centralita multilingüe |
| **Evaluación de la pronunciación** | Puntúa la exactitud y la fluidez | Aplicación para aprender idiomas |
| **Diarización** | Separa quién habla en cada momento | Acta de una reunión con varios participantes |

**Modelos personalizados.** *Custom speech* entrena el reconocimiento con vocabulario propio (nombres de productos, jerga médica). Las voces personalizadas (*custom neural voice*, *personal voice*) son de **acceso limitado**: requieren registro y aprobación de Microsoft, por el riesgo de suplantar a una persona ([acceso limitado](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/text-to-speech/limited-access)).

**Trampa típica.** Reconocimiento es voz → texto; síntesis es texto → voz. Un escenario de «leer en voz alta» es síntesis aunque mencione un micrófono en otro sitio.

#### Visión e imágenes

| Pregunta del escenario | Técnica | Ejemplo |
|---|---|---|
| ¿Qué es esta imagen? | **Clasificación de imágenes** | ¿La foto es de un gato o de un perro? |
| ¿Qué objetos hay y **dónde**? | **Detección de objetos** (devuelve cuadros delimitadores) | Contar coches en un aparcamiento |
| ¿Qué texto contiene? | **OCR** (reconocimiento óptico de caracteres) | Leer matrículas o carteles |
| Describirla o responder preguntas abiertas | **Modelo multimodal** con visión | «¿Qué riesgo de seguridad ves en esta obra?» |
| Crear una imagen nueva | **Modelo de generación de imágenes** | Ilustraciones para una campaña |
| Analizar caras | **Detección facial** (Azure Face) | Comprobar que hay una cara en la foto del carné |

**Ejemplo numérico.** En una foto de un aparcamiento, la clasificación responde «aparcamiento» (una etiqueta para toda la imagen). La detección de objetos responde «12 coches» con 12 cuadros, cada uno con su posición y su confianza (por ejemplo, 0,94).

**Disponibilidad.** *Image Analysis 4.0* de Azure Vision está **obsoleto** y se retirará el 25 de septiembre de 2028; el OCR de Vision figura como heredado. Microsoft indica como sustitutos los modelos GPT con visión o Content Understanding (y, para leer texto, el modelo Read de Document Intelligence) ([opciones de migración](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)). **Azure Face** es de acceso limitado: Microsoft retiró la detección de emociones y de género, y limita la de edad, sonrisa, vello facial, pelo y maquillaje ([Face](https://learn.microsoft.com/en-us/azure/ai-services/face/overview-identity)).

**Generación de imágenes.** Los modelos de la serie **GPT-image** crean imágenes a partir de una descripción y pueden editarlas. `dall-e-3` se **retiró el 4 de marzo de 2026**: para proyectos nuevos se usa GPT-image ([generación de imágenes](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/dall-e)).

#### Extracción de información

Consiste en convertir contenido no estructurado en **datos estructurados** que un programa puede guardar o procesar:

| Origen | Qué se extrae | Ejemplo |
|---|---|---|
| Texto y documentos | Campos (importe, fecha, NIF), tablas | Facturas, contratos |
| Imágenes | Texto, descripción, categoría | Fotos de daños de un siniestro |
| Audio | Transcripción, resumen, temas | Llamadas al centro de atención |
| Vídeo | Escenas, transcripción, descripción por segmento | Grabaciones de formación |

En Foundry, la herramienta para todas estas fuentes es **Azure Content Understanding**. **Azure Document Intelligence** sigue disponible y Microsoft la recomienda para formularios estándar con modelos ya hechos o entrenados con ejemplos etiquetados; para documentos variados o no estructurados recomienda Content Understanding ([elegir la herramienta](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/choosing-right-ai-tool)).

El resultado de un documento puede llevar una **puntuación de confianza** (de 0 a 1) por campo, que sirve para decidir qué revisa una persona.

**Ejemplo numérico.** Con un umbral de 0,80, una factura cuyo importe se lee con confianza 0,62 va a revisión humana y otra con 0,97 se procesa sola. Si de 1 000 facturas 120 quedan por debajo del umbral, una persona revisa 120 en lugar de 1 000. Microsoft propone empezar con 0,90 para los campos críticos, 0,80 para los importantes y 0,70 para el resto, y ajustar con pruebas ([buenas prácticas](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/concepts/best-practices)).

## Puntos clave para el examen

- Seis principios: equidad, fiabilidad y seguridad, privacidad y seguridad, inclusión, transparencia y responsabilidad. Identifica qué se ha roto en el escenario.
- Fiabilidad y seguridad: funcionar sin causar daño. Privacidad y seguridad: proteger los datos.
- Los guardarraíles revisan entrada y salida: categorías de daño con cuatro niveles, Prompt Shields y material protegido.
- El modelo predice *tokens*; no consulta datos, por eso alucina. La fundamentación lo reduce.
- Global Standard para empezar; Data Zone si los datos no deben salir de la zona; Provisioned para tráfico alto y previsible; Batch (−50 %, 24 h) si no urge; Developer solo para evaluar modelos ajustados.
- Cambia la temperatura o top_p, no los dos.
- Entidades clasifica (lugar, fecha); palabras clave saca temas. Resumen extractivo copia frases; abstractivo las redacta.
- Clasificar dice qué es; detectar dice qué hay y dónde.
- `dall-e-3` e *Image Analysis 4.0* no son para proyectos nuevos.
- La confianza decide qué revisa una persona.

## Referencias

- Microsoft, [guía de estudio de AI-901](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901) y [duración y experiencia del examen](https://learn.microsoft.com/en-us/credentials/support/exam-duration-exam-experience).
- Microsoft, [IA responsable](https://learn.microsoft.com/en-us/azure/machine-learning/concept-responsible-ai), [guardarraíles](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview), [niveles de gravedad](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-severity-levels) y [Prompt Shields](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields).
- Microsoft, [Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview), [tipos de despliegue](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types), [ingeniería de prompts](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering) y [modelos de razonamiento](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning).
- Microsoft, [Language](https://learn.microsoft.com/en-us/azure/ai-services/language-service/overview), [Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/overview), [Vision](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview) y [Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview).
