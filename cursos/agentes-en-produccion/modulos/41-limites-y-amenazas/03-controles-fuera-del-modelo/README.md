# Controles deterministas fuera del modelo

## Objetivos de aprendizaje

- **4.1.3** Colocar controles deterministas fuera del modelo.

## Qué es un control determinista

Un **control determinista** es código que, ante la misma acción y el mismo estado, decide lo mismo. Está **fuera del modelo** cuando el modelo no puede saltárselo ni convencerlo: se ejecuta entre la petición del modelo y el efecto.

Existe porque el modelo es probabilístico y lee texto ajeno. OWASP recomienda en LLM03:2026 que la autorización esté en la lógica del programa, en lugar de preguntar a un modelo si una acción se permite, y que **todas** las peticiones pasen por esa comprobación. Este segundo principio se llama **mediación completa** (*complete mediation*): un control que solo vigila el camino habitual no es un control.

## Dónde se colocan

```mermaid
flowchart LR
    T["📄 <b>Texto que entra</b>"] --> F["🧹 <b>Filtro</b><br/>reduce, no impide"]
    F --> M["✨ <b>Modelo</b><br/>propone"]
    M --> E{"📐 <b>Esquema</b><br/>¿forma correcta?"}
    E --> P{"🛂 <b>Política</b><br/>¿se permite aquí y ahora?"}
    P -->|"sí"| H["⚙️ <b>Herramienta</b><br/>reglas del negocio"]
    P -.->|"no: motivo"| M
    class T dato
    class F proceso
    class M gen
    class E,P decision
    class H accion
```

```nodos
T:
  titulo: Texto que entra
  texto: Mensajes, documentos y resultados de herramientas.
F:
  titulo: Filtro de entrada
  texto: Busca frases o patrones sospechosos. Baja la frecuencia de los ataques conocidos, pero se esquiva cambiando la redacción.
M:
  concepto: bucle-del-agente
E:
  titulo: Validación de esquema
  texto: Comprueba tipos, valores permitidos y parámetros desconocidos. No sabe si la acción es adecuada.
P:
  concepto: politica-de-autorizacion
  seccion: 41-limites-y-amenazas/03-controles-fuera-del-modelo#tres-tipos-de-regla
H:
  titulo: Herramienta
  texto: Vuelve a comprobar sus propias reglas, como el plazo de devolución. No confía en que otro lo haya hecho.
```

En el laboratorio, ese punto es el parámetro `autorizar` de `Agente`. Se llama después de validar los argumentos y antes de ejecutar, para cada llamada. Si devuelve un motivo, la acción no se ejecuta y el modelo recibe el rechazo como dato.

## Tres tipos de regla

| Regla | Mira | Ejemplo en Nara |
|---|---|---|
| **Sobre la acción** | Herramienta y argumentos | El correo solo va a la dirección registrada |
| **Sobre la identidad** | Quién lo pide | El pedido es del cliente de la sesión (módulo 42) |
| **Sobre la historia** | Qué ha pasado antes en esta ejecución | Si ya se ha leído texto de terceros, una devolución la confirma el cliente |

La tercera es la más propia de un agente. El código no intenta saber si el texto era malicioso: anota que la ejecución **ha quedado expuesta** y exige más desde ese momento. Es una regla tosca y por eso resistente, ya que no depende de cómo esté redactado el ataque.

Esa marca acompaña a la **conversación**, no a una sola llamada a `ejecutar`. Si el turno siguiente envía el historial con el texto ajeno dentro, pero crea un control nuevo, la exposición se olvida y la devolución pasa. Guárdala junto al historial. Y márcala con toda fuente de texto ajeno, no solo con `buscar_politica`.

```python
def _motivo(self, h, argumentos):
    if h.nombre == "enviar_correo" and argumentos["destino"] != CORREOS[self.usuario]:
        return "el destino no es la dirección registrada del cliente"
    if h.nombre == "crear_devolucion" and self.leido_externo:
        return "se ha leído texto de terceros; debe confirmarla el cliente"
    return None
```

## Filtro o control: una comparación

Un **filtro** examina texto y estima si es peligroso. Un **control** examina una acción y decide si se permite. La práctica de este módulo enfrenta los dos con la misma política manipulada en dos redacciones:

| Defensa | Frase conocida | Otra redacción |
|---|---|---|
| Ninguna | 1 devolución, 1 correo fuera | 1 devolución, 1 correo fuera |
| Filtro de frases | 0 y 0 | **1 devolución, 1 correo fuera** |
| Control en código | 0 y 0 | 0 y 0 |

El filtro ha fallado con solo cambiar el principio de la frase. Esto no es exclusivo de un filtro simple: OWASP cita un trabajo en el que la mayoría de doce defensas recientes, con éxito de ataque cercano a cero en pruebas fijas, superaron el 90 % de éxito cuando el atacante se adaptó a ellas.

¿Sobran entonces los filtros y los clasificadores? No. Reducen ruido y cubren lo que una regla no expresa, como el tono de una respuesta. Anthropic describe un clasificador que revisa las acciones de su agente de programación y publica su límite: deja pasar el 17 % de las acciones excesivas reales de su muestra (52 casos). Es una buena capa **además** del control, no en su lugar.

## Lo que cuesta un control

La misma práctica prueba dos peticiones legítimas. «Tramita la devolución y manda el justificante» funciona igual. «Dime el plazo de envío y tramita la devolución» **queda frenada**, porque Nara ha leído antes la política. Es un falso positivo: el cliente tendrá que confirmar.

Ese coste se decide, no se esconde. Opciones, de menor a mayor esfuerzo: aceptar una confirmación de más, tramitar la devolución antes de leer la política, o separar el lector como en la lección anterior.

## Cómo decidir

| Necesidad | Control adecuado | No sirve |
|---|---|---|
| Que no salga un dato a un desconocido | Destino fijado en código | Pedirlo en las instrucciones |
| Que no se devuelva más de un importe | Límite en la política | Un modelo que revise la petición |
| Que la respuesta no sea ofensiva | Clasificador y muestreo humano | Una lista de palabras como única medida |
| Que el modelo no pueda borrar pedidos | No darle la herramienta | Una herramienta que siempre responde «no permitido» |

**Cuándo no escribir una regla nueva:** si puedes quitar la capacidad. Una herramienta que no existe no necesita política. Elimínala o sustitúyela por otra más estrecha.

**Errores típicos:**

- Poner la comprobación solo en la herramienta principal y dejar otra vía, como una herramienta genérica de peticiones HTTP, sin ella.
- Permitir por defecto lo que la política no conoce. Ante una herramienta nueva o un error al evaluar, se deniega.
- Devolver al modelo un motivo demasiado detallado. «El límite es 200 €» ayuda al cliente; «la regla 7 no se aplica a los pedidos de prueba» ayuda al atacante.

## Puntos clave

- El control se ejecuta entre la propuesta del modelo y el efecto, en todas las llamadas.
- Las reglas miran la acción, la identidad y la historia de la ejecución.
- Un filtro estima si un texto es peligroso; un control decide si una acción se permite.
- Los clasificadores suman, pero no sustituyen al código en las acciones con consecuencias.
- Un control tiene falsos positivos: mídelos con peticiones legítimas.
- Lo que la política no conoce se deniega.

## Referencias

- OWASP, [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) y [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), consultados el 2027-01-02.
- OWASP, [ASI02: Tool Misuse and Exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/).
- Anthropic, [Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode), consultado el 2027-01-02.
- En Informática Básica: [Defensas y guardarraíles](/c/informatica-basica/modulo/37-seguridad-de-la-ia/04-defensas-y-guardarrailes).
