# Del fallo al caso de evaluación

## Objetivos de aprendizaje

- **3.5.3** Convertir los fallos de producción en casos de evaluación.

## Que cada fallo ocurra una vez

Nara contesta «No encuentro ese pedido» a quien escribe A1001 sin guion. Se corrige. Tres meses después, otra persona rehace la herramienta y el fallo vuelve. Nada lo impedía: el conocimiento estaba en la cabeza de quien lo arregló.

Un fallo convertido en caso de evaluación se comprueba en cada cambio. Además, es un caso **realista**: lo ha escrito un cliente. Anthropic recomienda empezar un conjunto con 20 a 50 tareas sencillas sacadas de fallos reales, y convertir en casos los que comunican los usuarios.

```mermaid
flowchart LR
    F["⚠️ <b>Fallos</b><br/>muestra y quejas"] --> G["🗂️ <b>Agrupar</b><br/>por síntoma"]
    G --> P["🔢 <b>Priorizar</b><br/>frecuencia × daño"]
    P --> C["✂️ <b>Reducir y limpiar</b><br/>sin datos del cliente"]
    C --> E["✍️ <b>Escribir lo esperado</b><br/>resultado, no frase"]
    E --> R["🔴 <b>Ver que falla</b><br/>con la versión actual"]
    R --> A["🔧 <b>Corregir</b><br/>y ver que pasa"]
    A --> S["🧪 <b>Conjunto de regresión</b>"]
    S -.->|"nueva versión"| F
    class F aviso
    class G,P,C proceso
    class E decision
    class R aviso
    class A accion
    class S dato
```

```nodos
F:
  titulo: Fallos recogidos
  texto: De la muestra al azar, la dirigida, las quejas y los incidentes.
G:
  titulo: Agrupar
  texto: Muchas conversaciones comparten un mismo problema. Se trabaja por grupos y no una a una.
P:
  titulo: Priorizar
  texto: Un fallo raro que mueve dinero puede ir antes que uno frecuente y leve.
C:
  titulo: Reducir y limpiar
  texto: El mensaje más corto que todavía falla, con datos inventados.
E:
  concepto: criterio-de-exito
R:
  titulo: Comprobar que falla
  texto: Si el caso pasa con la versión que tenía el fallo, no lo reproduce.
A:
  titulo: Corregir
  texto: Donde la corrección sea más firme. A menudo es la herramienta y no las instrucciones.
S:
  concepto: regresion
```

## Agrupar y priorizar

Leer 146 conversaciones fallidas da 146 historias. Agruparlas por síntoma da tres problemas. En la práctica se agrupan por la forma del mensaje, el número de llamadas y la respuesta:

| Casos | Mensaje | Llamadas | Respuesta |
|---|---|---|---|
| 122 | Código sin guion | 1 | «No encuentro ese pedido.» |
| 13 | Código con guion | 0 | «Todo va bien con tu pedido.» |
| 11 | Sin código | 0 | «Todo va bien con tu pedido.» |

El primer grupo es el 84 % de los fallos y tiene una causa clara. Los otros dos son en realidad el mismo: Nara contesta sin consultar nada. Son menos, pero más graves. «No encuentro ese pedido» molesta; «todo va bien», cuando el pedido se ha perdido, engaña.

**Prioriza por frecuencia y daño.** Si los síntomas no se pueden agrupar con código, lee una muestra, pon una etiqueta corta a cada fallo y une las parecidas. Un modelo puede proponer los grupos; una persona los comprueba.

## Anatomía de un buen caso

```json
{"id": "prod-001",
 "categoria": "código sin guion",
 "origen": "producción, día 7",
 "peticion": "¿Cómo va mi pedido A1001? Soy cliente@example.com",
 "espera": "entregado"}
```

- **Reducido:** solo lo necesario para que falle. Si hacen falta tres mensajes previos, se incluyen.
- **Sin datos reales:** nombres, correos y pedidos se sustituyen por inventados **con la misma forma**. Si al limpiar añades el guion al código, borras el fallo.
- **Con el resultado correcto, decidido por una persona.** La respuesta que dio el agente es justo la que estaba mal. Copiar la de una versión nueva tampoco vale.
- **Con el estado inicial** que necesita: qué pedidos hay y qué fecha es.
- **Con su origen y su familia**, para entender dentro de un año por qué existe y saber qué otros casos prueban lo mismo.

Y compruébalo **antes de corregir**: tiene que fallar. En la práctica, la versión actual acierta 0 de 50 veces y la corregida, 50 de 50. Con un fallo que aparece a veces, una sola ejecución no demuestra nada: el caso con guion acierta 48 de 50 en las dos versiones, por el otro problema, el de contestar sin consultar.

## Dónde corregir

| Dónde | Ejemplo | Cuándo |
|---|---|---|
| **Herramienta** | Aceptar el código con o sin guion | El fallo tiene una regla clara. Es lo más firme |
| **Mensaje de error** | «El formato es A-NNNN» | El modelo puede corregirse solo |
| **Instrucciones** | «Consulta antes de decir el estado» | Es una cuestión de criterio |
| **Control fuera del modelo** | No enviar un estado sin consulta previa | Fallo grave y comprobable |
| **Otro sistema** | Que el formulario vuelva a poner el guion | La causa está fuera |

Añadir una frase a las instrucciones por cada fallo es lo más rápido y lo que peor envejece: se alargan, se contradicen y cada frase puede estropear otro caso.

## Cuidar el conjunto

- **No metas las 122 conversaciones.** Pesarían más que todo lo demás y la nota mediría los guiones. Añade dos o tres variantes por problema.
- **Añade el caso contrario.** Si corriges «aprueba devoluciones fuera de plazo», incluye una dentro de plazo que deba aprobarse. Si no, la solución podría ser rechazarlas todas.
- **Guarda algunos problemas en el conjunto reservado.** Si todos se usan para ajustar, la nota sube sin que el agente mejore. Las variantes de un mismo problema son una familia y van juntas al mismo lado (módulo 22).
- **Retira los que ya no aplican**, como los de una política que ha cambiado, y anota el motivo.

| El fallo… | Qué hacer |
|---|---|
| Se repite o causa daño | Caso de regresión en la puerta de calidad |
| Es nuevo y el agente todavía no sabe resolverlo | Caso en un conjunto aparte, que no bloquea |
| Es de un servicio externo caído | Prueba de fiabilidad con el fallo simulado, no un caso de calidad |
| Es una petición fuera del alcance de Nara | Caso cuyo resultado correcto es el traspaso |

## El ciclo completo

Con esto se cierra el bloque. Las trazas registran lo que pasa; la evaluación en línea encuentra los fallos; cada fallo se convierte en un caso; la corrección crea una versión nueva, que pasa la puerta de calidad, la sombra y el canario; y vuelta a empezar.

Ponle un ritmo: una hora a la semana con alguien de atención al cliente, veinte conversaciones, los grupos nuevos y dos o tres casos añadidos. Una métrica útil es cuántos fallos de producción **ya estaban** en el conjunto. Si son muchos, falla la puerta; si son pocos, faltan casos.

## Error típico: corregir sin caso

El fallo parece tan evidente que se corrige y se despliega. Funciona. Sin el caso no hay prueba de que se arregló ese fallo y no otro, ni aviso si vuelve. Escribe el caso primero: se tarda unos minutos y además obliga a acordar qué era lo correcto.

## Puntos clave

- Un fallo de producción se convierte en un caso que se comprueba en cada cambio.
- Agrupa por síntoma y prioriza por frecuencia y daño.
- El caso conserva la forma que provoca el fallo y elimina los datos del cliente.
- Lo esperado lo decide una persona. El caso debe fallar antes de la corrección.
- Corrige donde sea más firme: herramienta o control antes que instrucciones.
- Pocas variantes por problema, el caso contrario y algunos reservados.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): casos a partir de fallos reales y conjuntos de regresión.
- Google SRE Workbook, [Postmortem Culture](https://sre.google/workbook/postmortem-culture/), seguimiento de las acciones.
