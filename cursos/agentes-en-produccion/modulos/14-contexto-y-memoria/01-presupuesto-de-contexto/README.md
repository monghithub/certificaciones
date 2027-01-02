# El presupuesto de contexto

## Objetivos de aprendizaje

- **1.4.1** Repartir el presupuesto de contexto entre instrucciones, historial, herramientas y datos.

## Un espacio limitado que comparten todos

La **ventana de contexto** (*context window*) es la cantidad máxima de tokens que un modelo puede tener en cuenta en una llamada. Ahí entra todo: instrucciones, definiciones de herramientas, conversación, datos consultados y la respuesta que va a generar. Lo que no está en la ventana no existe para el modelo.

Su tamaño depende del modelo y también de cómo se sirve. Ollama, por ejemplo, elige un valor por defecto según la memoria de la tarjeta gráfica: unos 4000 tokens (4k) con menos de 24 GiB, según su documentación, que aconseja al menos 64 000 para agentes. Un modelo que admite mucho más puede estar trabajando con una ventana pequeña sin que nadie lo haya decidido. Compruébalo en tu instalación (`ollama ps` muestra el contexto asignado).

## Caber no es suficiente

Podría pensarse que basta con una ventana enorme. Hay dos motivos para no llenarla.

**El coste**: el contexto se envía en cada vuelta, como se vio en el [módulo 11](/c/agentes-en-produccion/modulo/11-cuando-usar-un-agente/02-cuando-compensa).

**La atención**: los modelos no aprovechan igual todo lo que reciben. El estudio *Lost in the Middle* (2023) midió tareas de preguntas sobre varios documentos y de búsqueda de claves, y encontró que el rendimiento solía ser mayor cuando la información relevante estaba al principio o al final, y empeoraba de forma apreciable cuando estaba en medio de un contexto largo. Es un trabajo de 2023 con modelos de entonces; la magnitud en uno actual hay que medirla. Anthropic describe una tendencia relacionada, la degradación del contexto (*context rot*): al crecer el número de tokens baja la capacidad de recordar con precisión, en mayor o menor grado según el modelo.

La consecuencia de diseño es la misma: el objetivo no es aprovechar la ventana, sino **encontrar el conjunto más pequeño de información útil**.

## Las partidas del presupuesto

Un **presupuesto de contexto** asigna un máximo a cada parte. Ejemplo para Nara con una ventana de 8000 tokens:

| Partida | Tokens | Qué ocurre si se pasa |
|---|---|---|
| Respuesta (reserva) | 1000 | La contestación se corta |
| Instrucciones | 600 | Se acortan en el diseño, no al vuelo |
| Definiciones de herramientas | 900 | Se ofrecen menos herramientas |
| Datos consultados | 2500 | Se filtran o paginan en la herramienta |
| Historial | 2500 | Se reduce (lección 2) |
| Margen | 500 | Absorbe el error al contar tokens |
| **Total** | **8000** | |

Las tres primeras son **fijas**: se conocen antes de empezar. Los datos y el historial son **variables** y compiten por lo que queda. Si cada turno de conversación ocupa unos 180 tokens, en 2500 caben 13 turnos completos (13 × 180 = 2340). A partir del decimocuarto hay que reducir, y conviene haber decidido cómo.

```mermaid
flowchart LR
    subgraph V["🪟 <b>Ventana</b>: 8000 tokens"]
        subgraph FI["📌 <b>Fijo</b>"]
            I["📋 <b>Instrucciones</b><br/>600"]
            T["🔧 <b>Herramientas</b><br/>900"]
            O["✍️ <b>Respuesta</b><br/>1000, reservados"]
        end
        subgraph VA["🌊 <b>Variable</b>"]
            H["💬 <b>Historial</b><br/>2500"]
            D["📦 <b>Datos</b><br/>2500"]
        end
        G["🧯 <b>Margen</b><br/>500"]
    end
    V --> M["✨ <b>Modelo</b>"]
    class I,T,O,H,D dato
    class G aviso
    class V,FI,VA ia
    class M gen
```

```nodos
V:
  concepto: ventana-de-contexto
FI:
  titulo: Partidas fijas
  texto: Se conocen antes de empezar. Crecen al añadir reglas o herramientas, así que conviene vigilarlas en cada cambio.
I:
  titulo: Instrucciones
  texto: Quién es Nara, qué hace y qué no. Se pagan en todas las llamadas.
T:
  titulo: Definiciones de herramientas
  texto: Nombre, descripción y esquema de cada herramienta ofrecida, se use o no.
  seccion: 13-herramientas/01-el-contrato#cuántas-herramientas-y-de-qué-tamaño
O:
  titulo: Reserva para la respuesta
  texto: Si la entrada ocupa toda la ventana, no queda sitio para contestar.
VA:
  titulo: Partidas variables
  texto: Crecen durante la conversación y compiten entre sí.
H:
  titulo: Historial
  texto: Mensajes anteriores. Cuando supera su partida, se reduce con una de las técnicas de la lección 2.
  seccion: 14-contexto-y-memoria/02-reducir-el-historial#cuatro-formas-de-reducir
D:
  titulo: Datos consultados
  texto: Resultados de herramientas y documentos recuperados. Suelen ser los que más crecen.
G:
  titulo: Margen
  texto: El recuento de tokens antes de llamar es una estimación. El margen evita pasarse por poco.
M:
  titulo: Modelo
  texto: Recibe la ventana completa en cada vuelta.
```

## Dónde colocar cada cosa

El orden también se diseña. Un orden que funciona bien en la práctica:

1. **Al principio, lo estable:** instrucciones y herramientas. Además, las cachés de los proveedores suelen aprovechar un comienzo que no cambia (módulo 32).
2. **En medio, el material de consulta:** historial reducido y datos.
3. **Al final, lo inmediato:** la última petición y, si hace falta, un recordatorio de la regla crítica.

No pongas al principio algo que cambia en cada llamada, como la hora exacta: la caché deja de servir para todo lo que viene detrás.

## Traer los datos o ir a buscarlos

Hay dos formas de dar datos al agente. **Por adelantado**, el código los incluye antes de llamar. **Bajo demanda**, el agente recibe solo referencias, como el código del pedido, y los pide con una herramienta. Anthropic llama a la segunda *just in time* y describe su contrapartida: explorar durante la ejecución es más lento que usar datos ya preparados.

| Situación | Opción |
|---|---|
| Se usa en casi todas las conversaciones y ocupa poco | Por adelantado (nombre del cliente, sus pedidos abiertos) |
| Se usa a veces | Bajo demanda (texto de una política) |
| Ocupa mucho y solo interesa una parte | Bajo demanda, con una herramienta que filtre |
| La respuesta debe ser inmediata | Por adelantado, aunque sobre algo |
| Cambia durante la conversación (estado de un envío) | Bajo demanda: una copia previa envejece |

## Medir antes de recortar

Registra el tamaño de cada partida, no solo el total. Un total de 7000 tokens no dice nada; saber que 4200 son resultados de una sola herramienta indica dónde actuar. En muchos casos, la mejora está en devolver menos (módulo 13), no en resumir mejor.

Cuenta con el tokenizador de tu modelo o con el consumo que devuelve la API. La aproximación de cuatro caracteres por token que usa el laboratorio sirve para comparar opciones, no para apurar el límite.

## Error típico

**Tratar una ventana grande como si eliminara el problema.** El equipo cambia a un modelo con una ventana diez veces mayor y deja de reducir el historial. Las respuestas siguen llegando, pero cuestan más, tardan más y a veces pasan por alto un dato que estaba en medio. Como no hay ningún error, tarda en notarse. Mantén el presupuesto aunque sobre sitio, y amplíalo solo si las evaluaciones mejoran.

## Puntos clave

- La ventana la comparten instrucciones, herramientas, historial, datos y respuesta.
- El tamaño real depende de cómo se sirve el modelo: compruébalo.
- Más contexto no es mejor contexto: se busca el conjunto más pequeño que resuelva la tarea.
- Reserva sitio para la respuesta y un margen para el error de cálculo.
- Lo estable va al principio y lo inmediato, al final.
- Carga por adelantado lo que siempre se usa y deja el resto bajo demanda.

## Referencias

- Liu y otros, [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), 2023.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), consultado el 2027-01-02.
- Ollama, [Context length](https://docs.ollama.com/context-length), consultado el 2027-01-02.
- En «Informática Básica»: [El problema del contexto](/c/informatica-basica/modulo/36-contexto-de-codigo-para-agentes/01-el-problema-del-contexto), sobre agentes de programación.
