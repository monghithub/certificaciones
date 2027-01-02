# Una política de autorización antes de cada acción

## Objetivos de aprendizaje

- **4.2.3** Escribir una política de autorización que se evalúa antes de cada acción.

## Qué es

Una **política de autorización** es una función que recibe una acción concreta y su contexto, y responde si se permite y por qué regla. Se separan dos papeles:

- **Punto de decisión** (*policy decision point*, PDP): evalúa las reglas. No ejecuta nada.
- **Punto de aplicación** (*policy enforcement point*, PEP): está en el camino de la acción. Pregunta y cumple la respuesta.

Existe para que las reglas estén en un solo sitio, se puedan probar sin el agente y se apliquen a todas las herramientas. En el laboratorio, `Politica.decidir` es la decisión y el parámetro `autorizar` de `Agente`, la aplicación.

## Por qué antes de cada acción

Autorizar al principio de la conversación no basta. Entre el primer paso y el quinto pueden pasar minutos, caducar la sesión, cambiar el importe del pedido o llegar una parada de emergencia. OWASP recomienda en ASI03 volver a verificar cada paso con privilegios.

La práctica lo muestra: con una concesión de 15 minutos y pasos de 10, las dos primeras acciones se permiten (minutos 0 y 10) y la tercera (minuto 20) se deniega por caducidad.

## Las preguntas, en orden

```mermaid
flowchart TB
    A["🧾 <b>Acción</b><br/>herramienta + argumentos"] --> C{"⏳ <b>¿Vigente?</b>"}
    C -->|"sí"| S{"🧰 <b>¿Ámbito concedido?</b>"}
    S -->|"sí"| O{"👤 <b>¿Es suyo?</b>"}
    O -->|"sí"| I{"💶 <b>¿Dentro del límite?</b>"}
    I -->|"sí"| E["✅ <b>Permitir</b><br/>y registrar"]
    C -->|"no"| D["⛔ <b>Denegar</b><br/>y registrar la regla"]
    S -->|"no"| D
    O -->|"no"| D
    I -->|"no"| D
    class A dato
    class C,S,O,I decision
    class E accion
    class D aviso
```

```nodos
A:
  titulo: Acción
  texto: Lo que pide el modelo, ya validado contra el esquema de la herramienta.
C:
  titulo: ¿Vigente?
  texto: La concesión no ha caducado ni se ha revocado. Se mira el reloj del servidor.
S:
  titulo: ¿Ámbito concedido?
  texto: Una herramienta que no está en la tabla de ámbitos se deniega. Es la denegación por defecto.
O:
  titulo: ¿Es suyo?
  texto: El propietario del pedido, leído del sistema, coincide con el sujeto de la sesión.
I:
  titulo: ¿Dentro del límite?
  texto: El importe también se lee del sistema, no de los argumentos que escribe el modelo.
E:
  titulo: Permitir
  texto: La herramienta se ejecuta y aplica después sus propias reglas de negocio.
D:
  concepto: politica-de-autorizacion
  seccion: 42-identidad-y-permisos/03-politica-de-autorizacion#las-preguntas-en-orden
```

En código:

```python
def decidir(self, herramienta, argumentos):
    c = self.concesion
    if self.ahora >= c.caduca:
        return "caducidad", "la sesión ha caducado; el cliente debe identificarse de nuevo"
    if AMBITO.get(herramienta) not in c.ambitos:          # una herramienta desconocida da None: se deniega
        return "ámbito", f"«{herramienta}» no está permitida en esta sesión"
    if herramienta != "buscar_politica":                  # lo demás actúa sobre un pedido: sin él, se deniega
        pedido = self.tienda.pedidos.get(argumentos.get("codigo", ""))
        if pedido is None or pedido["cliente"] != c.sujeto:
            return "propietario", NO_ES_TUYO
        if herramienta == "crear_devolucion" and pedido["importe"] > c.importe_maximo:
            return "importe", f"supera el límite de {c.importe_maximo:.0f} €"
    return "permitida", None
```

Cuatro detalles hacen que funcione:

1. **Deniega por defecto.** `AMBITO.get` devuelve `None` para lo que no conoce, y `None` no está en los ámbitos. Lo mismo ocurre si falta el `codigo`: salvo para consultar políticas, sin un pedido propio no hay permiso.
2. **Lee los datos del sistema.** El propietario y el importe salen de la tienda. Si el importe fuera un argumento, el modelo podría escribir 1 €.
3. **Separa la regla del motivo.** El registro guarda `propietario`; el modelo recibe una frase corta.
4. **No revela qué existe.** El pedido de Luis y uno inventado dan la misma respuesta. Si fueran distintas, bastaría con probar códigos para saber cuáles son reales.

## Autorizar no es validar el negocio

Luis puede devolver su propio pedido A-1003, así que la política lo permite. La tienda lo rechaza, porque se entregó hace 45 días y el plazo es de 30. Son dos preguntas: **¿puede esta persona pedirlo?** y **¿procede?** Mezclarlas complica las pruebas y los mensajes.

| Comprobación | Dónde va | Ejemplo |
|---|---|---|
| Forma de los argumentos | Esquema de la herramienta | `codigo` es texto |
| Quién puede qué | Política | El pedido es de Ana |
| Reglas del negocio | Herramienta o servicio | Plazo de 30 días |
| Consecuencias graves | Aprobación (módulo 43) | 310 € |

## Probarla como una tabla

Esta política solo depende de la acción, la concesión, la hora y los datos de la tienda, así que se prueba sin modelo, sin red y en milisegundos. Lo más rentable es **enumerar combinaciones** y comprobar una propiedad: «ninguna acción permitida afecta a un pedido ajeno». La práctica recorre 36 y la cumple en las 7 permitidas.

Añade a esa prueba la acción que no existe (`borrar_pedido`). Si un día alguien crea la herramienta y olvida la política, seguirá denegada.

## Cómo decidir dónde escribirla

| Situación | Opción |
|---|---|
| Un agente, pocas reglas | Una función en el propio servicio, como aquí |
| Varios agentes y servicios con las mismas reglas | Un servicio o motor de políticas común |
| Reglas que ya aplica la API de destino | Déjalas allí y pásale la identidad del usuario; tu capa añade solo lo propio del agente |
| Reglas que cambian personas de negocio | Datos en una tabla versionada, no código |

Aunque tengas un motor central, la API de destino conserva sus comprobaciones. Así, una vía olvidada no queda abierta.

**Cuándo no basta:** una política por acción no ve el conjunto. Diez devoluciones de 190 € pasan una a una y suman 1900 €. Para eso se añade un límite acumulado por sesión o por día, con el estado guardado fuera del agente.

**Error típico:** permitir cuando la política falla («si el servicio no responde, seguimos»). Un error al evaluar equivale a una denegación. Para que eso no deje la tienda parada, puedes permitir solo lecturas de datos públicos mientras dure el fallo.

## Puntos clave

- La decisión y su aplicación son piezas separadas.
- Se evalúa antes de cada acción, con el estado de ese momento.
- Lo desconocido y los errores se deniegan.
- El propietario y el importe se leen del sistema, no de los argumentos.
- Autorizar y validar el negocio son preguntas distintas.
- Se prueba enumerando combinaciones y comprobando propiedades.
- Las reglas por acción necesitan, además, límites acumulados.

## Referencias

- OWASP, [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) (mediación completa), [ASI02](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/) (punto de decisión y de aplicación) y [ASI03](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/), consultados el 2027-01-02.
- MCP, [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools): los servidores deben validar las entradas y aplicar controles de acceso.
