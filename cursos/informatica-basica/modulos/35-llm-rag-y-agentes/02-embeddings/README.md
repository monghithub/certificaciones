# Embeddings y búsqueda semántica

## Objetivos de aprendizaje

- **2.1** Explicar qué es un embedding.
- **2.2** Comparar textos con la similitud del coseno.
- **2.3** Construir una búsqueda semántica y conocer sus límites.

## Texto como vector

Un **embedding** es un vector de números que representa el **significado** de un texto. Un modelo de embeddings está entrenado para que textos de significado parecido den vectores **cercanos**. Con `nomic-embed-text`, cada texto se convirtió en un vector de **768 dimensiones**:

```python
r = httpx.post(f"{OLLAMA}/api/embed", json={"model": "nomic-embed-text", "input": textos}).json()
r["embeddings"]   # una lista de 768 números por texto
```

## Similitud del coseno

Para comparar dos vectores se usa la **similitud del coseno**: 1 si apuntan en la misma dirección, cercana a 0 si no tienen relación.

```python
def coseno(a, b):
    return sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))
```

## Búsqueda semántica

Cinco fragmentos de la política de una tienda (devoluciones, envíos, garantía, taller y horario) se convierten en vectores **una vez**. Para cada pregunta, se calcula su vector y se ordenan los fragmentos por similitud:

```text
«¿Cuántos días tengo para devolver una bici?»   → [1] devoluciones 0.685, [3] garantía 0.636
«¿Cuánto cuesta enviar a Mallorca?»              → [2] envíos 0.659, [3] garantía 0.592
```

La pregunta dice «devolver una bici» y el fragmento «devolver un producto»; la otra dice «Mallorca» y el fragmento «Baleares». No comparten palabras clave, pero la búsqueda por **significado** los encuentra. Eso es lo que la diferencia de una búsqueda por palabras.

`nomic-embed-text` espera un **prefijo** según el uso: `search_document:` para los documentos y `search_query:` para las preguntas. Cada modelo tiene sus convenciones: consulta su ficha.

## Límites

La búsqueda semántica falla de formas poco evidentes:

```text
«¿Abrís los domingos?»
→ [1] devoluciones 0.604, [2] envíos 0.584, [3] garantía 0.532, [5] horario 0.531, [4] taller 0.505
```

El fragmento del **horario**, el único que responde, quedó **cuarto**. La pregunta no menciona «horario» ni «abrir de lunes a sábado». Reformulada como «¿Qué horario tiene la tienda de Valencia? ¿Abre los domingos?», el horario pasó a ser el **primero** (0.737). Las puntuaciones además están muy juntas (0,50 a 0,60): no hay un umbral claro entre relevante e irrelevante.

Mejoras habituales:

- **Búsqueda híbrida**: combinar embeddings con búsqueda por palabras (BM25).
- **Reordenar** (*reranking*) los candidatos con un modelo más preciso.
- **Reescribir la pregunta** con el LLM antes de buscar.
- **Fragmentar** bien los documentos (*chunking*): trozos con sentido completo, ni muy largos ni muy cortos.

Para muchos documentos, los vectores se guardan en una **base de datos vectorial** o en PostgreSQL con la extensión pgvector, que buscan los vecinos más cercanos sin compararlos todos.

## Puntos clave

- Un embedding representa el significado de un texto como un vector (768 dimensiones con nomic-embed-text).
- La similitud del coseno mide lo cercanos que son dos significados.
- La búsqueda semántica encuentra «Baleares» al preguntar por «Mallorca», sin palabras en común.
- Falla en silencio: el horario quedó cuarto para «¿Abrís los domingos?». Híbrida, reordenación y reformulación ayudan.
- Respeta las convenciones del modelo de embeddings, como los prefijos.

## Referencias

- Ollama, [Embeddings](https://docs.ollama.com/capabilities/embeddings).
- Nomic, [nomic-embed-text-v1.5](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5).
