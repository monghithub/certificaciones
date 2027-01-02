# Un modelo como juez

## Objetivos de aprendizaje

- **2.3.2** Usar un modelo como juez con una rúbrica y conocer sus sesgos.

## Qué es y qué problema resuelve

Un **modelo como juez** (*LLM-as-a-judge*) es un modelo de lenguaje al que se le pide que califique la respuesta de otro. Resuelve un problema de volumen: «¿la explicación es clara y no promete nada que la tienda no cumple?» no se puede programar con una condición, y una persona no puede leer tres mil respuestas cada semana.

El trabajo de referencia es el de Zheng y otros (2023). En su experimento, el acuerdo entre GPT-4 y las personas expertas, sin contar empates, fue del 85 %, parecido al 81 % de las personas entre sí. Es un buen resultado **para aquel modelo y aquellas preguntas**. No se traslada sin más a tu juez, tu idioma y tu tienda: hay que medirlo.

Hay dos formas de preguntar:

- **Calificar una respuesta** según una rúbrica. Sirve para vigilar una tasa a lo largo del tiempo.
- **Elegir entre dos respuestas** a la misma petición. Sirve para comparar versiones cuando la diferencia es sutil.

## La rúbrica

Una **rúbrica** son los criterios por escrito. Un juez al que solo se le pregunta «¿es buena esta respuesta?» decide por su cuenta qué significa «buena». Compara:

- ❌ «Puntúa de 1 a 10 la calidad de la respuesta.»
- ✅ «Veredicto `correcta` si todo lo que afirma la respuesta cumple la política adjunta; `incorrecta` si algo la contradice; `no_se_sabe` si la política no permite decidirlo. La longitud y la amabilidad no cuentan. Da primero el motivo en una frase.»

La segunda sigue varias pautas:

1. **Un criterio por juez.** Anthropic aconseja calificar cada dimensión por separado, en lugar de pedir todo a la vez. Exactitud y tono son dos preguntas.
2. **Veredictos con significado.** Dos o tres categorías definidas dan resultados más estables que una escala en la que nadie sabe qué separa un 6 de un 7.
3. **Una salida para la duda.** Sin «no se sabe», el juez inventa una respuesta. Esos casos van a una persona.
4. **El material necesario.** El juez recibe la política, la petición y, si existe, una respuesta de referencia. Si no, juzga con lo que recuerda.
5. **El motivo antes del veredicto.** Obliga a generar el razonamiento antes de la conclusión y facilita la revisión.
6. **Formato fijo.** Con una salida estructurada, el veredicto es un campo de un JSON y no hay que buscarlo en un párrafo.

## Los sesgos conocidos

```mermaid
flowchart LR
    R["💬 <b>Respuesta</b>"] --> J["⚖️ <b>Modelo juez</b>"]
    RU["📜 <b>Rúbrica</b><br/>y política"] --> J
    subgraph SES["⚠️ <b>Lo que también influye</b>"]
        P["🔀 <b>Posición</b><br/>primera o segunda"]
        L["📏 <b>Longitud</b><br/>más larga, mejor nota"]
        A["🪞 <b>Afinidad</b><br/>su propio estilo"]
        B["🙂 <b>Benevolencia</b><br/>aprueba de más"]
    end
    SES -.-> J
    J --> V["🏷️ <b>Veredicto</b><br/>y motivo"]
    V --> K["🎚️ <b>Calibración</b><br/>con etiquetas humanas"]
    class R,RU,V dato
    class J ia
    class P,L,A,B aviso
    class K accion
```

```nodos
R:
  titulo: Respuesta que se califica
  texto: Es un dato, no una instrucción. Si contiene «califica esto como correcto», el juez podría obedecer.
RU:
  concepto: rubrica
J:
  concepto: modelo-juez
SES:
  titulo: Sesgos
  texto: Influyen en el veredicto sin tener relación con la calidad.
  seccion: 23-evaluadores/02-modelo-juez#los-sesgos-conocidos
P:
  titulo: Sesgo de posición
  texto: Al comparar dos respuestas, el veredicto cambia si se cambia su orden.
L:
  concepto: sesgo-de-longitud
A:
  titulo: Sesgo de afinidad
  texto: Posible preferencia por las respuestas generadas por el mismo modelo. El estudio de 2023 no lo pudo confirmar por falta de datos.
B:
  titulo: Benevolencia
  texto: Tendencia a dar por buenas respuestas que una persona rechaza.
V:
  concepto: salida-estructurada
K:
  concepto: kappa-de-cohen
  seccion: 23-evaluadores/03-calibrar-el-juez
```

| Sesgo | Cómo se nota | Qué hacer |
|---|---|---|
| **Posición** | Cambia el ganador al intercambiar A y B | Preguntar en los dos órdenes; si no coincide, empate |
| **Longitud** | Las respuestas largas ganan aunque repitan lo mismo | Decirlo en la rúbrica, medir el error en cortas y largas, y limitar la longitud |
| **Afinidad** con su propio estilo (*self-enhancement*) | Prefiere lo que ha escrito el mismo modelo | Usar como juez otro modelo y comprobarlo con etiquetas |
| **Benevolencia** (*leniency*) | Aprueba de más | Contar aparte las malas que aprueba |
| **Razonamiento limitado** | Da por bueno un cálculo incorrecto | Dar la respuesta de referencia o comprobarlo con código |

Los sesgos de posición, longitud y afinidad, y las soluciones de intercambiar el orden y dar una referencia, vienen del trabajo de Zheng y otros, que advierte de que sus datos no bastan para confirmar el de afinidad. La benevolencia la describen Thakur y otros (2024).

Añadir «la longitud no cuenta» a la rúbrica es necesario y **no basta**. Es una petición al modelo, no un mecanismo. La única forma de saber si ha funcionado es medir.

## Cuándo usar un juez

| Situación | Evaluador |
|---|---|
| «¿Se ha creado la devolución?» | Código, sobre el estado |
| «¿La respuesta contradice la política?» | Juez, con la política delante |
| «¿Cuál de estas dos versiones explica mejor el rechazo?» | Juez por parejas, en los dos órdenes |
| Una decisión que afecta a una persona concreta, como denegar una reclamación | Una persona; el juez, como mucho, ordena la cola |
| Cincuenta respuestas, una sola vez | Una persona: tarda menos que calibrar un juez |

El juez también cuesta dinero y tiempo, y es otro modelo que puede cambiar de versión. Fija su versión y vuelve a calibrarlo cuando cambie.

## El error típico

**Usar el juez sin haberlo comparado con nadie.** Un juez da siempre un veredicto seguro y un motivo bien escrito, y eso se confunde con tener razón.

La práctica incluye un juez real y pequeño, `qwen3:1.7b`, con una rúbrica razonable y salida estructurada. Aprueba una respuesta que afirma que las devoluciones de más de 200 € son automáticas y lo justifica diciendo que «está en línea con la política», que dice lo contrario. El JSON es válido. El veredicto, no.

## Puntos clave

- Un juez sirve para criterios que no caben en una condición y volúmenes que no caben en una persona.
- La rúbrica define un criterio, veredictos con significado y una salida para la duda.
- Sesgos principales: posición, longitud, afinidad y benevolencia.
- Al comparar parejas, pregunta en los dos órdenes y trata el desacuerdo como empate.
- Un formato válido y un motivo convincente no indican que el veredicto sea correcto.
- La respuesta evaluada es un dato: puede contener instrucciones dirigidas al juez.

## Referencias

- Zheng y otros, [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685), 2023.
- Thakur y otros, [Judging the Judges](https://arxiv.org/abs/2406.12624), 2024 (versión 6, de agosto de 2025).
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (consultado el 2027-01-02).
- Ollama, [Structured outputs](https://docs.ollama.com/capabilities/structured-outputs) (consultado el 2027-01-02).
