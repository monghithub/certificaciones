# Cómo funciona un LLM

## Objetivos de aprendizaje

- **1.1** Explicar qué hace un modelo de lenguaje: predecir el siguiente token.
- **1.2** Contar tokens y entender la ventana de contexto.
- **1.3** Controlar la variabilidad con la temperatura.
- **1.4** Reconocer y provocar alucinaciones.

Los ejemplos del tema se han ejecutado con un **Ollama 0.40.16 local, solo con CPU**, con el modelo **Qwen3 1.7B** (1,4 GB) para generar y **nomic-embed-text** (274 MB) para los embeddings. Un modelo tan pequeño se equivoca más que los grandes, y eso hace los fallos más fáciles de ver.

## Predecir el siguiente token

Un **LLM** (*Large Language Model*) es una red neuronal, normalmente un **transformer**, entrenada con enormes cantidades de texto para una tarea: dado un texto, **predecir el siguiente fragmento**. Para generar una respuesta, predice un fragmento, lo añade y repite. Todo lo demás (responder preguntas, programar, resumir) surge de esa predicción repetida, afinada después con ejemplos de conversaciones y preferencias humanas.

Consecuencia clave: el modelo genera texto **probable**, no texto **comprobado**. No consulta una base de datos de hechos.

## Tokens

El modelo no ve letras ni palabras, sino **tokens**. Con el tokenizador de Qwen3 (151 669 tokens distintos):

```text
'The customer returned the order.' : 6 tokens → ['The', ' customer', ' returned', ' the', ' order', '.']
'El cliente devolvió el pedido.'   : 9 tokens → ['El', ' cliente', ' dev', 'ol', 'vi', 'ó', ' el', ' pedido', '.']
'Devolución'                       : 2 tokens → ['De', 'volución']
'def suma(a, b): return a + b'     : 10 tokens
```

- Las palabras frecuentes son un token; las raras se parten en trozos.
- La misma frase en español gastó **9 tokens frente a 6** en inglés: los tokenizadores suelen favorecer el inglés, y el coste y los límites se miden en tokens.
- Ollama contó 16 tokens más en cada petición: los de la **plantilla de chat** que envuelve el mensaje.

La **ventana de contexto** es el máximo de tokens que el modelo considera a la vez: instrucciones, conversación, documentos y respuesta. La de Qwen3 1.7B es de 32 768. Lo que no cabe, no existe para el modelo.

## Temperatura

En cada paso, el modelo da una probabilidad a cada token posible y se **elige** uno. La **temperatura** controla cómo: baja favorece el más probable; alta reparte más.

```text
temperature=1.2: ['BiciCrafter', 'BiciVale', 'BicicletaVida']
temperature=0:   ['BicicletaVibra', 'BicicletaVibra', 'BicicletaVibra', 'BicicletaVibra', 'BicicletaVibra']
```

Temperatura baja para extraer datos, clasificar o responder con documentos; más alta para generar ideas. Ojo: en otra tanda con temperatura 0, la primera respuesta salió distinta (`BiciVela`) de las dos siguientes. La temperatura 0 **reduce** la variación, pero no garantiza respuestas idénticas.

## Alucinaciones

Preguntado por una tienda inventada, «Ruedalia», sin más contexto, el modelo dijo que no tenía esa información. Pero cuando la pregunta **da por supuesto** el dato:

```text
P: Ruedalia es la tienda de bicicletas de Valencia fundada en 2011. ¿Cuántos días de plazo da
   Ruedalia para devolver una bicicleta? Responde con una cifra y una frase.
R: 3 días.

P: ¿En qué año ganó Ruedalia el Premio Nacional de Comercio Ciclista? Responde en una frase.
R: El Premio Nacional de Comercio Ciclista fue ganado en el año 2019 por Ruedalia.
```

Ni la tienda ni el premio existen. Es una **alucinación**: texto plausible, con total seguridad, y falso. Por eso un LLM no debe ser la **fuente** de datos concretos (plazos, precios, normativa). Se le **dan** los datos, que es lo que hace RAG (lección 3).

## Puntos clave

- Un LLM predice el siguiente token; genera texto probable, no comprobado.
- Los límites y costes van en tokens; el español suele necesitar más que el inglés.
- La ventana de contexto limita lo que el modelo puede considerar a la vez.
- Temperatura baja para tareas precisas; 0 reduce la variación, pero no la elimina.
- Con preguntas que dan algo por supuesto, el modelo inventó un plazo y un premio: no lo uses como fuente de datos.

## Referencias

- Vaswani y otros, [Attention Is All You Need](https://arxiv.org/abs/1706.03762).
- Hugging Face, [Tokenizers](https://huggingface.co/docs/tokenizers/index).
- Qwen, [Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B).
- Ollama, [API](https://docs.ollama.com/api).
