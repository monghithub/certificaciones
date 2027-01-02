# Reducir el historial

## Objetivos de aprendizaje

- **1.4.2** Reducir el historial con recorte, resumen y notas externas.

## Toda reducción pierde algo

Cuando el historial supera su partida, hay que quitar contenido. La pregunta no es qué técnica ahorra más, sino **qué dato se pierde con cada una y si lo vas a necesitar**. Ana cuenta en su primer mensaje que la lámpara del pedido A-1001 llegó con el cable pelado. Diez mensajes después pregunta «¿cómo queda todo?». Si ese primer mensaje ya no está, Nara responderá con seguridad y mal.

## Cuatro formas de reducir

**Vaciar resultados antiguos.** Se sustituye el contenido de las herramientas ya usadas por una marca: «[resultado retirado; vuelve a consultarlo]». La conversación queda intacta. Anthropic considera esta limpieza una de las formas más seguras y ligeras de compactar. Funciona si el dato se puede volver a pedir.

**Recortar** (*trimming*). Se conservan los mensajes más recientes que caben. Es inmediato, gratuito y previsible. Pierde siempre lo mismo: el principio, que es donde el cliente suele explicar su problema.

**Resumir** (*summarization*). Un modelo condensa lo antiguo en un texto breve. Conserva el hilo, pero cuesta una llamada, puede omitir un detalle que parecía menor y puede introducir un error que ya no se podrá contrastar. Aplicada al llegar cerca del límite, para seguir con una ventana nueva que empieza con el resumen, se conoce como **compactación** (*compaction*).

**Tomar notas** (*note-taking*). El agente escribe los hechos importantes fuera de la conversación, en una ficha o un fichero, y el código los vuelve a incluir en cada llamada. Conserva con exactitud lo anotado. Lo que nadie anotó se pierde.

```mermaid
flowchart TD
    H["💬 <b>Historial</b><br/>supera su partida"] --> A{"🔧 <b>¿Sobran resultados</b><br/>de herramientas?"}
    A -->|"sí"| V["🧹 <b>Vaciar</b><br/>y volver a medir"]
    A -->|"no"| B{"🎯 <b>¿Se sabe qué datos</b><br/>harán falta?"}
    V -->|"aún no cabe"| B
    B -->|"sí"| N["🗒️ <b>Notas</b><br/>con campos fijos"]
    B -->|"no"| R["📝 <b>Resumen</b><br/>de lo antiguo"]
    N --> T["✂️ <b>Recortar</b><br/>lo que ya está recogido"]
    R --> T
    T --> C["🪟 <b>Contexto nuevo</b><br/>notas o resumen, y lo reciente"]
    class H dato
    class A,B decision
    class V,N,T proceso
    class R gen
    class C ia
```

```nodos
H:
  titulo: Historial
  texto: Se mide antes de cada llamada. Al pasar de un umbral, por ejemplo el 80 % de su partida, se reduce.
A:
  titulo: ¿Sobran resultados de herramientas?
  texto: Suelen ser lo más voluminoso y lo que menos falta hace una vez usado.
V:
  titulo: Vaciar resultados
  texto: Se retira el contenido y se deja una marca. Es la primera opción si el dato se puede volver a consultar.
B:
  titulo: ¿Se sabe qué datos harán falta?
  texto: En tareas repetidas, como una devolución, los campos se conocen de antemano.
N:
  titulo: Notas
  texto: Ficha con campos fijos que el agente actualiza con una herramienta. El código la incluye en cada llamada.
R:
  concepto: compactacion
T:
  titulo: Recortar
  texto: Se quitan los mensajes antiguos solo cuando su contenido útil ya está en las notas o en el resumen.
C:
  concepto: ventana-de-contexto
```

## Qué se pierde en la práctica

La [práctica](/c/agentes-en-produccion/modulo/14-contexto-y-memoria/04-practica) aplica cada técnica a la misma conversación, de 360 tokens, con un presupuesto de 260. Cinco datos hacen falta para contestar al final:

| Técnica | Tokens | Datos perdidos |
|---|---|---|
| Recorte | 197 | Pedido, defecto, rechaza el reembolso |
| Vaciar resultados | 178 | Ninguno |
| Resumen | 91 | Defecto, rechaza el reembolso, horario |
| Notas | 52 | El timbre no funciona |

El resumen está simulado de forma tosca: los 60 primeros caracteres de cada mensaje. Un modelo lo haría mejor. Además, la conversación está escrita para que se vea el punto débil de cada técnica, así que la tabla ilustra **qué tipo** de dato puede perder cada una; no mide con qué frecuencia ocurre ni cuál es mejor en general.

## Un buen resumen se pide con precisión

«Resume la conversación» deja que el modelo decida qué importa. Di qué debe conservar:

```text
Resume la conversación para continuarla. Conserva literalmente: códigos de pedido, importes, fechas y horarios.
Incluye: qué pide el cliente, qué ha rechazado, qué se ha hecho ya (con su identificador) y qué falta.
No añadas nada que no aparezca. Si algo quedó sin aclarar, dilo.
```

Anthropic aconseja ajustar esta instrucción en dos tiempos: primero, que no falte nada relevante; después, quitar lo superfluo. Para comprobarlo, prepara una conversación larga con una lista de datos necesarios, como hace la práctica, y cuenta cuántos sobreviven.

Dos precauciones más. No resumas un resumen muchas veces, porque los errores se acumulan; vuelve a partir de las notas o del original guardado. Y **guarda el historial completo fuera de la ventana**: reducir lo que ve el modelo no obliga a borrar el registro. Ese registro contiene datos personales: necesita su propio plazo de conservación y acceso restringido.

## Lo que no se confía a un resumen

Algunos datos no pueden depender de que un modelo los conserve: lo que el agente **ya ha hecho** (la devolución DEV-001), los permisos o una aprobación concedida. Su sitio es el estado de la aplicación, del que el código los lee en cada vuelta. Un resumen que olvida que la devolución está creada lleva a crearla otra vez.

## Cómo decidir

| Situación | Técnica |
|---|---|
| Muchos resultados de herramientas que se pueden volver a pedir | Vaciar resultados |
| Conversación informal, sin datos que recordar | Recorte |
| Conversación larga y variada, con idas y vueltas | Resumen |
| Tarea con datos conocidos de antemano o con varias fases | Notas |
| Un dato crítico para una acción | Estado de la aplicación, no el historial |

Se combinan: lo habitual es vaciar resultados siempre, mantener notas y recortar el resto.

## Error típico

**Recortar por la mitad de un intercambio.** Si se elimina el mensaje en el que el modelo pide una herramienta y se deja su resultado, queda una respuesta sin pregunta. Según el modelo o la API, provoca un error o una confusión. Recorta por turnos completos: petición, llamada y resultado se van juntos.

## Puntos clave

- Decide la técnica por el dato que pierde, no por lo que ahorra.
- Vaciar resultados antiguos es la primera opción cuando se pueden volver a consultar.
- El recorte pierde el principio; el resumen, los detalles; las notas, lo que nadie anotó.
- Pide el resumen con una lista de lo que debe conservar y compruébalo con casos.
- Las acciones realizadas y los permisos viven en el estado de la aplicación.
- Recorta por turnos completos y conserva el historial original fuera de la ventana.

## Referencias

- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), apartados sobre compactación y notas, y [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). Consultados el 2027-01-02.
