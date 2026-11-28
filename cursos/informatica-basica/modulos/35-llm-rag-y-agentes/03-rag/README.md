# RAG

## Objetivos de aprendizaje

- **3.1** Describir las fases de un sistema RAG.
- **3.2** Escribir un prompt que obligue a responder con el contexto y a citar fuentes.
- **3.3** Diagnosticar si un fallo viene de la recuperación o de la generación.

## Recuperar y luego generar

**RAG** (*Retrieval-Augmented Generation*) combina las dos lecciones anteriores: en lugar de fiarse de la memoria del modelo, se le **dan** los documentos relevantes.

1. **Indexar**, una vez: fragmentar los documentos y guardar sus embeddings.
2. **Recuperar**, por pregunta: los `k` fragmentos más cercanos.
3. **Generar**: el LLM responde con esos fragmentos en el prompt.

```mermaid
flowchart LR
    subgraph IDX["<b>1. Indexar</b><br/>una vez"]
        DOC["<b>Documentos</b>"] --> FR["<b>Fragmentos</b>"] --> EMB[("<b>Índice de embeddings</b>")]
    end
    subgraph POR["<b>Por cada pregunta</b>"]
        PREG["<b>Pregunta</b>"] --> REC["<b>2. Recuperar</b><br/>los k más cercanos"]
        REC --> GEN["<b>3. Generar</b><br/>LLM con los fragmentos"]
        GEN --> RESP["<b>Respuesta</b><br/>con su fuente"]
    end
    EMB --> REC
    class DOC,FR dato
    class EMB dato
    class PREG actor
    class REC,GEN proceso
    class RESP idea
    class REC foco
```

```nodos
IDX:
  titulo: Indexar
  texto: Se hace una vez, y de nuevo cuando cambian los documentos.
DOC:
  titulo: Documentos
  texto: La base propia que el modelo no conoce de memoria.
FR:
  concepto: fragmentacion
EMB:
  concepto: embeber-referenciar
POR:
  concepto: rag
PREG:
  titulo: Pregunta
  texto: Se convierte en embedding con el mismo modelo que los fragmentos.
REC:
  concepto: busqueda-semantica
GEN:
  concepto: llm
RESP:
  titulo: Respuesta
  texto: Puede fallar la recuperación (el fragmento correcto no llega al modelo) o la generación (llega, pero el modelo no lo usa bien). Por eso un RAG se evalúa por partes.
  seccion: 35-llm-rag-y-agentes/03-rag#diagnosticar-los-fallos
```

Un asistente que consulta una base de documentos propia (como Qwen con su base de documentos en titan) es exactamente esto.

## El prompt

```python
mensajes = [
    {"role": "system", "content": "Responde solo con la información del contexto y cita la fuente "
                                  "entre corchetes. Si el contexto no contiene la respuesta, di exactamente: No lo sé."},
    {"role": "user", "content": f"Contexto:\n{contexto}\n\nPregunta: {pregunta}"},
]
```

Resultados con k=2 y temperatura 0:

```text
P: ¿Cuántos días tengo para devolver una bici?   R: Tienes 30 días naturales para devolver una bici. Fuente: [1]
P: ¿Cuánto cuesta enviar a Mallorca?             R: El costo de envío para Mallorca es de 9 euros. Fuente: [2]
P: ¿Aceptáis pago con criptomonedas?             R: No lo sé.
```

Frente a la lección 1, donde el modelo inventó «3 días», ahora responde **30 días** con la fuente, deduce que Mallorca está en Baleares y, cuando la información no existe, dice que no lo sabe en vez de inventar. **Citar** permite comprobar la respuesta; el «no lo sé» explícito evita rellenar huecos.

## Diagnosticar los fallos

```text
P: ¿Abrís los domingos?   (k=2)  →  recupera devoluciones y envíos  →  R: No lo sé.
P: ¿Abrís los domingos?   (k=5)  →  el horario está en el contexto  →  R: No lo sé.
P: ¿Qué horario tiene la tienda de Valencia? ¿Abre los domingos?
                                 →  recupera el horario primero      →  R: … abre de lunes a sábado de 10:00 a 20:00. No abre los domingos. Fuente: [5]
```

Dos fallos distintos en la misma pregunta:

- **Recuperación**: con k=2, el fragmento correcto no llegó al modelo. Ningún prompt lo arregla.
- **Generación**: con k=5 sí llegó, entre otros cuatro, y el modelo pequeño no dedujo que «lunes a sábado» excluye el domingo. Con el horario en primer lugar y una pregunta más explícita, sí.

Por eso un RAG se evalúa **por partes**: ¿se recuperó el fragmento correcto? (y en qué posición) y, dado el fragmento, ¿la respuesta es correcta y fiel? Conviene un **conjunto de preguntas de prueba** con sus respuestas esperadas, y repetirlo al cambiar el modelo, el fragmentado o el prompt.

## Más contexto no siempre es mejor

Aumentar `k` mete más fragmentos irrelevantes, que **distraen** al modelo, consumen ventana de contexto y aumentan la latencia y el coste. Es mejor recuperar bien pocos fragmentos que muchos regulares.

## Puntos clave

- RAG: indexar, recuperar y generar con los fragmentos en el prompt.
- Pide responder solo con el contexto, citar y decir «no lo sé»: de inventar «3 días» a «30 días [1]».
- Un fallo puede venir de la recuperación o de la generación; evalúa las dos partes por separado.
- Más fragmentos no es mejor: distraen y cuestan.

## Referencias

- Lewis y otros, [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401).
- Ollama, [API](https://docs.ollama.com/api).
