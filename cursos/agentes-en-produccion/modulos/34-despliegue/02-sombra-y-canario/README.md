# Probar en sombra y en canario

## Objetivos de aprendizaje

- **3.4.2** Probar en sombra y en canario antes de ampliar el tráfico.

## Por qué no basta con evaluar

La versión nueva ha pasado la puerta de calidad. Los casos de evaluación, sin embargo, son los que el equipo ha imaginado o ya ha visto. Los clientes reales escriben de otra manera, a otras horas y con problemas nuevos. Antes de darle todo el tráfico, conviene ver la versión con peticiones reales y limitar el daño si algo va mal.

Hay dos formas, y se complementan:

| | Sombra | Canario |
|---|---|---|
| Qué recibe la versión nueva | Una copia del tráfico | Una parte del tráfico |
| Quién responde al cliente | La versión estable | La nueva, a los que le tocan |
| Riesgo para el cliente | Ninguno, si no escribe | Limitado al porcentaje |
| Qué demuestra | En qué se comporta distinto | Si los resultados son mejores o peores |
| Qué no puede demostrar | Cómo reacciona el cliente a la respuesta | Diferencias pequeñas, si hay poco tráfico |
| Coste | El doble de llamadas al modelo | Casi ninguno |

## En sombra

En un **despliegue en sombra** (*shadow*, o *traffic teeing* en el libro de Google), la versión estable atiende y la nueva procesa una copia. Su respuesta se guarda para comparar y se descarta.

Con un agente hay una condición que no admite excepciones: **las herramientas que escriben no pueden escribir**. Dos versiones que tramitan la misma devolución crean dos. En la práctica, las herramientas con `efecto="escritura"` se sustituyen por otras que solo anotan qué se habría hecho.

Eso tiene un límite. Tras una escritura simulada, el agente recibe una respuesta inventada («hecho») y no el error que quizá daría la real. La sombra es fiable hasta la primera escritura; a partir de ahí, orientativa.

**Qué se compara.** Los textos casi nunca coinciden palabra por palabra, así que no sirven. Compara la trayectoria (qué herramientas y con qué argumentos), la acción final, los tokens y la latencia. Las diferencias no son fallos: son los casos que hay que leer.

En la práctica, la versión B cambia una frase de las instrucciones. En tres de los cuatro pedidos hace lo mismo que la estable. En el A-1004, de 310 €, crea una devolución que debía aprobar una persona. Una sola diferencia, y es la que importa. Se descubre sin que ningún cliente lo haya sufrido.

## En canario

Un **canario** (*canary*) es, según el libro de Google, un despliegue parcial y limitado en el tiempo, junto con su evaluación. Una parte del tráfico va a la versión nueva; el resto, a la estable, que hace de **control**.

```mermaid
flowchart LR
    E["🧪 <b>Evaluación</b><br/>puerta superada"] --> S["👥 <b>Sombra</b><br/>0 % responde"]
    S --> C5["🐤 <b>Canario 5 %</b>"]
    C5 --> C25["🐤 <b>Canario 25 %</b>"]
    C25 --> C50["🐤 <b>Canario 50 %</b>"]
    C50 --> T["✅ <b>100 %</b>"]
    S -.->|"diferencias sin explicar"| R["↩️ <b>Versión estable</b><br/>sigue con el resto"]
    C5 -.->|"peor que el control"| R
    C25 -.->|"peor que el control"| R
    C50 -.->|"peor que el control"| R
    class E,S proceso
    class C5,C25,C50 decision
    class T accion
    class R dato
```

```nodos
E:
  concepto: puerta-de-calidad
S:
  concepto: despliegue-en-sombra
C5:
  concepto: canario
  titulo: Canario al 5 %
  texto: Encuentra fallos graves con pocos clientes expuestos. No detecta diferencias pequeñas.
C25:
  titulo: Canario al 25 %
  texto: Ya hay tráfico para ver empeoramientos medios.
C50:
  titulo: Canario al 50 %
  texto: Las dos versiones reciben lo mismo. Es la comparación más precisa.
T:
  titulo: Todo el tráfico
  texto: La versión anterior se conserva lista para volver durante un tiempo.
R:
  concepto: reversion
```

### Cuatro reglas

1. **Compara con el control del mismo periodo, no con la semana pasada.** El libro de Google advierte de que comparar antes y después es arriesgado: el tiempo cambia muchas cosas. Un lunes de rebajas no se parece a un domingo.
2. **Reparte por conversación, no por mensaje.** Si cada mensaje se sortea, un cliente habla con dos agentes distintos en la misma charla. En la práctica, el grupo se calcula con una huella del identificador de la conversación; quien entra en el 5 % sigue dentro al pasar al 25 %.
3. **Un solo canario a la vez.** Google lo aconseja: si coinciden varios, no se sabe cuál causó el cambio.
4. **Pocas métricas, elegidas antes.** Para Nara: casos no resueltos según el evaluador, traspasos a una persona, acciones no permitidas, coste y p95. Con cincuenta métricas, alguna saldrá mal por azar.

### Cuánto tráfico hace falta

**Ejemplo resuelto.** La versión estable falla el 4 % de las veces. El canario lleva 200 conversaciones. El error típico de su tasa es √(0,04 × 0,96 / 200) = 0,0139: 1,4 puntos. Una versión que falla el 6 % está a solo 2 puntos; con 200 conversaciones apenas se distingue del azar.

La práctica lo mide con 1000 despliegues simulados por fila, 4000 conversaciones por escalón:

| La candidata falla el | Se revierte | Conversaciones expuestas (mediana) |
|---|---|---|
| 4 % (igual) | 0,3 % | 3200 |
| 6 % | 43,9 % | 3200 |
| 8 % | 99,8 % | 575 |
| 12 % | 100 % | 125 |

La lección es doble. El canario **para muy bien lo grave**: con un 12 % de fallos, la mitad de las veces bastan 125 conversaciones. Y **deja pasar lo leve**: una versión que falla el 6 %, un 50 % más que la estable, llega al final más de la mitad de las veces. Lo leve hay que buscarlo en las evaluaciones, con la comparación pareada del módulo 24, y en la vigilancia posterior del módulo 35. Tampoco ahí sale gratis: en la práctica del módulo 24, 200 casos detectan una diferencia de 11 puntos el 89 % de las veces. Para una de 2 puntos hacen falta muchos más, o casos elegidos donde se espera el cambio.

## Qué usar

| Situación | Usa |
|---|---|
| Cambio de modelo o de instrucciones con efecto en escrituras | Sombra y, después, canario |
| Agente que solo consulta | Canario directo |
| Poco tráfico: 50 conversaciones al día | Evaluaciones amplias y revisión a mano de las primeras; un canario tardaría semanas |
| Cambio que afecta a una acción irreversible | Sombra, y canario con aprobación humana de esa acción |
| Arreglo urgente de un fallo grave | Revertir primero; el arreglo sigue el camino normal |

## Error típico: mirar el total

El canario del 5 % falla el 20 % de las veces. En la gráfica general, eso suma un punto: nadie lo ve. El libro de Google usa ese mismo ejemplo para insistir en separar las métricas **por versión**. Sin la versión anotada en las trazas, el canario no sirve.

## Puntos clave

- La sombra enseña en qué cambia el comportamiento sin riesgo para el cliente, siempre que las escrituras estén simuladas.
- El canario mide resultados con una parte del tráfico y los compara con un control del mismo periodo.
- Reparte por conversación, con un canario a la vez y pocas métricas elegidas antes.
- Un canario pequeño detecta fallos graves, no diferencias leves.
- Separa las métricas por versión: en el total, un canario malo no se ve.

## Referencias

- Google SRE Workbook, [Canarying Releases](https://sre.google/workbook/canarying-releases/): definición, control, comparación antes y después, y *traffic teeing*.
- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), sobre cómo se complementan evaluaciones, pruebas A/B y vigilancia.
- En «Informática Básica»: [Estrategias de despliegue](/c/informatica-basica/modulo/30-ci-cd-y-gitops/04-estrategias-de-despliegue).
