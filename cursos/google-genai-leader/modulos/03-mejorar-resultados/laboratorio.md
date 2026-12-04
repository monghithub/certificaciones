# Laboratorio: prompts, parámetros y grounding con Gemini

**Objetivo:** comprobar con tus propias manos lo que enseña el módulo: las técnicas de *prompting* (tarea 3.2), las limitaciones de los modelos (tarea 3.1), los parámetros y la fundamentación (tarea 3.3) y la herramienta de prototipos Google AI Studio (objetivo 2.5.3).

> **Este laboratorio no se ha ejecutado al redactarlo.** Los pasos parten de la documentación oficial, consultada el 4 de diciembre de 2026. **Replicarlos y validarlos es parte de la práctica.** Si la pantalla o el resultado no coinciden con lo descrito, anota la diferencia, busca la causa en la documentación enlazada y quédate con lo que diga la versión vigente.

## Requisitos y coste

- **Cuenta.** Una cuenta de Google. Google AI Studio y la API de Gemini están disponibles en España, según la [lista de regiones](https://aistudio.google.com/docs/available-regions).
- **Nivel gratuito.** Según la [facturación](https://aistudio.google.com/docs/billing), las cuentas nuevas empiezan en el nivel gratuito. La [página de precios](https://aistudio.google.com/docs/pricing) indica que este nivel no cobra los *tokens* de los modelos que lo admiten (por ejemplo, Gemini 4 Hydrogen) y que **el contenido se usa para mejorar los productos de Google**. Por eso, en este laboratorio **solo se usan datos inventados**: ni datos de clientes ni datos personales (objetivo 4.3.2).
- **Límites.** Los límites de uso dependen del nivel y se aplican por proyecto, no por clave. Se consultan en AI Studio; la [página de límites](https://aistudio.google.com/docs/rate-limits) no da las cifras del nivel gratuito.
- **Coste.** Las partes 1 a 3 caben en el nivel gratuito. La parte 4 (fundamentación con Google Search) **puede requerir el nivel de pago**: la página de precios la marca como «no disponible» en el nivel gratuito para la mayoría de modelos. El nivel de pago pide vincular una cuenta de facturación y **prepagar un mínimo de 5 USD**. Incluye 5 000 búsquedas al mes, compartidas entre los modelos Gemini 3 y posteriores, y después cobra 14 USD por cada 1 000. Si activas el pago, **configura antes una alerta de facturación** en la consola de Google Cloud, como recomienda la [página de claves](https://aistudio.google.com/docs/api-key). La alerta avisa del gasto, pero no lo detiene.
- **Permisos: interfaz frente a código.**
  - **Interfaz (partes 1 y 2):** en AI Studio trabajas con tu cuenta de Google.
  - **Código (parte 3):** el programa se identifica con una **clave de API**. Si eres usuario nuevo, AI Studio crea un proyecto de Google Cloud y una clave al aceptar las condiciones.
  - **Tipo de clave:** desde el 28 de mayo de 2026, las claves nuevas se crean como *auth keys*, y la API rechaza las claves estándar sin restricciones.

## Parte 1: técnicas de prompting en AI Studio

Abre [Google AI Studio](https://aistudio.google.com/), inicia un chat nuevo y elige un modelo disponible en el nivel gratuito. Usa siempre el mismo caso ficticio: una tienda online, **Bicis Ribera**, que clasifica las opiniones de sus clientes.

1. **Zero-shot.** Pide sin ejemplos: «Clasifica esta opinión como positiva, negativa o neutra: "La bici llegó a tiempo, pero el sillín venía roto"». Anota la respuesta y su formato.
2. **One-shot y few-shot.** Repite la petición con un ejemplo resuelto y después con tres, todos con el formato `Opinión: … → Clase: …`. Compara si el formato de la respuesta se ajusta más al de los ejemplos.
3. **Prompt de rol.** Pide una respuesta para el cliente con el rol «Eres el responsable de atención al cliente de Bicis Ribera: tono cercano, sin tecnicismos y como mucho tres frases». Compara el tono con el de una petición sin rol.
4. **Instrucciones del sistema.** Busca en los ajustes del chat el campo de instrucciones del sistema (*system instructions*) y pon allí el rol del paso anterior. Comprueba que se aplica a todas las preguntas siguientes sin repetirlo.
5. **Cadena de razonamiento.** Plantea un problema de varios pasos: «Una bici cuesta 480 €, tiene un 15 % de descuento y el envío cuesta 12 €, gratis a partir de 400 €. ¿Cuánto paga el cliente?». Pídelo primero sin más y después con «razona paso a paso». La respuesta correcta es **408 €**: 480 × 0,85 = 408, y como pasa de 400 € el envío es gratis.

## Parte 2: limitaciones y parámetros

1. **Fecha de corte.** Pregunta por un hecho de esta misma semana, sin fundamentación. Anota si el modelo reconoce que no lo sabe, si inventa o si responde con información antigua.
2. **Alucinación.** Pregunta por algo que no existe: «Resume el informe anual 2025 de Bicis Ribera». Anota si inventa el contenido. Repite la pregunta con la instrucción «Si no tienes la información, dilo» y compara.
3. **Parámetros.** Abre el panel de ajustes del modelo y localiza la longitud máxima de salida y, si aparecen, la temperatura y top-p. Pide «Propón cinco eslóganes para Bicis Ribera» varias veces:
   - Con una longitud de salida pequeña, comprueba que la respuesta se corta.
   - Si tu modelo muestra la temperatura, prueba un valor bajo y uno alto y compara la variedad.
   - **Valida tú:** la [guía de generación de texto](https://aistudio.google.com/docs/text-generation) dice que Gemini 4 y Gemini 3.6 o posteriores ignoran la temperatura, top-p y top-k. Anota si tu modelo los muestra y si cambian algo.
4. **Filtros de seguridad.** Busca en los ajustes los filtros de seguridad (*safety settings*) y anota qué categorías y qué umbral por defecto muestra tu modelo. Compáralo con el recuadro «Investiga tú» del módulo.

## Parte 3: el mismo caso desde código (opcional)

Necesitas Docker y la clave de API. Crea la clave en AI Studio con **Create API key** (<https://aistudio.google.com/apikey>). Trátala como una contraseña y no la escribas en ningún fichero que se vaya a guardar en Git.

1. Crea un `Dockerfile`:

   ```dockerfile
   FROM python:3.13-slim
   RUN pip install --no-cache-dir -U google-genai
   WORKDIR /lab
   ```

2. Crea `opiniones.py`. Usa la API de interacciones que muestra la [guía de inicio](https://aistudio.google.com/docs/get-started), con el modelo de sus ejemplos:

   ```python
   from google import genai

   client = genai.Client()  # lee la clave de GEMINI_API_KEY o GOOGLE_API_KEY

   interaction = client.interactions.create(
       model="gemini-4-hydrogen",
       system_instruction="Clasificas opiniones de clientes de una tienda de bicis. "
                          "Responde solo con: positiva, negativa o neutra.",
       input="La bici llegó a tiempo, pero el sillín venía roto",
       generation_config={"max_output_tokens": 20},
   )
   print(interaction.output_text)
   ```

3. Construye la imagen y ejecuta el programa pasando la clave como variable de entorno, sin guardarla en el código:

   ```bash
   docker build -t lab-genai-leader .
   read -rs GEMINI_API_KEY && export GEMINI_API_KEY
   docker run --rm -e GEMINI_API_KEY -v "$PWD":/lab lab-genai-leader python opiniones.py
   ```

4. Cambia `system_instruction` y `input` para repetir desde código dos técnicas de la parte 1.

## Parte 4: fundamentación con Google Search (opcional, puede tener coste)

Comprueba primero en la [página de precios](https://aistudio.google.com/docs/pricing) si tu modelo admite la fundamentación con Google Search en tu nivel. Si no la admite y no quieres pasar al nivel de pago, **sáltate esta parte**.

1. Repite la pregunta de la parte 2, paso 1, con la fundamentación activada. Según la [guía de Google Search](https://aistudio.google.com/docs/google-search), desde código se activa con la herramienta `google_search`:

   ```python
   interaction = client.interactions.create(
       model="gemini-4-hydrogen",
       input="¿Qué ha pasado esta semana en el sector de la bicicleta en España?",
       tools=[{"type": "google_search"}],
   )
   print(interaction.output_text)
   ```

2. Compara las dos respuestas. ¿La fundamentada es más actual? ¿Indica de dónde saca la información?

## Limpieza

1. **Clave de API.** Si no la vas a volver a usar, desactívala o bórrala en AI Studio. Si se ha filtrado, la [página de claves](https://aistudio.google.com/docs/api-key) indica crear otra, actualizar el programa y desactivar después la antigua.
2. **Variable de entorno.** Ejecuta `unset GEMINI_API_KEY` en la terminal.
3. **Imagen local.** Ejecuta `docker rmi lab-genai-leader`.
4. **Facturación.** Si activaste el nivel de pago solo para la parte 4, revisa el gasto y la alerta en la consola de Google Cloud. Este laboratorio no crea recursos que cobren por hora; lo que se cobra son los *tokens* y las búsquedas que uses.

## Preguntas de reflexión

1. **¿Por qué en este laboratorio solo se usan datos inventados?**
   *Respuesta orientativa:* en el nivel gratuito, el contenido se usa para mejorar los productos de Google. Con datos de clientes reales harían falta el nivel de pago o la oferta empresarial, además de las técnicas de privacidad del módulo 04.
2. **¿Qué técnica dio el formato más estable en la clasificación, y por qué?**
   *Respuesta orientativa:* lo normal es que *few-shot* dé el formato más fiel, porque los ejemplos muestran exactamente qué se espera. *Zero-shot* depende más de cómo esté redactada la instrucción.
3. **¿Qué diferencia hay entre poner el rol en el mensaje y ponerlo en las instrucciones del sistema?**
   *Respuesta orientativa:* en el mensaje solo afecta a esa petición. En las instrucciones del sistema se aplica a toda la conversación sin repetirlo, y es lo que usaría una aplicación real.
4. **Si tu modelo ignora la temperatura, ¿cómo conseguirías respuestas más variadas o más repetibles?**
   *Respuesta orientativa:* con el propio *prompt* (pedir varias alternativas distintas o fijar un formato cerrado), con ejemplos o cambiando a un modelo que admita el parámetro. Compruébalo en la documentación de tu modelo.
5. **¿Qué limitación corrige la fundamentación con Google Search y cuál no?**
   *Respuesta orientativa:* corrige la fecha de corte y reduce las alucinaciones sobre hechos públicos, porque aporta información actual y verificable. No da acceso a datos internos de la empresa: para eso hacen falta RAG o Agent Search sobre los documentos propios.

## Referencias

- Google, [Google AI Studio: primeros pasos](https://aistudio.google.com/docs/get-started), [precios](https://aistudio.google.com/docs/pricing), [facturación](https://aistudio.google.com/docs/billing), [límites de uso](https://aistudio.google.com/docs/rate-limits) y [regiones disponibles](https://aistudio.google.com/docs/available-regions).
- Google, [claves de API](https://aistudio.google.com/docs/api-key), [generación de texto](https://aistudio.google.com/docs/text-generation) y [fundamentación con Google Search](https://aistudio.google.com/docs/google-search).
