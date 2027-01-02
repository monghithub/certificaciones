# Salidas estructuradas

## Objetivos de aprendizaje

- **1.2.3** Obtener y validar salidas estructuradas.

## Cuándo el lector es un programa

La respuesta a un cliente la lee una persona, y el texto libre le sirve. Pero muchas veces la salida del modelo la consume el código: para elegir una ruta, guardar una ficha o decidir si hace falta una aprobación. Extraer el dato de una frase como «Parece que quiere devolver el pedido A-1003» con expresiones regulares se rompe en cuanto cambia la redacción.

Una **salida estructurada** (*structured output*) es una respuesta con un formato acordado, normalmente JSON, descrito con un **esquema** (*schema*). El estándar habitual para describirlo es **JSON Schema**. El de la ficha de la práctica es este:

```json
{
  "type": "object",
  "additionalProperties": false,
  "required": ["intencion", "codigo"],
  "properties": {
    "intencion": {"type": "string", "enum": ["estado", "devolucion", "otra"]},
    "codigo": {"type": ["string", "null"], "pattern": "^A-[0-9]{4}$"}
  }
}
```

Dos reglas de JSON Schema sorprenden al principio: las propiedades son **opcionales** mientras no aparezcan en `required`, y se admiten propiedades **de más** salvo que `additionalProperties` sea `false`. Un esquema que solo enumera `properties` acepta un objeto vacío.

## Tres formas de pedirla

| Forma | Qué consigue | Qué puede fallar |
|---|---|---|
| Pedir JSON en las instrucciones | Funciona con cualquier modelo | Texto alrededor, claves distintas, JSON mal cerrado |
| Modo JSON (`format: "json"` en Ollama) | JSON, sin decir qué claves | Claves o valores inesperados |
| Esquema en la petición (`format` con un JSON Schema) | La forma que describe el esquema | Datos con la forma correcta y el contenido falso |

La documentación de Ollama aconseja, además de pasar el esquema en `format`, incluirlo como texto en las instrucciones, y validar la respuesta al recibirla. Con otros proveedores, comprueba en su documentación qué palabras clave del esquema aplican al generar: que tu esquema tenga un `pattern` no demuestra que se esté usando.

Una herramienta es también una salida estructurada: sus argumentos siguen un esquema. Si lo que quieres es **actuar**, usa una herramienta; si quieres un **dato** para el código, una salida estructurada.

## Validar en tres capas

Que llegue un JSON correcto no significa que sea cierto. La validación tiene tres capas, de la más barata a la más específica:

1. **Sintaxis:** ¿es JSON? Lo responde `json.loads`.
2. **Forma:** ¿cumple el esquema? Claves, tipos, valores permitidos.
3. **Significado:** ¿es coherente con la realidad? ¿Aparece ese código en el mensaje? ¿Existe el pedido? ¿Es de este cliente?

```mermaid
flowchart LR
    M["✨ <b>Modelo</b><br/>genera la ficha"] --> S{"🔤 <b>Sintaxis</b><br/>¿es JSON?"}
    S -->|"sí"| F{"📐 <b>Forma</b><br/>¿cumple el esquema?"}
    F -->|"sí"| G{"🔍 <b>Significado</b><br/>¿es coherente?"}
    G -->|"sí"| O["✅ <b>Ficha válida</b><br/>la usa el código"]
    S -->|"no"| E["↩️ <b>Error concreto</b><br/>vuelve al modelo"]
    F -->|"no"| E
    G -->|"no"| E
    E -->|"quedan intentos"| M
    E -->|"agotados"| P["🧑‍💼 <b>Persona</b>"]
    class M gen
    class S,F,G decision
    class O dato
    class E aviso
    class P accion
```

```nodos
M:
  concepto: salida-estructurada
S:
  titulo: Sintaxis
  texto: La comprueba el analizador de JSON. Falla, por ejemplo, si el modelo añade una frase antes del objeto.
F:
  titulo: Forma
  texto: Claves obligatorias, tipos, valores permitidos y ninguna propiedad de más. Se comprueba con un validador de JSON Schema.
  enlaces: [{texto: "Objetos en JSON Schema", url: "https://json-schema.org/understanding-json-schema/reference/object"}]
G:
  titulo: Significado
  texto: Reglas que dependen de los datos, como que el código aparezca en el mensaje. El esquema no puede expresarlas.
O:
  titulo: Ficha válida
  texto: El resto del programa recibe un objeto con garantías de forma y comprobado contra los datos disponibles.
E:
  titulo: Error concreto
  texto: Se dice qué falla y qué se esperaba. Se añade a la conversación y se vuelve a pedir, con un máximo de intentos.
P:
  titulo: Persona
  texto: Sin ficha válida no se inventa un valor por defecto. El caso pasa a alguien del equipo.
```

La tercera capa es la que más se olvida. En la práctica, el modelo real recibió «Quiero devolver la cafetera», sin código, y devolvió `A-2023`. Cumplía el patrón, pero el cliente nunca lo había escrito. Sin esa comprobación, el programa habría seguido con un pedido inventado.

## Dejar sitio para «no lo sé»

Ese fallo es más probable cuando el esquema obliga a rellenar un campo. Si `codigo` solo admite un texto, el modelo no tiene forma de decir que falta. Tres medidas ayudan:

- Permitir `null` en los datos que pueden faltar y decir en las instrucciones cuándo usarlo.
- Incluir una opción de escape en las listas cerradas, como `otra`.
- Mantener los esquemas pequeños. Un campo que nadie usa es una oportunidad más de equivocarse.

Permitir `null` no basta por sí solo: en la práctica estaba permitido y el modelo inventó el código igualmente. Por eso se valida.

## Cuando no valida

Devuelve al modelo el error concreto y pide otra vez, con un máximo de dos o tres intentos. «Respuesta no válida» no le ayuda; «`intencion` debe ser una de: estado, devolucion, otra», sí. Si se agotan, no inventes un valor por defecto: pasa el caso a una persona o a una ruta segura.

Corregir un campo puede estropear otro. En la misma ejecución, tras el aviso sobre el código, el modelo puso `null`, pero cambió `devolucion` por `otra`. La ficha pasó las tres capas y era incorrecta. Validar reduce los errores; **medir el acierto** con casos etiquetados, que es el tema del bloque 2, dice cuántos quedan.

| Necesidad | Opción |
|---|---|
| Elegir una ruta entre pocas | Salida estructurada con `enum` |
| Extraer datos para guardar | Esquema con campos que admiten `null`, más comprobación de significado |
| Ejecutar una acción | Herramienta con su propio esquema |
| Responder al cliente | Texto libre; no hace falta un esquema |

## Error típico

**Dar por verdadero lo que solo es válido.** El esquema comprueba la forma del dato, igual que un formulario comprueba que un DNI tiene ocho cifras y una letra, no que sea el tuyo.

## Puntos clave

- Usa una salida estructurada cuando la respuesta la lee un programa.
- En JSON Schema, las propiedades son opcionales si no están en `required`, y se admiten de más salvo `additionalProperties: false`.
- Pasar el esquema al modelo mejora la forma; validar sigue siendo tarea tuya.
- Valida en tres capas: sintaxis, forma y significado.
- Deja una salida para «no lo sé»: `null` u `otra`.
- Devuelve errores concretos, limita los intentos y prevé qué hacer si se agotan.

## Referencias

- Ollama, [Structured outputs](https://docs.ollama.com/capabilities/structured-outputs), consultado el 2027-01-02.
- JSON Schema, [Object](https://json-schema.org/understanding-json-schema/reference/object).
- Documentación de Python, [`json`](https://docs.python.org/3/library/json.html).
