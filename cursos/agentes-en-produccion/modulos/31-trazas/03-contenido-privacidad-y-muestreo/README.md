# Qué se graba, cómo se protege y qué se guarda

## Objetivos de aprendizaje

- **3.1.3** Decidir qué contenido se registra, cómo se protegen los datos y cómo se muestrea.

## Tres decisiones distintas

1. **Qué se graba en cada span:** solo datos técnicos, o también los mensajes.
2. **Cómo se protege** lo que se graba.
3. **Qué trazas se guardan** y cuáles se descartan.

Conviene tomarlas en ese orden. Muestrear al 5 % no protege a nadie: los datos de ese 5 % siguen ahí.

## El contenido, apagado por defecto

Los mensajes de un agente de atención al cliente contienen nombres, direcciones, correos y quejas. Las convenciones de OpenTelemetry consideran sensibles las instrucciones, los mensajes y las respuestas, y piden que la instrumentación **no los grabe por defecto** y ofrezca una opción para activarlo. También definen una variable de entorno para ello, `OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT`, cuyo valor por defecto es `NO_CONTENT`.

Describen tres formas de trabajar:

| Forma | Qué queda en el span | Cuándo |
|---|---|---|
| **Sin contenido** (por defecto) | Modelo, tokens, herramienta, error | Empieza por aquí |
| **Contenido en el span** | Además, mensajes, argumentos y resultados | Preproducción sin datos reales, o un almacén que cumple las normas de privacidad |
| **Contenido fuera** | Una referencia, como `gen_ai.input.messages_ref` | Producción con datos sensibles o con mucho volumen |

La tercera es la que recomiendan para producción cuando preocupan el volumen o los datos sensibles. Separa los permisos: el equipo de operación ve la traza, y solo quien tiene motivo abre la conversación. También permite borrar el contenido a los pocos días y conservar las trazas más tiempo.

Aun sin contenido se ve mucho. La secuencia de herramientas, los errores y los tokens explican buena parte de los fallos. Anthropic cuenta que vigila los patrones de decisión de sus agentes sin mirar el contenido de las conversaciones.

## Proteger lo que se graba

Nara necesita grabar los argumentos de `crear_devolucion` para investigar quejas. El motivo lo escribe el cliente y puede llevar cualquier cosa. Cuatro medidas, de más a menos eficaz:

1. **No grabar.** Si el dato no ayuda a diagnosticar, sobra. OpenTelemetry lo llama minimizar: recoger solo lo que sirve a un fin de observabilidad.
2. **Lista de atributos permitidos.** Lo que no está en la lista no sale. Es más segura que una lista de prohibidos, porque un campo nuevo queda fuera hasta que alguien lo apruebe.
3. **Seudónimos.** El cliente `ana` se graba como `cli-f21b7d58`. Se pueden agrupar sus trazas sin saber quién es.
4. **Tapar patrones** en el texto libre: correos y teléfonos. Reduce el daño, pero no lo elimina: «soy la vecina del tercero» no sigue ningún patrón.

Un seudónimo hecho con un *hash* simple se deshace con facilidad. OpenTelemetry avisa de que, si los valores posibles son pocos y predecibles, basta con calcular el hash de todos y comparar. Por eso la práctica usa HMAC, un hash con clave secreta. Aun así, quien tenga la clave puede relacionar el seudónimo con la persona: sigue siendo un dato que proteger.

Aplica la protección **dentro del proceso, antes de exportar**. El Collector tiene procesadores para borrar o transformar atributos y sirve de segunda barrera, pero en ese punto el dato ya ha salido de tu servicio.

## Muestrear

El **muestreo** (*sampling*) guarda una parte de las trazas. Informática Básica explica las dos formas; lo específico de un agente es qué interesa conservar.

```mermaid
flowchart TB
    E["🧵 <b>Traza terminada</b><br/>sin datos personales"] --> Q1{"❓ <b>¿Error, queja<br/>o parada por límite?</b>"}
    Q1 -->|"sí"| G["🗄️ <b>Guardar</b>"]
    Q1 -->|"no"| Q2{"⏱️ <b>¿Muy lenta<br/>o muy cara?</b>"}
    Q2 -->|"sí"| G
    Q2 -->|"no"| Q3{"✍️ <b>¿Escribió algo?</b><br/>devolución, abono"}
    Q3 -->|"sí"| G
    Q3 -->|"no"| AZ["🎲 <b>Sorteo al 5 %</b><br/>lo normal también cuenta"]
    AZ --> G
    AZ --> D["🗑️ <b>Descartar</b>"]
    class E dato
    class Q1,Q2,Q3 decision
    class AZ proceso
    class G accion
    class D aviso
```

```nodos
E:
  concepto: traza
Q1:
  titulo: Señales de fallo
  texto: Errores, quejas del cliente, traspasos a una persona y ejecuciones que agotaron los pasos o los tokens.
Q2:
  titulo: Casos extremos
  texto: Las ejecuciones más lentas o caras explican la cola de la latencia y buena parte del gasto.
Q3:
  titulo: Acciones con efecto
  texto: Son pocas y son las que se investigan en una reclamación. No sustituyen al registro de auditoría.
AZ:
  concepto: muestreo
  titulo: Muestra al azar
  texto: Sin ella solo verías ejecuciones raras y no sabrías qué es lo normal. Es la única parte que sirve para estimar tasas.
G:
  titulo: Guardar
  texto: Anota en la traza por qué se guardó, para no mezclar después las elegidas con las del sorteo.
D:
  titulo: Descartar
  texto: Las métricas ya han contado esta ejecución, así que no se pierde en los totales.
```

| | Al empezar (*head*) | Al terminar (*tail*) |
|---|---|---|
| Decide con | El identificador de la traza | La traza completa |
| A favor | Barato y sencillo | Conserva todos los errores |
| En contra | No sabe cómo acabará | Retiene las trazas en memoria; todos los spans de una traza deben llegar al mismo Collector |

En la práctica, sobre 2000 trazas inventadas con 59 interesantes (con error o de más de 10 segundos):

- Decidir al empezar, al 5 %, guarda 99 trazas y solo 4 de las 59.
- Decidir al terminar guarda 154 y conserva las 59.

Con un 55 % más de volumen, no se pierde ninguna de las que se van a investigar.

Dos avisos para agentes. Primero: **las trazas duran mucho**. El procesador *tail* del Collector espera por defecto 30 segundos antes de decidir; si tu agente tarda un minuto, decidiría antes de tener los últimos spans. Ajusta ese tiempo a tu percentil 99. Segundo: si tienes poco tráfico, no muestrees. OpenTelemetry lo desaconseja con decenas de trazas pequeñas por segundo o menos, y el ahorro no compensa.

## Traza no es auditoría

Una traza sirve para diagnosticar: se muestrea, caduca y puede perderse si el exportador falla. El registro de quién autorizó un abono no puede depender de eso. Para probar qué hizo el agente, usa un registro de auditoría aparte, completo y protegido contra cambios, que trata el bloque de Control.

## Error típico: activar todo «mientras depuramos»

Se activa la captura de contenido para investigar un fallo, se encuentra y nadie la apaga. Meses después, el almacén de trazas guarda miles de conversaciones a las que accede todo el equipo técnico. Alternativa: activarla para un porcentaje pequeño, con fecha de fin en la propia configuración y borrado automático.

## Puntos clave

- Por defecto, sin contenido. Las convenciones de OpenTelemetry lo piden así, y la traza sigue siendo útil.
- En producción con datos sensibles, guarda el contenido fuera, con su propio permiso, y deja una referencia en el span.
- Protege antes de exportar: no grabar, lista de permitidos, seudónimos con clave y, por último, tapar patrones.
- Decidir al terminar conserva errores y ejecuciones lentas; añade un sorteo pequeño para conocer lo normal.
- Ajusta la espera del muestreo a la duración real de tus ejecuciones.
- Las trazas no sustituyen al registro de auditoría.

## Referencias

- OpenTelemetry, [Captura de instrucciones, entradas y salidas](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md#capturing-instructions-inputs-and-outputs) (en desarrollo; consultado el 2027-01-02).
- OpenTelemetry, [Handling sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) y [Sampling](https://opentelemetry.io/docs/concepts/sampling/).
- OpenTelemetry Collector, [Tail Sampling Processor](https://github.com/open-telemetry/opentelemetry-collector-contrib/blob/main/processor/tailsamplingprocessor/README.md) (en beta; consultado el 2027-01-02).
- Anthropic, [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system).
