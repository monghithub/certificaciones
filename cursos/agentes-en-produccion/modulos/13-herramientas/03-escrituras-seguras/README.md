# Escrituras seguras

## Objetivos de aprendizaje

- **1.3.3** Hacer seguras las herramientas que escriben con validación e idempotencia.

## Leer dos veces no importa; escribir, sí

Si Nara consulta un pedido dos veces, solo se pierde algo de tiempo. Si emite dos veces un vale de 10 €, la tienda pierde 10 €. Las herramientas que escriben necesitan dos protecciones que las lecturas no: **validación** de las reglas del negocio e **idempotencia**.

El riesgo de repetir es mayor con un agente que con un programa normal, porque hay más sitios desde los que se repite: el reintento de la red, el del código, una ejecución que se reanuda y el propio modelo, que puede volver a pedir la acción si el resultado no le queda claro.

## Las reglas se comprueban en el código

El esquema comprueba que `importe` es un número. Que no supere los 20 € autorizados es una regla del negocio, y la comprueba la función:

```python
if not 0 < importe <= 20:
    raise ErrorHerramienta("el importe debe ser mayor que 0 y como máximo 20 €; por encima, pásalo a una persona")
```

Escribir esa regla **solo** en las instrucciones no protege: el modelo puede olvidarla, o un cliente puede convencerlo. OWASP aconseja, ante la inyección de instrucciones, que las funciones que acceden a otros sistemas se gestionen en el código en lugar de dejárselas al modelo, y que se exija aprobación humana en las acciones de alto riesgo. El orden habitual de las comprobaciones es: forma de los argumentos, permisos de quien pide, estado actual de los datos y, por último, límites.

## El problema de la respuesta perdida

La aplicación pide un vale. El servidor lo emite, pero la conexión se corta antes de que llegue la respuesta. Desde fuera solo se ve un tiempo agotado, y hay dos posibilidades indistinguibles: no se hizo, o se hizo y no nos enteramos. Reintentar arregla la primera y duplica la segunda.

La especificación de MCP lo advierte: si se pierde la respuesta de una llamada, la herramienta puede haberse ejecutado, y repetirla puede repetir sus efectos.

Una operación es **idempotente** cuando ejecutarla varias veces tiene el mismo efecto que hacerlo una. La RFC 9110 define así los métodos idempotentes de HTTP (`PUT`, `DELETE` y los de lectura) y dice que un cliente no debería reintentar automáticamente una petición que no lo sea, salvo que tenga forma de saber que es seguro. Hay una introducción en [Paginación e idempotencia](/c/informatica-basica/modulo/11-diseno-de-apis/03-paginacion-e-idempotencia).

Algunas escrituras ya lo son por su naturaleza. «Poner la dirección a X» se puede repetir. También `crear_devolucion` en el laboratorio: hay como mucho una por pedido, y la segunda petición devuelve la existente. «Emitir un vale de 10 €» no lo es, porque dos vales iguales pueden ser legítimos.

## Clave de idempotencia

La solución es dar un nombre a **la intención**. Quien llama genera una **clave de idempotencia** (*idempotency key*) antes del primer intento y la repite en todos los reintentos. El servidor guarda la clave con el resultado:

1. Clave nueva: valida, aplica el efecto y guarda la clave y el resultado **en la misma transacción**.
2. Clave conocida con los mismos datos: devuelve el resultado guardado, sin repetir el efecto.
3. Clave conocida con datos distintos: error. Es un fallo de quien llama.

Un borrador del IETF, todavía sin aprobar como norma, propone para esto la cabecera HTTP `Idempotency-Key`. La clave la genera el cliente, y el servidor que compara los datos responde con un error 422 si la misma clave llega con otros.

```mermaid
flowchart TD
    I["🎯 <b>Intención</b><br/>un vale para Ana"] --> K["🔑 <b>Clave</b><br/>conv-88/vale-1"]
    K --> S{"🧭 <b>¿Clave conocida?</b>"}
    S -->|"no"| V{"📏 <b>¿Cumple las reglas?</b>"}
    V -->|"sí"| E["💶 <b>Emitir y guardar</b><br/>en una transacción"]
    V -->|"no"| X["⛔ <b>Error</b><br/>con la alternativa"]
    S -->|"sí, mismos datos"| G["📦 <b>Resultado guardado</b><br/>sin efecto nuevo"]
    S -->|"sí, otros datos"| Y["⚠️ <b>Error</b><br/>clave reutilizada"]
    E --> R["✅ <b>VALE-001</b>"]
    G --> R
    class I,K dato
    class S,V decision
    class E accion
    class X,Y aviso
    class G,R proceso
```

```nodos
I:
  titulo: La intención
  texto: Cada acción que se quiere realizar una sola vez tiene su propia clave. Dos vales distintos, dos claves.
K:
  concepto: clave-de-idempotencia
S:
  titulo: ¿Clave conocida?
  texto: Se busca antes de aplicar nada. Con peticiones simultáneas, la base de datos debe impedir dos filas con la misma clave.
V:
  titulo: ¿Cumple las reglas?
  texto: Importe, permisos y estado de los datos. Se comprueban en el código, no en las instrucciones.
E:
  titulo: Emitir y guardar
  texto: El vale y la clave se guardan juntos. Si se guardaran por separado, un corte entre ambos permitiría duplicar.
X:
  titulo: Error con alternativa
  texto: Dice qué regla no se cumple y qué puede hacer el agente, como pasar el caso a una persona.
G:
  concepto: idempotencia
Y:
  titulo: Clave reutilizada
  texto: La misma clave con otro importe indica un fallo de quien llama. Devolver el vale antiguo lo ocultaría.
R:
  titulo: El mismo resultado
  texto: El primer intento y los reintentos devuelven el mismo identificador.
```

### Quién genera la clave

La genera **la aplicación**, no el modelo. Si la escribe el modelo, puede cambiarla en el reintento, y entonces ya no protege. Tampoco vale un identificador aleatorio creado dentro de la función que reintenta la red si el proceso puede reiniciarse: hay que guardarlo antes del primer intento.

Una buena clave combina la conversación y la acción, como `conv-88/vale-1`. Evita calcularla solo con los argumentos (`ana` y `10`): confundiría dos vales legítimos.

¿Y si es el modelo quien repite la petición, en otra vuelta? Para el código es una llamada nueva. Ahí ayudan el límite de repeticiones del módulo 12, un resultado inequívoco («VALE-001 emitido») y una regla de negocio, como un vale por incidencia.

## Cómo decidir

| La escritura… | Protección |
|---|---|
| Fija un valor («dirección = X») | Ya es idempotente; valida y registra |
| Crea algo único por naturaleza (una devolución por pedido) | Restricción de unicidad; devolver la existente |
| Puede repetirse legítimamente (vales, mensajes) | Clave de idempotencia |
| No admite clave, porque es de un tercero | Consultar si se aplicó antes de reintentar; si no se puede, no reintentar y avisar |
| Es irreversible o cara | Además, aprobación de una persona (módulo 43) |

Para las acciones delicadas funciona bien separar **preparar** y **confirmar**: la primera herramienta devuelve un borrador con su identificador y la segunda lo aplica.

## Error típico

**Marcar una herramienta como idempotente sin que lo sea.** MCP permite declararlo con la anotación `idempotentHint`, que puede ayudar a un cliente a decidir si reintenta. Es una pista sobre el comportamiento, no lo cambia: si la función emite un vale nuevo cada vez, la anotación solo consigue que el cliente duplique con confianza.

## Puntos clave

- Las reglas del negocio se comprueban en el código de la herramienta.
- Tras un tiempo agotado no se sabe si el efecto ocurrió: reintentar a ciegas puede duplicarlo.
- Una operación idempotente produce el mismo efecto una vez que varias.
- La clave de idempotencia nombra la intención; la genera la aplicación y se repite en cada reintento.
- La clave y el efecto se guardan en la misma transacción.
- La misma clave con otros datos es un error, no una repetición.

## Referencias

- IETF, [RFC 9110, apartado 9.2.2: métodos idempotentes](https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods).
- IETF, [The Idempotency-Key HTTP Header Field](https://github.com/ietf-wg-httpapi/idempotency/blob/main/draft-ietf-httpapi-idempotency-key-header.md), borrador de trabajo consultado el 2027-01-02.
- Model Context Protocol, [Tools, revisión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), consultada el 2027-01-02.
- OWASP, [LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), consultado el 2027-01-02.
