# Versionar y mantener los casos

## Objetivos de aprendizaje

- **2.2.3** Versionar los casos y evitar que se filtren o queden obsoletos.

## Un resultado sin versión no se puede comparar

«La versión 7 acierta el 88 % y la 6 acertaba el 91 %.» ¿Ha empeorado el agente? Depende. Si entre medias se añadieron diez casos difíciles, puede haber mejorado. Dos tasas solo se comparan si salen de **los mismos casos y los mismos evaluadores**.

Versionar el conjunto significa poder decir con qué casos exactos se obtuvo cada resultado. Hay dos piezas:

- **Los casos viven en el repositorio**, en ficheros de texto, junto al agente. Los cambios se revisan como el código.
- **Cada resultado guarda la huella del conjunto.** En la práctica es un SHA-256 del contenido ordenado: si cambia un caso, cambia la huella; si solo cambia el orden, no.

Junto al resultado se apunta todo lo que influye en él:

| Dato | Ejemplo |
|---|---|
| Huella del conjunto | `4116165e2766` |
| Versión de los evaluadores | El commit del repositorio |
| Versión del agente | Modelo, instrucciones y herramientas |
| Número de intentos por caso | 3 |
| Fecha | 2027-01-02 |

Cuando el conjunto cambia, se vuelve a ejecutar **la versión actual del agente** con los casos nuevos antes de evaluar la candidata. Esa es la nueva línea de base.

## La vida de un caso

```mermaid
flowchart LR
    N["🆕 <b>Propuesto</b><br/>de un fallo o requisito"] --> V["✅ <b>Vigente</b><br/>cuenta en la tasa"]
    V -->|la política cambia| C["✏️ <b>Corregido</b><br/>nueva versión"]
    C --> V
    V -->|acierta desde hace meses| G["🛡️ <b>De regresión</b><br/>vigila que no se rompa"]
    V -->|ya no existe esa función| X["🗄️ <b>Retirado</b><br/>con fecha y motivo"]
    V -->|se ha filtrado| D["⚠️ <b>Solo desarrollo</b><br/>deja la reserva"]
    class N,V dato
    class C proceso
    class G accion
    class X,D aviso
```

```nodos
N:
  titulo: Propuesto
  texto: Lo revisa otra persona antes de contar. Debe tener criterio, motivo y solución de referencia.
  seccion: 22-conjuntos-de-casos/01-crear-casos
V:
  titulo: Vigente
  texto: Forma parte del conjunto. Cualquier cambio en él cambia la huella.
C:
  titulo: Corregido
  texto: Cambia el resultado esperado porque ha cambiado la regla, no porque el agente falle.
G:
  titulo: Caso de regresión
  texto: El agente lo resuelve casi todas las veces. Ya no mide mejoras, pero avisa si algo se estropea.
  seccion: 25-puertas-de-calidad/02-umbrales-y-regresiones
X:
  titulo: Retirado
  texto: Se marca como retirado y se explica por qué. Borrarlo sin más impide entender los resultados antiguos.
D:
  concepto: contaminacion-de-casos
```

## Cómo se filtran los casos

La **contaminación** ocurre cuando el agente ha visto el examen. No hace falta que nadie haga trampas; estas son las vías más corrientes:

1. **Ejemplos en las instrucciones.** Un caso falla, alguien copia esa conversación como ejemplo para el modelo y el caso pasa. Ha mejorado el caso, no el agente.
2. **Base de conocimiento.** Los documentos de prueba, con sus respuestas, acaban en la misma carpeta que indexa el buscador de Nara.
3. **Memoria entre intentos.** El agente guarda notas y el segundo intento lee la solución del primero. Anthropic cuenta que en evaluaciones internas observó a Claude ganar ventaja leyendo el historial de Git de intentos anteriores.
4. **Ajuste del modelo** (*fine-tuning*) con conversaciones entre las que están los casos.
5. **Publicación.** Un conjunto colgado en internet puede acabar en los datos de entrenamiento de modelos futuros.

Las defensas correspondientes:

| Vía | Defensa |
|---|---|
| Ejemplos en las instrucciones | Comprobación automática de que ningún caso reservado se parece a los ejemplos |
| Base de conocimiento | Casos fuera de las carpetas que se indexan |
| Memoria | Entorno limpio en cada intento |
| Ajuste del modelo | Excluir por familia, no por texto exacto |
| Publicación | Reserva en un repositorio privado y casos nuevos cada cierto tiempo |

Una subida brusca y solo en unos pocos casos es una señal para buscar una filtración. Otra es que el agente acierte un caso y falle la misma petición con otro pedido y otras palabras.

## Cómo quedan obsoletos

Un caso envejece cuando el mundo cambia y él no. Tienda Alameda amplía el plazo de devolución de 30 a 60 días. El caso «31 días, debe rechazarse» ahora **castiga al agente que lo hace bien**. Si además hay una puerta que bloquea, el equipo no podrá desplegar la versión correcta.

Tres hábitos lo evitan:

- **Enlaza cada caso con la regla que comprueba.** Al cambiar la política de devoluciones, una búsqueda por «devoluciones» da la lista de casos que hay que revisar.
- **Calcula las fechas, no las escribas.** «Entregado hace 31 días» se construye respecto al reloj simulado. Una fecha fija caduca sola.
- **Revisa el conjunto con un calendario.** Mira los casos que nunca fallan, los que siempre fallan y las categorías que han crecido en producción y no en el conjunto.

Los casos que aciertan siempre no se tiran. Anthropic propone que pasen de medir capacidad a formar la batería de regresión. La que se queda sin dificultad es la parte que mide mejoras, y hay que alimentarla con casos nuevos.

## Cuándo hacer qué

| Situación | Decisión |
|---|---|
| El agente falla y el caso sigue siendo correcto | No toques el caso |
| El caso esperaba algo que la política ya no dice | Corrige el caso, cambia la versión y vuelve a medir la línea de base |
| La función se ha eliminado | Retira el caso con fecha y motivo |
| Un caso reservado ha aparecido en las instrucciones | Pásalo a desarrollo y repón la reserva con otra familia |
| Necesitas comparar con resultados de hace un año | Recupera el conjunto antiguo por su huella y ejecuta con él las dos versiones |

**Cuándo no congelar el conjunto:** durante las primeras semanas, cuando cada día aparecen casos nuevos. En su lugar, deja que crezca y ejecuta siempre las dos versiones que compares con el conjunto del día.

## El error típico

**Cambiar el caso para que pase.** El agente responde «45 días», el caso espera «30 días» y alguien actualiza el caso sin preguntar si la política cambió. La regla que lo evita: un cambio en el resultado esperado necesita una razón **externa al agente**, y se revisa aparte del cambio del agente. Si los dos van en el mismo cambio, quien lo revisa no puede saber cuál arregla a cuál.

## Puntos clave

- Dos tasas solo se comparan si comparten casos y evaluadores; guarda la huella del conjunto con cada resultado.
- Al cambiar los casos se vuelve a medir la línea de base.
- Las filtraciones más corrientes son los ejemplos en las instrucciones, la base de conocimiento y la memoria.
- Un caso obsoleto castiga al agente que acierta. Enlaza cada caso con su regla.
- Retira con fecha y motivo; no borres.
- El resultado esperado solo cambia por una razón externa al agente.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), pasos 4, 7 y 8 (consultado el 2027-01-02).
- Yang y otros, [Rethinking Benchmark and Contamination for Language Models with Rephrased Samples](https://arxiv.org/abs/2311.04850), 2023.
- En «Informática Básica»: [del notebook a producción](/c/informatica-basica/modulo/47-machine-learning/05-del-notebook-a-produccion).
