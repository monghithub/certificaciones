# Técnicas para mejorar los resultados

Este módulo desarrolla la tercera sección, alrededor del **20 %** del examen: por qué fallan los modelos fundacionales y qué se hace para que respondan mejor, desde el *prompt* hasta la fundamentación con datos y los parámetros.

## Objetivos de aprendizaje

- **Task 3.1.** Describir cómo superar las limitaciones de los modelos fundacionales.
- **Task 3.2.** Describir las técnicas de *prompt engineering* y su importancia.
- **Task 3.3.** Identificar las técnicas de *grounding* y sus usos.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 3.1.1 | Limitaciones de los modelos fundacionales | [Limitaciones de los modelos](#limitaciones-de-los-modelos) |
| 3.1.2 | Prácticas recomendadas para abordarlas | [Qué hacer con cada limitación](#qué-hacer-con-cada-limitación) |
| 3.1.3 | Vigilancia y evaluación continuas | [Vigilar y evaluar](#vigilar-y-evaluar) |
| 3.2.1 | Qué es el *prompt engineering* | [Qué es el prompt engineering](#qué-es-el-prompt-engineering) |
| 3.2.2 | Técnicas de *prompting* | [Técnicas de prompting](#técnicas-de-prompting) |
| 3.2.3 | Técnicas avanzadas | [Técnicas avanzadas](#técnicas-avanzadas) |
| 3.3.1 | *Grounding* y sus fuentes | [Grounding](#grounding) |
| 3.3.2 | Cómo afecta RAG a la salida | [RAG](#rag) |
| 3.3.3 | Oferta de *grounding* de Google Cloud | [Grounding en Google Cloud](#grounding-en-google-cloud) |
| 3.3.4 | Parámetros de muestreo | [Parámetros de muestreo](#parámetros-de-muestreo) |

## Teoría

### Tarea 3.1: limitaciones

#### Limitaciones de los modelos

| Limitación | Qué es (guía de estudio) | Ejemplo de negocio |
|---|---|---|
| **Dependencia de los datos** | El rendimiento depende mucho de los datos; si son sesgados o incompletos, las salidas lo reflejan | Ignora un mercado que no estaba en los datos |
| **Fecha de corte** (*knowledge cutoff*) | El modelo se entrenó hasta una fecha y no conoce lo posterior | No sabe la tarifa que se aprobó ayer |
| **Sesgo** | Aprende de datos que pueden contener sesgos, y los amplifica | Anuncios de empleo con lenguaje que excluye a un grupo |
| **Equidad** | Evaluar si el modelo trata de forma justa a todos los grupos es parte del desarrollo responsable | Respuestas peores en un idioma minoritario |
| **Alucinaciones** | Salidas que no son correctas ni se basan en información real | Cita una sentencia que no existe |
| **Casos límite** | Situaciones raras o atípicas que muestran sus debilidades | Una fecha del 29 de febrero o un nombre poco habitual |

**Criterio.** Pregúntate de dónde viene el fallo: ¿le falta información reciente? (fecha de corte); ¿inventa? (alucinación); ¿trata peor a un grupo? (sesgo y equidad); ¿falla solo en lo raro? (casos límite); ¿falla porque los datos de entrenamiento eran malos? (dependencia de los datos).

**Trampa típica.** Confundir sesgo con alucinación: el sesgo es un trato sistemáticamente distinto; la alucinación es una afirmación falsa presentada como cierta.

#### Qué hacer con cada limitación

| Práctica | Qué hace | Encaja con | No sirve para… y entonces |
|---|---|---|---|
| ***Grounding*** | Conecta la salida con fuentes verificables | Alucinaciones, fecha de corte | Cambiar el estilo del modelo: *prompt* o ajuste fino |
| **RAG** | Recupera información y la añade al *prompt* | Datos internos o que cambian | Enseñar un formato o tono: *prompt engineering* |
| ***Prompt engineering*** | Mejora las instrucciones | Formato, tono, precisión | Aportar datos que el modelo no conoce: RAG |
| **Ajuste fino** (*fine-tuning*) | Mejora un modelo preentrenado en una tarea o dominio concretos | Estilo o tarea muy especializados | Mantener al día datos que cambian cada hora: RAG |
| **Persona en el bucle** (*human in the loop*, HITL) | Integra la revisión y la opinión humanas en el flujo | Decisiones de alto riesgo, contenido sensible | Volúmenes enormes de bajo riesgo: automatizar y revisar por muestreo |

**Orden razonable.** Primero el *prompt* (lo más barato), luego *grounding* o RAG si faltan datos, y el ajuste fino cuando lo anterior no basta.

**Persona en el bucle.** La guía de estudio la recomienda para la **moderación de contenido** (detecta lo que los algoritmos pasan por alto), las **aplicaciones sensibles** (sanidad, finanzas) y las **decisiones de alto riesgo**. Puede ser:

- **Revisión antes de generar o publicar** (*pre-generation review*): expertos validan las salidas antes del despliegue y detectan errores o sesgos antes de que lleguen al usuario.
- **Revisión después** (*post-generation review*): revisión y comentarios continuos tras el despliegue para que el modelo mejore y se adapte.

**Ejemplo resuelto.** Un hospital usa un asistente que resume historias clínicas. Las alucinaciones se reducen fundamentando los resúmenes en la propia historia (*grounding*), pero como el resumen influye en decisiones médicas, un médico lo revisa antes de incorporarlo (HITL antes de publicar). El estilo de los resúmenes se fija con el *prompt*.

**Trampa típica.** «RAG elimina las alucinaciones». Las reduce, pero si el documento recuperado está mal o no contiene la respuesta, el modelo puede seguir equivocándose.

#### Vigilar y evaluar

| Práctica recomendada | Herramienta de Google Cloud | Para qué |
|---|---|---|
| **Versiones** | Model Registry | Saber qué versión está en producción y volver atrás |
| **Seguimiento del rendimiento** e **indicadores clave** (KPI) | Métricas del modelo | Comprobar que cumple los objetivos |
| **Vigilancia de la deriva** (*drift*) | Model Monitoring | Detectar que el acierto cambia con el tiempo |
| **Gestión de las características** | Agent Platform Feature Store | Gestionar los datos (características) que usa el modelo |
| **Automatización** | Agent Platform Pipelines | Automatizar entrenamiento, evaluación y despliegue |
| **Parches de seguridad y actualizaciones** | — | Mantener seguro el sistema |
| **Actualización automática de modelos** | — | Pasar a versiones mejoradas; conviene probarlas antes |

Model Monitoring distingue dos problemas ([documentación](https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/overview)):

- **Desajuste entre entrenamiento y producción** (*training-serving skew*): los datos de producción se distribuyen distinto que los de entrenamiento.
- **Deriva** (*inference drift*): los datos de producción cambian de forma significativa con el tiempo.

**Ejemplo resuelto.** Un modelo de previsión de ventas acertaba el 92 % al lanzarlo. Tras una campaña nueva, los pedidos cambian de patrón y el acierto baja al 81 %. Model Monitoring avisa de la deriva, el equipo reentrena con datos recientes mediante un *pipeline*, registra la versión 2 en Model Registry y, si empeora, vuelve a la 1.

**Trampa típica.** Dar por terminado el proyecto al desplegar: sin vigilancia, la deriva pasa inadvertida.

### Tarea 3.2: prompts

#### Qué es el prompt engineering

**Prompting** es la forma de interactuar con los modelos fundacionales y guiarlos: darles instrucciones o entradas para obtener la salida deseada. El ***prompt engineering*** es el arte y la ciencia de crear entradas eficaces para sacar el máximo partido al modelo y adaptar las respuestas a cada necesidad.

**Por qué importa.** Es la palanca más barata y rápida: no cambia el modelo, no necesita datos de entrenamiento y se prueba en minutos. Un mismo modelo da resultados muy distintos según el *prompt*.

**Ejemplo.** «Resume este correo» frente a «Eres el responsable de atención al cliente. Resume este correo en tres viñetas: problema, lo que pide el cliente y plazo. Si falta algún dato, escribe "no indicado"». El segundo fija rol, formato y qué hacer si falta información.

**Buenas prácticas para agilizar el trabajo** (guía de estudio): guardar los *prompts* como **plantillas**, **encadenar** la conversación en el mismo chat para conservar el contexto, usar la **información guardada** en Gemini y crear **Gems** con instrucciones fijas.

**Trampa típica.** Recurrir al ajuste fino antes de probar a mejorar el *prompt*.

#### Técnicas de prompting

| Técnica | Cómo | Cuándo | Ejemplo |
|---|---|---|---|
| ***Zero-shot*** | Pedir la tarea sin ejemplos | Tarea sencilla y conocida | «Traduce al inglés: …» |
| ***One-shot*** | Dar un ejemplo | Mostrar el formato | Un ejemplo de ficha de producto y pedir otra |
| ***Few-shot*** | Dar varios ejemplos | Formato o criterio con matices | Cinco reseñas clasificadas y pedir clasificar la sexta |
| **De rol** (*role prompting*) | Asignar una personalidad al modelo | Fijar estilo, tono y enfoque | «Actúa como asesor fiscal…» |
| **Encadenado** (*prompt chaining*) | Conversación de ida y vuelta, en pasos | Tareas largas que se refinan | Primero el índice, después cada apartado |

**Ejemplo resuelto.** Un equipo clasifica reseñas en «producto», «envío» y «atención». Con *zero-shot*, el modelo duda con «llegó tarde y roto». Con *few-shot*, se incluyen cuatro ejemplos, uno de ellos con una reseña mixta clasificada según el criterio de la empresa, y el modelo aprende ese criterio sin entrenar nada.

**Trampa típica.** Confundir *one-shot* (un ejemplo) con *zero-shot* (ninguno).

#### Técnicas avanzadas

| Técnica | Cómo | Cuándo |
|---|---|---|
| **Cadena de razonamiento** (*chain-of-thought*, CoT) | Guiar con ejemplos que muestran pasos intermedios de razonamiento | Problemas de varios pasos: cálculos, comparaciones |
| **ReAct** (*reason and act*) | El modelo razona y **actúa** (por ejemplo, consulta una herramienta) en un bucle | Agentes que necesitan datos externos |
| ***Metaprompting*** | Usar *prompts* para que el modelo genere, modifique o interprete otros *prompts* | Crear y estandarizar plantillas |

**Ejemplo.** Para calcular el coste total de un pedido con descuentos escalonados, CoT pide que muestre cada paso. Para responder «¿llegará mi pedido antes del viernes?», hace falta ReAct: el modelo razona que necesita el estado del envío, consulta la herramienta de seguimiento y responde con ese dato.

**Trampa típica.** CoT y ReAct no son lo mismo: CoT razona por pasos; ReAct además actúa con herramientas.

### Tarea 3.3: grounding

#### Grounding

El ***grounding*** (fundamentación) conecta la salida del modelo con fuentes de información verificables. Reduce las alucinaciones y supera la fecha de corte.

| Fuente | Qué es | Ejemplo | Riesgo a vigilar |
|---|---|---|---|
| **Datos propios** (*first-party*) | Datos de la empresa | Políticas internas, catálogo, historial de clientes | Permisos y privacidad |
| **Datos de terceros** | Datos de otra organización | Datos de mercado o meteorológicos contratados | Licencia y calidad del proveedor |
| **Datos del mundo** | Información pública | Noticias o precios públicos con Google Search | Fiabilidad de la fuente |

**Ejemplo.** Un asesor financiero virtual combina las carteras de sus clientes (propios), las cotizaciones de un proveedor contratado (terceros) y las noticias del día (mundo). **Trampa:** «datos de terceros» no son los datos públicos de la web: son datos de otra organización, normalmente bajo contrato.

#### RAG

La **generación aumentada por recuperación** (*retrieval-augmented generation*, RAG) sigue estos pasos (guía de estudio):

```mermaid
flowchart LR
    P["❓ <b>Pregunta</b>"] --> R["🔎 <b>Recuperar</b><br/>información relevante"]
    R --> A["🧩 <b>Aumentar</b><br/>añadirla al prompt"]
    A --> G["✨ <b>Generar</b><br/>respuesta apoyada en ella"]
    G -.->|"iterar (opcional)"| R
    class P dato
    class R,A proceso
    class G gen
```

```nodos
P:
  titulo: Pregunta
  texto: Lo que pide la persona.
R:
  titulo: Recuperación
  texto: El sistema busca en fuentes externas la información relevante para la pregunta.
A:
  titulo: Aumento
  texto: Incorpora lo recuperado al prompt que recibe el LLM.
G:
  concepto: rag
```

**Cómo afecta a la salida.**

| Efecto | Por qué |
|---|---|
| Respuestas **más actuales** | Usa información posterior a la fecha de corte |
| Respuestas **más verificables** | Se pueden citar las fuentes recuperadas |
| **Menos alucinaciones** | El modelo se apoya en datos reales |
| Calidad **dependiente de la recuperación** | Si recupera un documento erróneo o irrelevante, la respuesta también lo será |
| **Más contexto, más coste** | Cada consulta añade texto al *prompt* |

**Ejemplo resuelto.** Un asistente de recursos humanos responde «¿cuántos días de vacaciones tengo?». Sin RAG, da una cifra genérica. Con RAG, recupera el convenio de la empresa (23 días hábiles) y responde con esa cifra y la cita del documento. Si el convenio del índice está desactualizado, la respuesta también lo estará.

**Trampa típica.** Pensar que RAG modifica el modelo: el modelo no cambia; cambia lo que recibe.

#### Grounding en Google Cloud

La guía del examen cita tres ofertas:

| Opción | Qué es | Elígela si… |
|---|---|---|
| **RAG ya montado con Agent Search** | Búsqueda y recuperación gestionadas sobre tus documentos o tu web | Quieres resultados rápidos con poco trabajo |
| **API de RAG** (RAG Engine) | Servicio de RAG gestionado y configurable | Necesitas controlar troceado, índice y recuperación |
| ***Grounding* con Google Search** | Fundamenta la respuesta en la búsqueda pública de Google | Necesitas información pública y actual |

La [página de *grounding*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview) de Agent Platform lista más fuentes, como Google Maps, Elasticsearch o tu propia API de búsqueda (4 de diciembre de 2026).

**Ejemplo.** Una agencia de viajes fundamenta en Google Search las preguntas sobre eventos de la ciudad y en Agent Search las de su propio catálogo. **Trampa:** usar Google Search para responder sobre documentos internos que no son públicos.

#### Parámetros de muestreo

Valores de la [documentación de parámetros](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values), consultada el 4 de diciembre de 2026:

| Parámetro | Qué controla | Dato |
|---|---|---|
| **Recuento de *tokens*** | Fragmentos de texto con significado (palabras, signos) que procesa el modelo | Un *token* son unos cuatro caracteres; 100 *tokens*, unas 60–80 palabras |
| **Temperatura** | La aleatoriedad o «creatividad» al elegir palabras | En Gemini, de 0 a 2, con 1 por defecto y como valor inicial recomendado. Con 0 elige casi siempre lo más probable |
| **Top-p** (*nucleus sampling*) | Solo considera los *tokens* más probables hasta sumar esa probabilidad | Más bajo, menos aleatorio |
| **Filtros de seguridad** (*safety settings*) | Bloquean contenido potencialmente dañino: odio, acoso, sexual explícito, peligroso | Umbrales configurables por categoría |
| **Longitud de salida** | Máximo de *tokens* que genera | Respuestas más cortas, más baratas |

**Ejemplo de top-p.** Si las opciones son «casa» (0,5), «piso» (0,3), «villa» (0,15) y «nave» (0,05), con top-p 0,8 solo se consideran «casa» y «piso» (0,5 + 0,3 = 0,8).

**Ejemplo de tokens.** Un informe de 6 000 palabras ocupa entre unos 7 500 y 10 000 *tokens* (6 000 / 0,8 y 6 000 / 0,6). Saberlo permite estimar el coste y si cabe en la ventana de contexto.

**Criterio.** Para respuestas exactas y repetibles (clasificar, extraer datos), temperatura baja. Para ideas o textos creativos, más alta.

**Filtros de seguridad: valor por defecto (consultado el 6 de diciembre de 2026).** La página de [filtros de seguridad](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/configure-safety-filters) indica que en `gemini-3.5-flash` y los modelos posteriores el umbral por defecto es `OFF`, es decir, sin bloqueo automático de las respuestas. En otro apartado, la lista de umbrales de la API REST marca como valor por defecto `BLOCK_MEDIUM_AND_ABOVE` (bloquear desde gravedad media), sin decir a qué modelos se aplica.

> 🔎 **Investiga tú:** si usas un modelo anterior a `gemini-3.5-flash`, busca en su documentación qué umbral aplica por defecto, porque la página de filtros no lo aclara.

**Trampa típica.** Subir la temperatura no hace al modelo más inteligente ni más exacto, sino más variado.

> **Modelos vigentes (consultado el 4 de diciembre de 2026).** La [guía de generación de texto de la API de Gemini](https://aistudio.google.com/docs/text-generation) avisa de que los modelos Gemini 4 y Gemini 3.6 o posteriores **ignoran** los valores propios de `temperature`, `top_p` y `top_k` y devuelven un aviso de obsolescencia; pide quitarlos de las peticiones. El examen sigue preguntando qué controla cada parámetro, así que apréndelo; en un proyecto, comprueba si tu modelo los admite. Lo verás en el [laboratorio](laboratorio.md).

## Puntos clave para el examen

- Limitaciones: dependencia de los datos, fecha de corte, sesgo, equidad, alucinaciones y casos límite.
- Fecha de corte y alucinaciones: *grounding* o RAG. Estilo o tarea muy especializados: ajuste fino.
- El ajuste fino no mantiene al día datos que cambian.
- HITL para decisiones de alto riesgo, sanidad, finanzas y moderación; antes o después de publicar.
- Versiones con Model Registry, deriva con Model Monitoring, características con Feature Store, automatización con Pipelines.
- *Zero*, *one* y *few-shot*: ninguno, uno o varios ejemplos. De rol: personalidad. Encadenado: varios pasos.
- CoT razona por pasos; ReAct razona y actúa; *metaprompting* crea *prompts*.
- *Grounding*: datos propios, de terceros o del mundo.
- Temperatura y top-p controlan la aleatoriedad; la longitud de salida, el máximo de *tokens*.

## Referencias

- Google Cloud, [guía del examen](https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf).
- Google Cloud, [guía de estudio](https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf).
- Google Cloud, [*grounding*](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview), [parámetros](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/adjust-parameter-values) y [filtros de seguridad](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/multimodal/configure-safety-filters).
- Google, [generación de texto con la API de Gemini](https://aistudio.google.com/docs/text-generation).
- Google Cloud, [RAG Engine](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview) y [Model Monitoring](https://docs.cloud.google.com/vertex-ai/docs/model-monitoring/overview).
