# Trampas habituales del módulo 01

Una por objetivo oficial. Cada una dice qué confunde y qué elegir en su lugar.

## Tarea 1.1: IA responsable

- **1.1.1 Equidad con un buen acierto global.** Un modelo puede acertar el 95 % y tratar peor a un grupo. Si el escenario compara grupos con el mismo perfil, el principio es la **equidad**, aunque la precisión media sea alta: hay que medir el resultado por grupo.
- **1.1.2 Fiabilidad y seguridad frente a privacidad y seguridad.** Las dos dicen «seguridad». La primera trata de que el sistema **funcione sin causar daño** (casos raros, manipulación); la segunda, de **proteger los datos**. Si nadie ve datos ajenos, no es privacidad.
- **1.1.3 Privacidad con un fallo de funcionamiento.** Si el asistente da una respuesta equivocada pero no revela datos de nadie, el principio es la **fiabilidad**, no la privacidad. La privacidad aparece cuando se exponen datos personales o de la empresa.
- **1.1.4 Inclusión frente a equidad.** Si un grupo **no puede usar** el sistema (acento, discapacidad, idioma), es **inclusión**. Si puede usarlo pero recibe **peores resultados** que otro grupo comparable, es **equidad**.
- **1.1.5 Transparencia frente a responsabilidad.** «Nadie sabe **por qué** decidió así» es **transparencia**. «Nadie sabe **quién** responde ni puede pararlo» es **responsabilidad**.
- **1.1.6 La IA como responsable.** La responsabilidad nunca recae en el modelo: recae en las personas y la organización que lo diseñan y despliegan. Si una opción dice que «el modelo asume la responsabilidad», descártala.

## Tarea 1.2: modelos

- **1.2.1 El modelo busca la respuesta en una base de datos.** No: predice el *token* más probable. Por eso puede alucinar. Para que se base en datos reales se usa la **fundamentación** (dar los documentos en el *prompt*), no se le pide que «consulte su base».
- **1.2.2 El modelo más grande para todo.** Si el escenario pide rapidez y bajo coste con mucho volumen, conviene un **modelo pequeño**. Si pide buscar por significado, un modelo de ***embeddings***, no uno de chat. Para una foto en la pregunta hace falta un modelo **multimodal**.
- **1.2.3 Batch para un chat.** Batch es asíncrono (objetivo de 24 horas): no sirve para responder a un usuario. Para un chat, **Global Standard** (o **Provisioned** si el tráfico es alto y previsible). Y Developer no es «el barato para producción»: solo sirve para **evaluar modelos ajustados**.
- **1.2.3 Data Zone y Global son lo mismo.** Global puede procesar en cualquier región; **Data Zone** procesa dentro de la zona (por ejemplo, la UE). Si los datos no deben salir de Europa, Data Zone.
- **1.2.3 Subir temperatura y top_p a la vez.** Microsoft recomienda cambiar **solo uno** de los dos.

## Tarea 1.3: cargas de trabajo

- **1.3.1 Generativa cuando hay que actuar.** Si el sistema tiene que **hacer** algo (consultar un calendario, crear un pedido), es **IA con agentes**; un modelo generativo solo responde.
- **1.3.2 Entidades frente a palabras clave.** La detección de entidades **clasifica** (Sevilla → lugar, 3 de mayo → fecha). La extracción de palabras clave saca **temas** sin clasificarlos. Y el resumen **extractivo** copia frases; el **abstractivo** las redacta nuevas.
- **1.3.2 Azure Language para todo en un proyecto nuevo.** Las frases clave, el sentimiento y el resumen son funciones **heredadas**. Para trabajo nuevo, un **modelo generativo** con instrucciones; Language sigue recomendado para PII, idioma, entidades y salud.
- **1.3.3 Reconocimiento frente a síntesis.** Reconocimiento: voz → texto. Síntesis: texto → voz (con SSML para el tono). Y una voz personalizada no se activa sin más: es de **acceso limitado**.
- **1.3.4 Clasificar es detectar.** Clasificar da **una etiqueta** a la imagen; detectar dice **qué objetos hay y dónde**. Para contar o localizar, detección.
- **1.3.4 DALL-E 3 o Image Analysis 4.0 en un proyecto nuevo.** `dall-e-3` está retirado (usa **GPT-image**) e *Image Analysis 4.0* está obsoleto (usa un **modelo multimodal** o **Content Understanding**).
- **1.3.5 Procesar todo sin revisión o revisarlo todo.** La **puntuación de confianza** permite revisar solo lo dudoso. Sin umbral, o se cuelan errores o se revisa todo a mano.
