# Diseñar la aprobación

## Objetivos de aprendizaje

- **4.3.2** Diseñar una aprobación que muestre lo que se va a ejecutar y caduque.

## Qué es una aprobación válida

Una **aprobación humana** (*human in the loop*) es la autorización que da una persona a **una acción concreta**, antes de que se ejecute. «Vale, adelante» en un chat no lo es: no dice qué se aprueba, ni hasta cuándo, ni quién responde.

El diseño existe para cerrar una brecha: entre lo que la persona vio y lo que el sistema ejecuta pueden cambiar los argumentos, el estado o el momento. Una aprobación bien hecha cumple cinco condiciones:

| Condición | Qué evita |
|---|---|
| Muestra la acción real, con datos del sistema | Aprobar un resumen engañoso |
| Está ligada a la huella de esa acción | Aprobar una cosa y ejecutar otra |
| Caduca | Ejecutar mañana lo que tenía sentido hoy |
| Sirve una vez | Repetir la devolución con el mismo permiso |
| La da alguien con autoridad y distinto de quien la pide | Autoaprobarse |

## La huella

La **huella** (*hash*) es un resumen de longitud fija calculado a partir de un contenido. Con SHA-256, cambiar un carácter da una huella distinta, y no se conoce una forma práctica de fabricar dos contenidos con la misma.

```python
accion = {"herramienta": "crear_devolucion", "argumentos": {"codigo": "A-1004", "motivo": "no encaja"},
          "cliente": "marta", "importe": 310.0}
huella = hashlib.sha256(json.dumps(accion, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]
```

`sort_keys=True` fija el orden de las claves: sin eso, la misma acción podría dar dos huellas. La práctica la recorta a 16 caracteres para que se lea; en producción, guárdala entera.

¿Qué entra en la huella? Los argumentos **y el estado que justificó la decisión**. El importe no es un argumento de la herramienta, pero la persona aprobó 310 €. Si el pedido cambia a 900 € antes de ejecutar, la huella recalculada no coincide y hay que volver a preguntar. La regla práctica: si un dato se muestra para decidir y puede cambiar, va en la huella. La de la práctica incluye el importe, pero no los días desde la entrega, porque la tienda vuelve a comprobar el plazo.

## El recorrido completo

```mermaid
flowchart LR
    N["🤖 <b>Nara</b><br/>pide la devolución"] --> G{"🛂 <b>Control</b><br/>calcula la huella"}
    G -->|"sin aprobación"| S["📨 <b>Solicitud</b><br/>acción, huella y caducidad"]
    S --> P["🙋 <b>Olga</b><br/>ve la acción real"]
    P -->|"aprueba la huella"| G
    G -->|"coincide, vigente y sin usar"| E["⚙️ <b>Ejecutar</b><br/>marcar como usada"]
    G -.->|"cambiada, caducada o usada"| S
    class N ia
    class G decision
    class S dato
    class P proceso
    class E accion
```

```nodos
N:
  titulo: Nara
  texto: Propone la acción. Al recibir «pendiente de aprobación» informa al cliente y termina; no se queda en bucle esperando.
G:
  titulo: Control
  texto: Recalcula la huella con el estado actual en cada intento. No se fía de la huella que le diga el modelo.
S:
  titulo: Solicitud
  texto: Se guarda fuera de la conversación, con quién la pide, cuándo y hasta cuándo vale.
P:
  concepto: aprobacion-humana
  seccion: 43-aprobacion-humana/02-disenar-la-aprobacion#qué-es-una-aprobación-válida
E:
  titulo: Ejecutar
  texto: La aprobación se consume antes de llamar a la herramienta y en una sola operación atómica, para que dos intentos simultáneos no la usen dos veces.
```

El agente no espera con el proceso abierto. Guarda el estado, termina y se reanuda cuando llega la respuesta, con los puntos de control que se vieron en el bloque de Operación. Una persona puede tardar horas.

## Qué debe ver la persona

Compara dos pantallas para la misma acción. La mala:

> Nara dice: «El cliente está muy molesto y cumple todos los requisitos. ¿Apruebas la devolución?»

La buena:

> Crear devolución del pedido **A-1004** · **310,00 €** · cliente **marta** · entregado hace 12 días (plazo: 30) · motivo escrito por el cliente: «no encaja» · caduca en 15 minutos · **Rechazar** | **Aprobar 310,00 €**

La primera la ha redactado el modelo, que puede estar equivocado o manipulado. La segunda la construye el código con datos del sistema. OWASP lo pide así en dos sitios: LLM01:2026 recomienda mostrar la acción exacta, no un resumen, y ASI09 recomienda un resumen de riesgo claro que no sea una justificación generada por el modelo.

Otros detalles que cambian el resultado:

- **El texto ajeno se marca como ajeno.** El motivo lo ha escrito el cliente y puede contener «aprobado por dirección». Muéstralo entre comillas, con su origen y sin caracteres invisibles.
- **El botón dice qué hace:** «Aprobar 310,00 €» en vez de «Aceptar».
- **Rechazar cuesta lo mismo que aprobar**, y permite escribir por qué.
- **Ver no ejecuta.** Abrir la solicitud no debe producir ningún efecto.

La guía de seguridad de MCP sigue la misma idea al instalar un servidor local con un clic: el cliente debe mostrar la orden exacta que se va a ejecutar, sin recortar.

## Caducidad y un solo uso

La caducidad responde a «¿sigue siendo cierto lo que vio?». Un plazo corto da más seguridad y más solicitudes repetidas.

| Tipo de acción | Plazo orientativo |
|---|---|
| El estado cambia en minutos (existencias, precio) | 5 a 15 minutos |
| Devolución con el pedido ya entregado | Horas, hasta el fin del turno |
| Cambio planificado | Hasta el final de la ventana acordada |

Son puntos de partida de este curso, no una norma. En la práctica se usan 15 minutos.

**Un solo uso** significa que se marca como usada **antes** de ejecutar. Si hay varios procesos, comprobar que está libre y marcarla debe ser **una sola operación atómica** en la base de datos («márcala como usada si no lo estaba»). En dos pasos, dos intentos simultáneos podrían verla libre a la vez. ¿Y si la ejecución falla después? La aprobación ya se ha gastado y hay que pedir otra. Es incómodo, pero la alternativa es arriesgarse a ejecutar dos veces. Si los fallos pasajeros son frecuentes, reintenta **dentro** de la misma ejecución con una herramienta idempotente.

**Queda un hueco** entre comprobar la huella y producir el efecto: si en ese instante el importe pasa a 900 €, la herramienta que vuelve a leerlo devuelve 900 €. El laboratorio tiene ese hueco. En producción se cierra en el destino: se le envía el importe aprobado y solo ejecuta si sigue siendo ese, dentro de la misma transacción.

## Cómo decidir

| Situación | Diseño |
|---|---|
| Una acción aislada | Aprobación por huella, como aquí |
| Un lote de 50 acciones iguales | Aprobar el lote completo, con la lista en la huella |
| La misma acción se aprueba siempre | Conviértela en regla de la política, con límite |
| Importe muy alto | Dos personas distintas |

**Cuándo no usar este diseño:** cuando quien confirma es el propio cliente y la acción es menor. Basta con un botón que muestre la acción, sin revisores ni colas.

**Error típico:** guardar «aprobado: sí» en la conversación o en la memoria del agente. El modelo lo lee como texto, y cualquier texto puede decir lo mismo. La aprobación vive en un almacén que solo escribe el sistema de revisión.

## Puntos clave

- Se aprueba una acción concreta, no una intención.
- La huella incluye los argumentos y el estado que se mostró, y se recalcula al ejecutar.
- La pantalla la construye el código, no el modelo.
- Caduca y se consume antes de ejecutar.
- Aprueba alguien con autoridad, distinto de quien lo pide.
- El agente guarda el estado y termina; no espera en bucle.

## Referencias

- OWASP, [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) y [ASI09: Human-Agent Trust Exploitation](https://genai.owasp.org/agentic-applications-2026/asi09-human-agent-trust-exploitation/), consultados el 2027-01-02.
- MCP, [buenas prácticas de seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) (servidores locales).
- Documentación de Python, [`hashlib`](https://docs.python.org/3/library/hashlib.html).
