# Condiciones de parada y presupuestos

## Objetivos de aprendizaje

- **1.2.2** Limitar el bucle con condiciones de parada y presupuestos.

## Por qué hacen falta

El bucle termina cuando el modelo deja de pedir herramientas. Nada asegura que eso ocurra. Un modelo puede repetir la misma consulta fallida, alternar entre dos herramientas o seguir buscando datos que ya tiene. En su artículo sobre el sistema de investigación con varios agentes, Anthropic cuenta casos de este tipo en sus primeras versiones: agentes que continuaban con resultados suficientes o que rastreaban la web sin fin en busca de fuentes inexistentes.

Una **condición de parada** (*stopping condition*) es una regla del código que termina el bucle aunque el modelo quiera seguir. Un **presupuesto** (*budget*) es la cantidad máxima de un recurso que puede gastar una ejecución: pasos, tokens, tiempo o dinero.

## Cuatro límites que se complementan

| Límite | Qué detecta | Qué se le escapa |
|---|---|---|
| **Pasos** | Bucles de cualquier tipo | Un solo paso con un resultado enorme |
| **Tokens** | Historiales que crecen sin control | Un agente barato que da vueltas durante minutos |
| **Tiempo** | Herramientas lentas, esperas encadenadas | Un agente rápido que gasta mucho |
| **Repetición** | La misma llamada con los mismos argumentos | Llamadas casi iguales, con un argumento distinto cada vez |

Ninguno sustituye a los demás. El de repetición es el más fino: detecta un atasco en la tercera llamada, cuando el de pasos aún tardaría en saltar. Además da un motivo más útil, porque «se ha atascado consultando A-9999» orienta mejor que «ha llegado a seis pasos».

```mermaid
flowchart LR
    V["🔁 <b>Vuelta</b><br/>del bucle"] --> P{"🚦 <b>¿Algún límite</b><br/>superado?"}
    subgraph L["🧮 <b>Presupuesto</b> de la ejecución"]
        L1["👣 <b>Pasos</b>"]
        L2["🪙 <b>Tokens</b>"]
        L3["⏱️ <b>Tiempo</b>"]
        L4["♻️ <b>Repetición</b>"]
    end
    L --> P
    P -->|"no"| V
    P -->|"sí"| M["🏷️ <b>Motivo</b><br/>de la parada"]
    M --> H["🧑‍💼 <b>Salida digna</b><br/>aviso o traspaso"]
    M --> O["📊 <b>Registro</b><br/>para ajustar límites"]
    class V proceso
    class P decision
    class L1,L2,L3,L4 dato
    class L ia
    class M aviso
    class H,O accion
```

```nodos
V:
  concepto: bucle-del-agente
P:
  concepto: condicion-de-parada
L:
  titulo: Presupuesto de la ejecución
  texto: Lo que puede gastar una ejecución completa, no cada llamada por separado.
L1:
  titulo: Pasos
  texto: Llamadas al modelo. Es el límite más sencillo y el que no debe faltar.
L2:
  titulo: Tokens
  texto: Suma de entrada y salida de todas las vueltas. Se relaciona directamente con el coste.
L3:
  titulo: Tiempo
  texto: Plazo total. Cada herramienta necesita además su propio tiempo límite.
L4:
  titulo: Repetición
  texto: Cuenta las veces que aparece la misma herramienta con los mismos argumentos.
M:
  titulo: Motivo de la parada
  texto: Un valor cerrado, como respuesta, max_pasos, max_tokens o repeticion. Permite contarlos y actuar.
H:
  titulo: Salida digna
  texto: El cliente recibe una explicación y, si procede, el caso pasa a una persona con lo ya averiguado.
O:
  titulo: Registro
  texto: La proporción de paradas por cada motivo dice si los límites están bien puestos.
```

## Poner los números

Los límites se deducen de las ejecuciones normales, no se adivinan. Supón que mides 1000 consultas bien resueltas de Nara y ves que el 99 % usa como máximo 4 pasos y 2300 tokens.

- **Pasos:** 6. Deja margen para corregir un par de errores.
- **Tokens:** 5000, algo más del doble de lo habitual.
- **Repetición:** 2. Repetir una vez puede ser razonable; una tercera vez con los mismos argumentos no aporta nada nuevo.

El límite acota también el peor caso. Con 5000 tokens y un precio ficticio de 4 € por millón, una ejecución cuesta unos 0,02 € como mucho, y 10 000 ejecuciones descontroladas, 200 €. El gasto real puede pasarse un poco, porque el consumo de una llamada se conoce al terminarla. Si necesitas un tope estricto, comprueba **antes** de llamar que la entrada estimada más la salida máxima caben en lo que queda. La salida máxima se fija en la petición; en Ollama, con la opción `num_predict`.

| Síntoma en los registros | Ajuste |
|---|---|
| Muchas paradas por pasos y los casos eran resolubles | Mejorar las herramientas para acortar el camino; después, subir el límite |
| Paradas por repetición en una misma herramienta | Revisar su mensaje de error: no está ayudando |
| Casi ninguna parada y costes altos | Bajar los límites hacia el uso real |
| Paradas por tokens tras leer un documento | Devolver resultados más cortos (módulo 13) |

## Qué pasa después de parar

Parar no es el final del diseño. Hay que decidir tres cosas:

1. **Qué recibe el cliente.** No un texto vacío ni un error técnico: «No he podido localizar tu pedido. Se lo paso a una compañera, que te escribirá hoy».
2. **Qué queda hecho.** Si el agente había creado una devolución y se detuvo antes de contarlo, el efecto existe. El traspaso debe incluir las acciones realizadas.
3. **Qué se guarda.** El motivo, los pasos y el consumo, para contarlos.

Una alternativa antes del corte definitivo es hacer una última llamada **sin herramientas**, en la que se pide al modelo que resuma lo averiguado. Reserva presupuesto para ella y no presentes ese resumen como una respuesta completa.

## Dónde no ponerlos

Escribir «no hagas más de cinco consultas» en las instrucciones orienta al modelo y suele reducir vueltas, pero no es un límite: puede incumplirlo. Úsalo como complemento. El control que cuenta es el contador del código, que el modelo no puede cambiar.

Tampoco sirven los límites para evitar daños. Una devolución indebida puede ocurrir en el primer paso, con todos los presupuestos intactos. Para eso están las validaciones de las herramientas (módulo 13) y los permisos (bloque 4).

## Error típico

**Tratar la parada por límite como una respuesta normal.** Si la función devuelve solo el texto, una parada por pasos produce una cadena vacía que la aplicación muestra al cliente, y nadie se entera. Devuelve siempre el par (motivo, texto) y haz que el código compruebe el motivo. La API de Ollama hace algo parecido en cada respuesta: `done_reason` dice por qué dejó de generar, por ejemplo `stop` o `length`.

## Puntos clave

- Un modelo puede no terminar nunca por sí solo; el código tiene que poder pararlo.
- Pasos, tokens, tiempo y repetición detectan problemas distintos: combínalos.
- Los valores salen de las ejecuciones normales, con un margen.
- El presupuesto se aplica a la ejecución completa y acota el coste del peor caso.
- Cada parada lleva su motivo, y cada motivo, una reacción prevista.
- Un límite en las instrucciones orienta; un límite en el código obliga.

## Referencias

- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), que menciona el número máximo de iteraciones como condición de parada habitual, y [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system). Consultados el 2027-01-02.
- OWASP, [LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/), consultado el 2027-01-02: recomienda, entre otras medidas, tiempos límite y topes al número total de acciones.
- Ollama, [API de chat](https://docs.ollama.com/api/chat), consultada el 2027-01-02.
