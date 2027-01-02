# Impacto y reversibilidad

## Objetivos de aprendizaje

- **4.3.1** Clasificar las acciones por impacto y reversibilidad.

## Dos preguntas sobre cada acción

- **Impacto:** si sale mal, ¿cuánto daño hace y a cuántas personas?
- **Reversibilidad** (*reversibility*): ¿se puede deshacer del todo, con qué esfuerzo y en cuánto tiempo?

La clasificación existe porque la atención de las personas es limitada. Si Nara pidiera permiso para todo, nadie leería las peticiones. Si no lo pidiera nunca, una devolución de 310 € equivocada saldría sola. Hay que decidir **qué acciones merecen que alguien mire antes**.

OWASP propone en LLM03:2026 una aplicación gradual (registrar, avisar, bloquear o elevar): lo de bajas consecuencias o fácil de deshacer se aprueba solo, y lo grave o irreversible va a una persona. Su ejemplo es cercano al nuestro: un reembolso como saldo en la tienda, que se puede recuperar, frente a un pago externo, que no.

## La matriz

| | Reversible | Irreversible o difícil de deshacer |
|---|---|---|
| **Impacto bajo** | Automática y registrada | Automática con confirmación del cliente |
| **Impacto alto** | Automática con aviso y plazo para deshacer, o aprobación | **Aprobación humana antes** |

## Las acciones de Nara

| Acción | Impacto | ¿Se deshace? | Tratamiento |
|---|---|---|---|
| Consultar un pedido propio | Bajo | No cambia nada | Automática |
| Crear una devolución de 45 € | Bajo | Sí, se anula antes de la recogida | Automática, registrada |
| Crear una devolución de 310 € | Alto | Sí, pero con gestión manual | Aprobación |
| Enviar un correo al cliente | Bajo | **No** | Plantilla fija o confirmación del cliente |
| Cancelar todos los pedidos de un cliente | Alto | No, si ya salieron del almacén | Fuera del alcance de Nara |

Dos lecturas de la tabla:

**La lectura no siempre es inocua.** Leer un dato no cambia el sistema, pero un dato que ya ha salido no se puede recoger. Por eso una exportación de mil pedidos tiene impacto alto e irreversible, aunque sea «solo lectura».

**La reversibilidad se diseña.** En lugar de preguntar antes, a veces conviene cambiar la acción: marcar como borrado en vez de borrar, dejar la devolución en estado «pendiente» durante una hora o poner el correo en una bandeja de salida con cinco minutos de retraso. Cada acción que pasa a la columna reversible es una interrupción menos.

```mermaid
flowchart TB
    A["🧾 <b>Acción propuesta</b>"] --> P{"🛂 <b>¿La permite la política?</b>"}
    P -->|"no"| N["⛔ <b>Denegar</b>"]
    P -->|"sí"| I{"⚖️ <b>¿Impacto alto?</b>"}
    I -->|"no"| R{"↩️ <b>¿Se puede deshacer?</b>"}
    I -->|"sí"| H["🙋 <b>Aprobación humana</b>"]
    R -->|"sí"| E["⚙️ <b>Ejecutar y registrar</b>"]
    R -->|"no"| C["💬 <b>Confirmación del cliente</b>"]
    class A dato
    class P,I,R decision
    class N aviso
    class H,C proceso
    class E accion
```

```nodos
A:
  titulo: Acción propuesta
  texto: Una herramienta con sus argumentos exactos.
P:
  concepto: politica-de-autorizacion
  seccion: 42-identidad-y-permisos/03-politica-de-autorizacion#las-preguntas-en-orden
N:
  titulo: Denegar
  texto: Lo que no está permitido no se pregunta. Una aprobación no amplía los permisos del cliente.
I:
  titulo: ¿Impacto alto?
  texto: Importe, número de personas afectadas, datos personales o efectos legales.
R:
  concepto: reversibilidad
  seccion: 43-aprobacion-humana/01-impacto-y-reversibilidad#las-acciones-de-nara
H:
  concepto: aprobacion-humana
E:
  titulo: Ejecutar y registrar
  texto: La mayoría de las acciones. El registro permite revisarlas después por muestreo.
C:
  titulo: Confirmación del cliente
  texto: Un botón en la aplicación con la acción concreta. La pulsa la persona afectada, no un empleado.
```

La política va **antes** que la aprobación. Así nadie recibe una petición para algo que no se podría autorizar, y una persona distraída no puede saltarse un permiso.

## Poner el umbral con números

El límite de 200 € de Tienda Alameda no es una ley natural. Se puede razonar con una estimación. Supón, con cifras **inventadas**, que:

- Una revisión dura 2 minutos y cuesta 1 €.
- El 2 % de las devoluciones que propone Nara son incorrectas, y en ellas se pierde el importe entero.

La pérdida esperada sin revisar es 0,02 × importe:

| Importe | Pérdida esperada | Coste de revisar | ¿Compensa? |
|---|---|---|---|
| 45 € | 0,90 € | 1 € | No, por poco |
| 50 € | 1,00 € | 1 € | Indiferente |
| 310 € | 6,20 € | 1 € | Sí |

El punto de equilibrio está en 1 / 0,02 = 50 €. ¿Por qué la tienda usa 200 €? Porque la mayoría de los errores se recuperan antes de la recogida. Si solo se pierde del todo una de cada cuatro, la pérdida esperada es 0,02 × 0,25 × importe y el equilibrio sube a 200 €.

El cálculo tiene un límite importante: **describe errores, no ataques**. Quien conoce el umbral pedirá 199 €. Por eso se completa con un límite acumulado por cliente y con muestreo de lo que queda por debajo.

## Cómo decidir

| Señal | Tratamiento |
|---|---|
| Afecta a una sola persona y se deshace con un clic | Automática |
| Afecta a dinero por encima del umbral | Aprobación |
| Sale de la empresa (correo, pago, publicación) | Trátala como irreversible |
| Cambia los permisos o los controles del propio agente | Fuera de su alcance: lo hace una persona por otra vía |
| No sabes clasificarla | Aprobación hasta que tengas datos |

**Cuándo no usar aprobación humana:** si la decisión debe tomarse en milisegundos o si llegan miles al día. Ahí una persona solo sería un sello. Usa en su lugar límites deterministas, retraso con posibilidad de anular y revisión por muestreo.

**Error típico:** clasificar herramientas en vez de acciones. `crear_devolucion` no es «media»: con 45 € es menor y con 310 € no lo es. La clasificación mira los argumentos y el estado.

## Puntos clave

- Impacto y reversibilidad deciden quién debe mirar y cuándo.
- Se clasifica la acción con sus argumentos, no la herramienta.
- Una fuga de datos es irreversible aunque la operación sea de lectura.
- Hacer reversible una acción ahorra aprobaciones.
- Primero la política, después la aprobación.
- El umbral se puede estimar, pero ese cálculo cubre errores, no ataques.

## Referencias

- OWASP, [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), consultado el 2027-01-02.
- MCP, [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools): los clientes deberían pedir confirmación en las operaciones sensibles.
