# Reanudar sin duplicar

## Objetivos de aprendizaje

- **3.3.3** Reanudar ejecuciones largas con puntos de control y pasos idempotentes.

## El problema

Nara tramita una devolución en tres pasos: consulta el pedido, crea la devolución y abona el importe. El abono sale bien y, en ese instante, el servidor se reinicia por un despliegue. Al volver, ¿qué hace?

- **Empezar de nuevo:** paga otra vez el modelo y puede abonar dos veces.
- **No hacer nada:** si la caída fue antes del abono, el cliente se queda sin su dinero.
- **Seguir donde estaba:** es lo que queremos, y exige haberlo anotado.

Cuanto más dura una ejecución, más probable es que algo la interrumpa: un despliegue, un fallo, una aprobación que tarda un día. Anthropic explica que sus agentes de larga duración no podían reiniciarse desde el principio tras un error, porque es caro y frustrante para el usuario, y que construyeron sistemas que reanudan donde estaba el agente.

## El punto de control

Un **punto de control** (*checkpoint*) guarda en un almacén duradero qué pasos se han completado y con qué resultado. Al reanudar, cada paso mira primero si ya está hecho:

```python
def paso(nombre, f):
    if nombre not in hechos:      # ya completado: se usa el resultado guardado
        hechos[nombre] = f()
        guardar(hechos)           # punto de control
    return hechos[nombre]
```

**Qué se guarda:** los mensajes de la conversación, los resultados de las herramientas, los tokens gastados, la versión del agente y el motivo de la pausa, si la hay.

**Cuándo:** después de cada llamada al modelo y de cada herramienta. Guardar solo al final no sirve de nada.

**Las respuestas del modelo también.** Este punto es propio de los agentes. Si al reanudar se vuelve a preguntar al modelo, puede decidir otra cosa y el trabajo hecho deja de encajar con el plan nuevo. Su respuesta es el resultado de un paso: se guarda y se reutiliza.

## El hueco que queda

Entre hacer algo y anotar que se ha hecho siempre hay un instante. Si la caída llega ahí, el efecto existe y el registro no lo sabe:

```mermaid
flowchart LR
    P1["📦 <b>Consultar</b><br/>anotado"] --> P2["↩️ <b>Crear devolución</b><br/>anotado"]
    P2 --> P3["💶 <b>Abonar 45 €</b><br/>hecho"]
    P3 --> X["💥 <b>Caída</b><br/>sin anotar"]
    X --> RE["🔁 <b>Reanudar</b><br/>repite «abonar»"]
    RE --> SIN["⚠️ <b>Sin clave</b><br/>abona otros 45 €"]
    RE --> CON["🔑 <b>Con la misma clave</b><br/>devuelve el abono anterior"]
    class P1,P2,P3 proceso
    class X aviso
    class RE decision
    class SIN aviso
    class CON accion
```

```nodos
P1:
  titulo: Consulta
  texto: Solo lee. Repetirla no tendría consecuencias, pero el punto de control evita pagarla otra vez.
P2:
  titulo: Crear la devolución
  texto: La tienda admite una devolución por pedido, así que repetirla devuelve la que ya existe.
P3:
  titulo: Abono
  texto: El dinero ya ha salido. La pasarela lo sabe; nuestro registro, todavía no.
X:
  titulo: Caída
  texto: En el peor momento, entre el efecto y la anotación. Ningún orden de operaciones elimina este hueco.
RE:
  concepto: punto-de-control
SIN:
  titulo: Repetir sin clave
  texto: Para la pasarela son dos órdenes distintas. En la práctica, el cliente recibe 90 € en lugar de 45.
CON:
  concepto: idempotencia
```

Anotar antes de hacer no lo arregla: si la caída llega entre medias, el registro dice que se abonó y no es cierto. Con un punto de control, un paso se ejecuta **al menos una vez**, no exactamente una.

Por eso hacen falta las dos piezas: **punto de control y pasos idempotentes**. El primero evita repetir casi todo; la segunda hace inofensiva la repetición que queda.

## Una clave que no cambie

La **clave de idempotencia** identifica la operación. El servicio que la recibe reconoce la repetición y devuelve el resultado anterior. Debe ser **la misma en todos los intentos y distinta en operaciones distintas**.

| Clave | ¿Sirve? |
|---|---|
| `dev-A-1001/abonar`: flujo más paso | Sí. Es la de la práctica: la tienda admite una devolución por pedido, así que hay un flujo por pedido |
| Un identificador aleatorio creado en cada intento | No: cada repetición parece nueva |
| Un identificador aleatorio creado una vez y guardado **antes** de llamar | Sí |
| La fecha y la hora | No: cambia |
| Un identificador que escribe el modelo | No: puede escribir otro al repetir |
| El número de pedido, sin más | Depende: impediría un segundo abono legítimo del mismo pedido |

Si el servicio externo no admite claves, consulta antes de repetir si la operación existe. Es peor, porque entre la consulta y la escritura puede pasar algo, pero es mucho mejor que repetir a ciegas.

## Escribirlo o usar una plataforma

Lo que hace la función `paso` a pequeña escala lo ofrecen las plataformas de **ejecución duradera** (*durable execution*). Temporal es una de ellas: guarda el historial de cada flujo y, tras una caída, reproduce el código usando los resultados ya registrados. Su documentación recomienda que las actividades, que son los pasos con efectos, sean idempotentes, y explica este mismo hueco: una actividad que termina justo antes de que caiga el proceso se ejecutará otra vez. También pone las llamadas a un LLM como ejemplo de lectura cuyo resultado conviene memorizar.

| Situación | Opción |
|---|---|
| Ejecuciones de segundos que solo leen | Nada: empezar de nuevo |
| Pocos pasos, con una base de datos a mano | Una tabla de pasos, como en la práctica |
| Esperas de horas, muchos flujos a la vez, reintentos y temporizadores | Una plataforma de ejecución duradera |
| Conversación sin escrituras | Guardar los mensajes; no hace falta más |

Una plataforma no quita trabajo de diseño. Exige que el código del flujo sea determinista al reproducirse (las llamadas al modelo van en pasos, no en el flujo) y no vuelve idempotente un servicio externo que no lo es.

## Reanudar con otra versión

Una ejecución se pausa el lunes con la versión 7 del agente y se reanuda el martes, con la 8 desplegada. Si la 8 ha cambiado una herramienta o el orden de los pasos, el estado guardado puede no encajar. Dos salidas: terminar con la versión con la que empezó o escribir la conversión del estado y probarla. Para decidirlo, la versión tiene que estar en el punto de control. El módulo 34 lo trata.

## Error típico: confiar en las instrucciones

«No hagas dos veces el mismo abono», escribe alguien en las instrucciones de Nara. Tras una caída, el modelo no sabe que lo hizo: nadie se lo ha anotado. La garantía tiene que estar en el servicio que abona, con una clave y una comprobación que no dependen del modelo.

## Puntos clave

- Guarda el resultado de cada paso, incluidas las respuestas del modelo, en un almacén que sobreviva a la caída.
- Entre el efecto y su anotación queda un hueco. Un paso se ejecuta al menos una vez, no exactamente una.
- Punto de control e idempotencia van juntos: uno evita repetir y la otra hace inofensiva la repetición.
- La clave sale del flujo y del paso. No la genera el modelo ni cambia en cada intento.
- Anota la versión del agente en el punto de control.
- Para esperas largas y muchos flujos, valora una plataforma de ejecución duradera.

## Referencias

- Temporal, [Workflow Execution](https://docs.temporal.io/workflow-execution), [Activities](https://docs.temporal.io/activities) e [idempotencia de las actividades](https://docs.temporal.io/activity-definition) (consultado el 2027-01-02).
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), sección sobre agentes con estado.
- En «Informática Básica»: [Fallos parciales](/c/informatica-basica/modulo/15-sistemas-distribuidos/01-fallos-parciales), con claves de idempotencia.
