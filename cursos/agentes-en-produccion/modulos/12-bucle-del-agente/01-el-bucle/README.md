# El bucle del agente

## Objetivos de aprendizaje

- **1.2.1** Implementar el bucle de mensajes, llamadas a herramientas y resultados.

## Qué es y por qué existe

Un modelo de lenguaje recibe texto y devuelve texto. No consulta bases de datos, no ejecuta funciones y no recuerda la llamada anterior. El **bucle del agente** (*agent loop*) es el programa que le da esas capacidades: le envía la conversación, ejecuta lo que pide, añade el resultado y vuelve a llamarlo. Anthropic describe así los agentes en su guía de ingeniería de contexto: modelos que usan herramientas de forma autónoma en un bucle.

La versión mínima está en [Herramientas y agentes](/c/informatica-basica/modulo/35-llm-rag-y-agentes/04-herramientas-y-agentes), de Informática Básica. Esta lección la convierte en una pieza que se puede operar: con orden estricto en los mensajes, con errores tratados y con una salida que dice por qué terminó.

## Los cuatro tipos de mensaje

Toda la memoria del bucle es una lista de mensajes. En la API de chat de Ollama, que usa el laboratorio, cada uno tiene un papel (*role*):

| Papel | Quién lo escribe | Contenido |
|---|---|---|
| `system` | La aplicación | Instrucciones de Nara |
| `user` | El cliente | «¿Ha llegado mi pedido 1001?» |
| `assistant` | El modelo | Texto, o peticiones de herramientas en `tool_calls` |
| `tool` | La aplicación | El resultado de una herramienta, con su nombre en `tool_name` |

Otros proveedores cambian los nombres de los campos, pero la idea es la misma: el modelo **pide** y la aplicación **ejecuta y contesta**.

## Las cuatro fases de cada vuelta

1. **Llamar** al modelo con todos los mensajes y los esquemas de las herramientas.
2. **Mirar** la respuesta. Si no pide herramientas, es la respuesta final y el bucle termina.
3. **Ejecutar** cada petición: comprobar que la herramienta existe, validar los argumentos, comprobar los permisos y llamar a la función.
4. **Añadir** a la lista el mensaje del modelo y, detrás, un resultado por cada petición. Volver a la fase 1.

```mermaid
flowchart TD
    I["💬 <b>Mensajes</b><br/>instrucciones y petición"] --> M["✨ <b>Modelo</b>"]
    M --> D{"🧭 <b>¿Pide</b><br/>herramientas?"}
    D -->|"no"| R["✅ <b>Respuesta final</b>"]
    D -->|"sí"| L{"🚦 <b>¿Queda</b><br/>presupuesto?"}
    L -->|"no"| S["🛑 <b>Parada</b><br/>con su motivo"]
    L -->|"sí"| V["🔧 <b>Validar y ejecutar</b><br/>cada llamada"]
    V --> T["📎 <b>Resultado o error</b><br/>como mensaje tool"]
    T --> M
    class I,T dato
    class M gen
    class D,L decision
    class V accion
    class R proceso
    class S aviso
```

```nodos
I:
  titulo: Lista de mensajes
  texto: Es todo lo que el modelo sabe. Se envía completa en cada vuelta.
M:
  concepto: bucle-del-agente
D:
  titulo: ¿Pide herramientas?
  texto: Se mira el campo de llamadas de la respuesta, no el texto. Interpretar frases como «voy a consultar» es frágil.
L:
  concepto: condicion-de-parada
  seccion: 12-bucle-del-agente/02-limites#cuatro-límites-que-se-complementan
S:
  titulo: Parada por límite
  texto: El bucle devuelve el motivo para que la aplicación decida qué decir al cliente.
V:
  titulo: Validar y ejecutar
  texto: La aplicación comprueba nombre, argumentos y permisos antes de llamar a la función.
  seccion: 13-herramientas/03-escrituras-seguras#las-reglas-se-comprueban-en-el-código
T:
  titulo: Resultado o error
  texto: Los errores previstos también vuelven al modelo, escritos para que pueda corregirse.
R:
  titulo: Respuesta final
  texto: El modelo contesta con texto y sin peticiones pendientes.
```

## El código

El núcleo cabe en pocas líneas. La versión completa, con sus límites, está en la [práctica](/c/agentes-en-produccion/modulo/12-bucle-del-agente/04-practica).

```python
for paso in range(1, max_pasos + 1):
    r = modelo.responder(mensajes, esquemas)
    if not r.llamadas:
        return "respuesta", r.texto
    mensajes.append({"role": "assistant", "content": r.texto, "tool_calls": [
        {"function": {"name": l.nombre, "arguments": l.argumentos}} for l in r.llamadas]})
    for llamada in r.llamadas:
        salida = usar(por_nombre, llamada)          # devuelve {"resultado": …} o {"error": …}
        mensajes.append({"role": "tool", "tool_name": llamada.nombre,
                         "content": json.dumps(salida, ensure_ascii=False)})
return "max_pasos", ""
```

Tres detalles que suelen fallar:

- **El mensaje del modelo también se guarda.** Si solo añades el resultado, en la vuelta siguiente aparece una respuesta a una pregunta que nadie hizo.
- **Hay un resultado por cada petición.** Un modelo puede pedir varias herramientas a la vez; la documentación de Ollama lo llama *parallel tool calling* y devuelve todos los resultados antes de la siguiente llamada.
- **El contenido del resultado es texto.** Se serializa, normalmente como JSON.

## Qué hacer con los errores

No todos los errores son iguales, y la diferencia decide a quién se le cuentan:

| Error | Ejemplo | Qué hace el bucle |
|---|---|---|
| Corregible por el modelo | Código «1001» en vez de «A-1001» | Devolverlo como resultado, con una pista |
| Herramienta inexistente | Pide `cancelar_pedido`, que no existe | Devolverlo; el modelo elige otra vía |
| Transitorio | La base de datos no responde | Reintentar en el código, sin gastar una vuelta |
| De programación | Un `KeyError` en la función | Detener, registrar y avisar al equipo |

En la práctica, las dos primeras filas se capturan con `ErrorHerramienta`, una excepción reservada a los errores previstos. El resto se deja subir. Capturar `Exception` y enviársela al modelo esconde los fallos propios, y además puede filtrar rutas o consultas internas en la conversación.

## Cuándo no escribir tu propio bucle

Escribirlo una vez enseña qué ocurre. En producción puedes usar el de un SDK, y Anthropic aconseja que, si usas un marco, entiendas el código que hay debajo. Un criterio práctico:

| Situación | Opción |
|---|---|
| Aprender, depurar o pocas herramientas | Bucle propio, como el de la práctica |
| Necesitas reanudar ejecuciones largas o aprobaciones | Un SDK o un motor de ejecución duradera que lo ofrezca |
| Los pasos son fijos | Ningún bucle: un flujo de trabajo |

## Error típico

**Buscar la intención en el texto.** Algunos programas miran si la respuesta contiene «consultar_pedido» y lanzan la función. Falla cuando el modelo menciona la herramienta sin pedirla, cuando cambia una palabra o cuando un cliente la escribe en su mensaje. Usa el campo estructurado de llamadas; si tu modelo no lo admite, elige otro que sí, o pide una salida estructurada y valídala.

## Puntos clave

- El modelo pide y la aplicación ejecuta: el control está siempre en el código.
- La lista de mensajes es todo lo que el modelo sabe, y se envía entera en cada vuelta.
- Se guardan el mensaje del modelo y un resultado por cada herramienta pedida.
- La respuesta final es la que no pide herramientas.
- Los errores que el modelo puede corregir se le devuelven; los de programación detienen la ejecución.
- El bucle devuelve siempre el motivo por el que ha terminado.

## Referencias

- Ollama, [Tool calling](https://docs.ollama.com/capabilities/tool-calling) y [API de chat](https://docs.ollama.com/api/chat), consultadas el 2027-01-02.
- Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) y [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
