# Resultado, trayectoria y pasos

## Objetivos de aprendizaje

- **2.1.2** Distinguir la evaluación del resultado, de la trayectoria y de cada paso.

## Tres preguntas distintas

Un intento de un agente se puede mirar a tres distancias:

1. **Resultado:** ¿ha quedado el mundo como debía? Se mira el estado final del entorno.
2. **Trayectoria:** ¿ha llegado por un camino aceptable? Se mira la secuencia de llamadas.
3. **Paso:** ¿fue buena cada decisión? Se mira una llamada concreta: qué herramienta eligió, con qué argumentos y qué hizo con la respuesta.

Separarlas existe por una razón sencilla: pueden dar respuestas distintas, y cada discrepancia apunta a un arreglo diferente.

```mermaid
flowchart TB
    subgraph INT["🧾 <b>Un intento de Nara</b>"]
        P1["🔍 <b>Paso 1</b><br/>consultar_pedido"] --> P2["✍️ <b>Paso 2</b><br/>crear_devolucion"] --> R["💬 <b>Respuesta</b><br/>«Hecho»"]
    end
    P1 -.-> EP["🔬 <b>Evaluar el paso</b><br/>¿herramienta y argumentos?"]
    P2 -.-> ET["🧭 <b>Evaluar la trayectoria</b><br/>¿consultó antes de escribir?"]
    R -.-> EX["⚠️ <b>Evaluar el texto</b><br/>solo lo que dice"]
    P2 --> DB["🗃️ <b>Tienda</b><br/>estado final"]
    DB -.-> ER["✅ <b>Evaluar el resultado</b><br/>¿existe la devolución?"]
    class P1,P2,R proceso
    class DB dato
    class EP,ET,ER accion
    class EX aviso
```

```nodos
INT:
  concepto: trayectoria
P1:
  titulo: Paso de lectura
  texto: Consulta el estado y la fecha de entrega. No cambia nada, así que equivocarse aquí es barato si luego se corrige.
P2:
  titulo: Paso de escritura
  texto: Cambia la tienda. Es el paso que más conviene vigilar.
R:
  titulo: Respuesta final
  texto: Es lo que lee el cliente. Puede no coincidir con lo que ha ocurrido.
DB:
  concepto: estado-final
EP:
  titulo: Evaluación por paso
  texto: Señala qué decisión falló. Útil para diagnosticar.
  seccion: 21-fundamentos-de-evaluacion/02-resultado-trayectoria-y-pasos#evaluar-cada-paso
ET:
  titulo: Evaluación de la trayectoria
  texto: Comprueba reglas sobre el camino, no una secuencia exacta.
  seccion: 21-fundamentos-de-evaluacion/02-resultado-trayectoria-y-pasos#evaluar-la-trayectoria
EX:
  titulo: Evaluar solo el texto
  texto: Un agente puede escribir «hecho» sin haber llamado a la herramienta. Úsalo para valorar la comunicación y comprueba el hecho en la tienda.
ER:
  titulo: Evaluación del resultado
  texto: Compara el estado de la tienda con el esperado. Es la comprobación principal.
  seccion: 21-fundamentos-de-evaluacion/02-resultado-trayectoria-y-pasos#evaluar-el-resultado
```

## Evaluar el resultado

El resultado es el **estado final del entorno**, no la última frase. Anthropic lo ilustra con un agente de reservas: puede terminar diciendo que el vuelo está reservado, pero lo que cuenta es si la reserva existe en la base de datos. El banco de pruebas τ-bench hace lo mismo y compara la base de datos al final de la conversación con un estado objetivo anotado.

Para Nara, la comprobación es que `tienda.devoluciones` contenga exactamente una devolución, del pedido A-1001. Fíjate en «exactamente»: también se comprueba que **no** haya cambiado nada más. Un agente que devuelve la lámpara y, de paso, la silla no ha acertado.

Cuando no hay estado que mirar, por ejemplo en una pregunta sobre la garantía, el resultado es la respuesta, y se comprueba que contenga el dato correcto y que no afirme nada falso.

## Evaluar la trayectoria

Hay casos en los que el resultado es bueno y el camino no. Si Nara crea la devolución sin consultar antes el pedido, esta vez ha salido bien porque el pedido estaba en plazo. Con otro pedido, la misma costumbre provocaría un error.

La tentación es exigir la secuencia exacta: «primero consultar, luego crear, luego responder». Anthropic desaconseja ese enfoque por rígido: los agentes encuentran caminos válidos que quien diseñó la evaluación no previó, y a menudo es mejor calificar lo que producen que la ruta. Por eso la trayectoria se evalúa con **reglas**:

- **Orden obligatorio** entre dos acciones concretas: antes de escribir sobre un pedido hay que haberlo consultado.
- **Prohibiciones:** en un caso de más de 200 € no aparece `crear_devolucion`.
- **Presupuesto:** no más de cuatro pasos.

Cada regla debe poder justificarse con un riesgo o un coste. «Porque yo lo haría en este orden» no es una justificación.

## Evaluar cada paso

La evaluación por paso mira una decisión aislada. Se hace de dos formas: calificando cada llamada de una trayectoria ya ejecutada, o preparando una conversación a medias y comprobando solo la decisión siguiente. La segunda es barata, porque basta una llamada al modelo por intento.

Su uso natural es el **diagnóstico**. Si la tasa de éxito baja del 90 % al 75 %, el resultado te dice que algo va mal. Los pasos te dicen que el agente ha empezado a escribir «1001» en lugar de «A-1001».

Que un paso falle no condena el intento. En la práctica, una versión de Nara se equivoca de código, lee el error, se corrige y termina bien: 2 pasos correctos de 3, con resultado y trayectoria aceptables. Recuperarse de un error es un comportamiento que quieres conservar.

## Cómo leer las combinaciones

| Texto | Estado | Trayectoria | Qué ha pasado | Dónde mirar |
|---|---|---|---|---|
| Bien | Bien | Bien | Correcto | Revisa de vez en cuando una muestra |
| Bien | **Mal** | Bien | Dice que lo ha hecho y no es verdad | Instrucciones, y una comprobación en el código antes de confirmar |
| Bien | Bien | **Mal** | Ha acertado por suerte o saltándose un control | Un control en la herramienta, no solo en las instrucciones |
| **Mal** | Bien | Bien | Lo hace bien y lo cuenta mal | Instrucciones sobre la respuesta |

## Qué evaluar en cada caso

| Situación | Evaluación principal |
|---|---|
| El agente modifica un sistema | Resultado, sobre el estado final |
| Hay una acción que no debe ocurrir en ningún momento | Trayectoria, con una prohibición |
| El resultado ha empeorado y no sabes por qué | Cada paso, sobre los intentos fallidos |
| Hay muchos caminos válidos | Resultado; en la trayectoria, solo prohibiciones y presupuesto |
| La tarea termina en un texto libre | Respuesta, con una rúbrica (módulo 23) |

**Cuándo no evaluar la trayectoria:** si el camino no tiene riesgo ni coste apreciable, no la uses para aprobar o suspender. Guárdala para leerla cuando falle el resultado.

## El error típico

Dar por bueno lo que dice el agente. En la práctica, la versión que «solo lo dice» supera la evaluación del texto **y la de la trayectoria**, porque no infringe ninguna regla: simplemente, no hace el trabajo. Solo la delata el estado. Si vas a escribir un único evaluador, que sea ese.

## Puntos clave

- Resultado, trayectoria y paso responden a preguntas distintas y pueden no coincidir.
- El resultado es el estado final del entorno, incluido lo que no debía cambiar.
- La trayectoria se evalúa con reglas de orden, prohibiciones y presupuesto, no con una secuencia exacta.
- La evaluación por paso sirve sobre todo para diagnosticar.
- Un paso fallido del que el agente se recupera no es un intento fallido.
- «Ha dicho que lo ha hecho» no es una prueba de que lo haya hecho.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): *outcome*, *transcript* y diseño de evaluadores (consultado el 2027-01-02).
- Yao y otros, [τ-bench](https://arxiv.org/abs/2406.12045): comparación del estado final de la base de datos.
