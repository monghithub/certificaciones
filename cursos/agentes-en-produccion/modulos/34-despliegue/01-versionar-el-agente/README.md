# Versionar el agente entero

## Objetivos de aprendizaje

- **3.4.1** Versionar juntos instrucciones, modelo, herramientas y configuración.

## Qué es una versión

El martes, Nara empieza a aprobar devoluciones que antes pasaba a una persona. El repositorio no tiene ningún cambio desde el jueves. Después de dos horas aparece la causa: alguien retocó una frase de las instrucciones en el panel de administración.

El comportamiento de un agente no depende solo del código. Depende de cuatro piezas a la vez:

| Pieza | Ejemplo de cambio | Efecto posible |
|---|---|---|
| **Instrucciones** | Añadir «resuelve sin pedir ayuda» | Deja de mirar el límite de 200 € |
| **Modelo** | Pasar a una versión más reciente | Pide las herramientas en otro orden |
| **Herramientas** | Cambiar la descripción de un parámetro | El modelo rellena otro valor |
| **Configuración** | Bajar el máximo de pasos de 6 a 4 | Las devoluciones largas se cortan |

Una **versión del agente** es el conjunto cerrado de las cuatro. Si cambia una sola, es otra versión.

Van juntas porque **se influyen entre sí**. Unas instrucciones afinadas para un modelo pueden funcionar peor con otro. La evaluación que aprobó la versión 12 aprobó esa combinación, no cada pieza por separado. Mezclar las instrucciones de la 12 con el modelo de la 13 da algo que nadie ha evaluado.

```mermaid
flowchart LR
    subgraph REP["🗂️ <b>Repositorio</b>"]
        I["📜 <b>Instrucciones</b>"]
        M["🧠 <b>Modelo</b><br/>identificador fijo"]
        H["🔧 <b>Herramientas</b><br/>nombre, descripción, esquema"]
        C["⚙️ <b>Configuración</b><br/>límites, temperatura"]
    end
    V["🏷️ <b>Versión</b><br/>huella 0af103f572"]
    E["🧪 <b>Evaluación</b><br/>aprueba esta huella"]
    D["🚀 <b>Despliegue</b><br/>de esta huella"]
    T["🧵 <b>Trazas</b><br/>con la huella anotada"]
    I --> V
    M --> V
    H --> V
    C --> V
    V --> E --> D --> T
    class I,M,H,C dato
    class V decision
    class E proceso
    class D accion
    class T dato
```

```nodos
REP:
  titulo: Todo en el repositorio
  texto: Las cuatro piezas pasan por la misma revisión que el código. No hay ningún panel que las cambie en caliente.
I:
  titulo: Instrucciones
  texto: Incluye las plantillas y los ejemplos que se insertan en ellas.
M:
  titulo: Modelo
  texto: Un identificador que siempre apunte a los mismos pesos, no un nombre que avance solo.
H:
  titulo: Herramientas
  texto: La descripción y el esquema forman parte del texto que lee el modelo. Cambiarlos cambia su comportamiento.
C:
  titulo: Configuración
  texto: Temperatura, máximo de pasos y de tokens, reglas de enrutado y modelo de reserva.
V:
  concepto: version-del-agente
E:
  concepto: puerta-de-calidad
D:
  titulo: Despliegue
  texto: Se despliega la misma huella que se evaluó, sin reconstruirla a partir de sus piezas.
T:
  titulo: Trazas con versión
  texto: Sin ella no se pueden comparar dos versiones en producción ni saber cuál causó un fallo.
```

## La huella

Un número como «v12» lo pone una persona y puede equivocarse. Una **huella** (*hash*) se calcula a partir del contenido: si cambia una coma, cambia la huella. En la práctica se juntan las cuatro piezas en un JSON con las claves ordenadas y se aplica SHA-256. La versión estable es `0af103f572`; con una frase más en las instrucciones pasa a `4c698157eb`.

Usa las dos cosas: el número para hablar y la huella para comprobar. Si la huella que corre en producción no es la que se evaluó, el despliegue está mal.

## Fijar el modelo

Hay nombres de modelo que apuntan siempre a lo mismo y otros que avanzan solos. Depende del proveedor:

- **Anthropic** (consultado el 2027-01-02): cada identificador corresponde a una versión fija. Para algunos modelos anteriores existen además alias cortos que apuntan a la copia fechada más reciente. En producción conviene el identificador, no el alias.
- **Ollama**: una etiqueta como `qwen3:1.7b` es un nombre. La lista de modelos devuelve también un resumen SHA-256 del contenido; es lo que identifica lo que tienes instalado.

Un identificador fijo tampoco es eterno: los proveedores retiran modelos. Apunta la fecha de retirada en el calendario y trata el cambio como una versión nueva, con su evaluación. Y recuerda que el servicio que ejecuta los pesos también cambia. Anthropic publicó en 2025 el análisis de un periodo de respuestas peores y lo atribuyó a tres fallos de su infraestructura.

## Lo que queda fuera de la versión

- **Los datos:** pedidos, existencias. Cambian a cada momento y no son una versión.
- **El contenido que consulta**, como el texto de las políticas. Cambia el resultado sin cambiar el agente. Guárdalo con fecha y anótala en la traza, para poder explicar por qué dos respuestas difieren.
- **La memoria de cada cliente.** Anota con qué versión se escribió.

## Dónde se guarda cada cosa

| Opción | A favor | En contra |
|---|---|---|
| **Todo en el repositorio** | Una revisión, un historial, una versión | Cambiar una frase exige un despliegue |
| **Instrucciones en un registro externo**, con versiones inmutables | Quien no programa puede proponer cambios | Hay que fijar en el código qué versión se usa |
| **Editables en un panel en vivo** | Cambio inmediato | Sin evaluación ni reversión: no en producción |

Empieza por la primera. Si el equipo de atención al cliente quiere editar las instrucciones, usa la segunda: su cambio crea una propuesta que pasa por las mismas evaluaciones, y no llega a producción por guardarla.

## Error típico: «es solo una frase»

Un cambio en las instrucciones parece menos arriesgado que uno de código y se salta la revisión. Es al contrario: un error de código suele fallar de forma visible, y una frase cambia decisiones sin que nada falle. El mismo camino para todos: propuesta, evaluación, sombra o canario y despliegue.

Conviene también **cambiar una sola pieza cada vez**. Si se cambian a la vez el modelo y las instrucciones y los resultados empeoran, no se sabe por cuál. Cuando haya que cambiar las dos, porque el modelo nuevo pide otras instrucciones, evalúa primero la combinación y despliega como una sola versión.

## Puntos clave

- Una versión reúne instrucciones, modelo, herramientas y configuración. Cambiar una crea otra versión.
- Se evalúa la combinación; no mezcles piezas de versiones distintas.
- Una huella calculada del contenido demuestra que se despliega lo que se evaluó.
- Usa identificadores de modelo fijos y prepara el cambio antes de que los retiren.
- Anota la versión en cada traza y en cada punto de control.
- Las instrucciones pasan por el mismo camino que el código.

## Referencias

- Anthropic, [Model IDs and versioning](https://docs.anthropic.com/en/docs/about-claude/models/model-ids-and-versions) (consultado el 2027-01-02).
- Ollama, [List models](https://docs.ollama.com/api/tags), con el resumen del contenido (consultado el 2027-01-02).
- Anthropic, [A postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues), septiembre de 2025.
- Google SRE Workbook, [Canarying Releases](https://sre.google/workbook/canarying-releases/), principios de la ingeniería de versiones.
