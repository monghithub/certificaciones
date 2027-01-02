# Evaluar el tráfico real

## Objetivos de aprendizaje

- **3.5.1** Evaluar muestras de tráfico real y detectar desviaciones.

## Aprobar no es para siempre

Nara lleva un mes sin cambios y sus casos de evaluación siguen en verde. Sin embargo, desde el lunes, uno de cada cinco clientes recibe una respuesta equivocada. Nadie ha tocado el agente: ha cambiado el formulario de la web, que ahora escribe los códigos de pedido sin guion.

Los casos de prueba responden a «¿funciona con lo que conocemos?». Falta otra pregunta: «¿funciona con lo que está llegando?». La contesta la **evaluación en línea** (*online evaluation*): puntuar de forma continua una muestra de las ejecuciones reales.

| | Casos de evaluación | Evaluación en línea |
|---|---|---|
| Cuándo | Antes de desplegar | Después, de forma continua |
| Entradas | Elegidas por el equipo | Las que llegan |
| Respuesta correcta | Escrita de antemano | Casi nunca se conoce |
| Sirve para | Impedir que salga un fallo conocido | Descubrir uno desconocido |
| Punto débil | No ve lo que nadie imaginó | El cliente ya lo ha sufrido |

Ninguna sustituye a la otra. Anthropic describe la vigilancia en producción igual: muestra el comportamiento real y detecta cambios que las pruebas no ven, pero llega tarde y no trae la solución correcta para comparar.

## Cómo puntuar sin saber la respuesta

- **Comprobaciones con código.** ¿Coincide el estado que dijo Nara con el que devolvió la herramienta? ¿Hizo alguna llamada antes de afirmar un dato? ¿Superó el límite de importe? Son baratas: pásalas a **todas** las ejecuciones.
- **Modelo juez con rúbrica**, calibrado con personas (módulo 23). Cuesta dinero en cada uso: pásalo a una muestra.
- **Señales del cliente.** Vuelve a escribir en una hora, pide una persona, pulsa «no me ha servido». Son reales, pero escasas y sesgadas.
- **Lectura por personas.** Veinte conversaciones a la semana. Es lo único que descubre problemas para los que aún no hay comprobación.

El resultado se guarda junto a la traza. OpenTelemetry define para ello el evento `gen_ai.evaluation.result`, con el nombre de la evaluación, la puntuación, la etiqueta y la explicación. Su estado es «Development»: puede cambiar.

## Qué muestra tomar

```mermaid
flowchart LR
    T["📥 <b>Todo el tráfico</b>"] --> A["🎲 <b>Muestra al azar</b><br/>20 %"]
    T --> D["🎯 <b>Muestra dirigida</b><br/>quejas, errores, importes altos"]
    A --> E["⚖️ <b>Evaluadores</b>"]
    D --> E
    E -->|"del azar"| TASA["📈 <b>Tasa de fallo</b><br/>18,2 %"]
    E -->|"de las dos"| F["🔎 <b>Fallos concretos</b><br/>para agrupar"]
    A --> R["📐 <b>Reparto de hoy<br/>frente a la referencia</b>"]
    R --> AV["🔔 <b>Aviso de desviación</b>"]
    class T,A,D dato
    class E decision
    class TASA,F,R proceso
    class AV aviso
```

```nodos
T:
  titulo: Todo el tráfico
  texto: Con comprobaciones de código en cada ejecución, porque son baratas.
A:
  titulo: Muestra al azar
  texto: Cada conversación tiene la misma probabilidad de entrar. Es la que permite estimar la tasa de fallo.
D:
  titulo: Muestra dirigida
  texto: Busca donde es más probable que haya fallos. No sirve para calcular porcentajes.
E:
  concepto: evaluacion-en-linea
TASA:
  titulo: Tasa de fallo
  texto: Solo con la muestra al azar y con su margen de error.
F:
  titulo: Fallos concretos
  texto: La materia prima de los casos de evaluación nuevos.
R:
  titulo: Comparación de repartos
  texto: Qué proporción hay de cada tipo de mensaje, hoy y en el periodo de referencia.
AV:
  concepto: desviacion
```

Hacen falta las dos. En la práctica, el 19,5 % del tráfico afectado falla. La muestra al azar estima un 18,2 %; las conversaciones con queja, un 73,9 %. Las quejas encuentran fallos muy deprisa y mienten sobre cuántos hay.

**El margen importa.** Con 380 conversaciones y un 18,2 % de fallos, el error típico es √(0,182 × 0,818 / 380) = 0,020. El intervalo al 95 % va, más o menos, del 14,3 al 22,1 %, y contiene el valor real. Con 50 conversaciones, el margen sería de casi 11 puntos.

## Detectar la desviación

Una **desviación** (*drift*) es un cambio respecto a un periodo de referencia sin que nadie haya desplegado nada. Puede estar en tres sitios:

| Dónde | Ejemplo | Cómo se ve |
|---|---|---|
| **Entradas** | Códigos sin guion, un producto nuevo, otro idioma | Reparto de temas y formatos |
| **Comportamiento** | Más llamadas por tarea, más traspasos | Métricas de las trazas |
| **Resultado** | Menos casos resueltos | Puntuación de los evaluadores |

Vigilar las entradas tiene una ventaja: no necesita evaluador y puede avisar antes que las quejas.

**Ejemplo resuelto.** En la referencia, el 60 % de los mensajes lleva un código con guion, el 40 % no lleva código y ninguno lo trae sin guion. Hoy son 42, 40 y 18 %. La distancia entre los dos repartos es la mitad de la suma de las diferencias: (18 + 0 + 18) / 2 = 18 %, es decir, 0,18. Cero significa iguales; uno, que no comparten nada.

¿Es mucho 0,18? Una muestra pequeña nunca sale igual a la referencia. La práctica calcula el límite así: sortea 1000 veces cien mensajes de la propia referencia y mira cuánto se separan por azar. Solo 1 de cada 100 sorteos supera 0,114. Los días normales dan 0,013 y 0,026; el del cambio, 0,202.

Una desviación **no es un fallo**. En rebajas suben las preguntas de devoluciones y Nara puede atenderlas bien. El aviso dice «mira esto», no «revierte».

## Qué vigilar y con qué reacción

| Señal | Reacción |
|---|---|
| Comprobación de una línea roja incumplida | Incidente, con un solo caso |
| Tasa de fallo por encima del objetivo, con su margen | Incidente o reversión, si hubo un despliegue |
| Desviación de entradas, calidad igual | Leer 20 conversaciones del grupo nuevo |
| El juez puntúa distinto que las personas | Recalibrar el juez antes de fiarse de la gráfica |

## Privacidad

La evaluación en línea lee conversaciones de personas. Aplica lo del módulo 31: datos enmascarados, acceso limitado, plazo de conservación y un aviso al cliente. Si el juez es un servicio externo, la conversación sale de tu sistema; revisa si puedes enviarla.

## Error típico: fiarse de los pulgares

El panel muestra un 92 % de valoraciones positivas. Solo valora el 3 % de los clientes, y quien recibió un dato falso creíble también pulsó «útil»: no sabía que era falso. La opinión mide satisfacción, no acierto. Úsala para encontrar conversaciones que leer, no como tasa de calidad.

## Puntos clave

- Los casos de evaluación prueban lo conocido; la evaluación en línea descubre lo que no se previó.
- Comprobaciones de código a todo, juez a una muestra y lectura humana cada semana.
- La muestra al azar mide la tasa; la dirigida encuentra fallos. No las mezcles en un porcentaje.
- Compara el reparto de hoy con una referencia y con lo que se separaría por azar.
- Una desviación es un aviso para mirar, no una prueba de fallo.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), comparación de métodos.
- OpenTelemetry, [Evento de resultado de evaluación](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/evaluation.md) (estado «Development»; consultado el 2027-01-02).
- En «Informática Básica»: [Evaluar bien un modelo](/c/informatica-basica/modulo/47-machine-learning/04-evaluar-bien) y [Del notebook a producción](/c/informatica-basica/modulo/47-machine-learning/05-del-notebook-a-produccion).
