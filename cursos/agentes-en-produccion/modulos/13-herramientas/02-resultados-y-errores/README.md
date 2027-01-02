# Resultados y errores que ayudan

## Objetivos de aprendizaje

- **1.3.2** Devolver resultados y errores que ayuden al agente a corregirse.

## El resultado es la siguiente instrucción

Lo que devuelve una herramienta entra en el contexto y es lo último que lee el modelo antes de decidir. No es solo un dato: condiciona el paso siguiente. Un resultado útil responde a «¿qué necesita saber el agente para continuar?», que rara vez coincide con «¿qué devuelve la API?».

## Resultados: lo justo para decidir

Una API interna devuelve la fila completa del pedido: identificador universal, versión, marcas de tiempo, código de almacén. Nara necesita el artículo, el importe, el estado y los días desde la entrega. Lo demás tiene tres costes: ocupa contexto, se vuelve a enviar en cada vuelta y da ocasión de confundir un dato con otro.

En la práctica, la versión completa ocupa 144 tokens y la reducida, 29. En una conversación de cuatro vueltas posteriores, la diferencia se paga cuatro veces: 115 × 4 = 460 tokens.

Reglas para decidir qué devolver:

- **Campos con significado.** Anthropic recomienda devolver nombres y textos interpretables en lugar de identificadores internos, y observa que así se reducen las invenciones.
- **El identificador, si hace falta después.** El código del pedido se conserva, porque la siguiente herramienta lo pide.
- **Unidades en el nombre.** `dias_desde_entrega: 45` no se malinterpreta; `entrega: 45`, sí.
- **Conclusiones ya calculadas.** Si la regla es del negocio, devuelve `admite_devolucion: false`, no dos fechas para que el modelo las reste.

Cuando el resultado puede ser largo, hacen falta paginación, filtros o un recorte con valores por defecto razonables. Y el recorte **se anuncia**: «Se muestran 10 de 240 pedidos. Filtra por estado o por fecha». Un recorte silencioso hace creer al modelo que lo ha visto todo.

```mermaid
flowchart TD
    L["🔧 <b>Llamada</b><br/>a la herramienta"] --> Q{"🧭 <b>¿Qué ha pasado?</b>"}
    Q -->|"funciona"| R["📦 <b>Resultado breve</b><br/>lo justo para decidir"]
    Q -->|"argumento o regla"| C["💡 <b>Error con pista</b><br/>qué falla y qué hacer"]
    Q -->|"fallo pasajero"| T["🔁 <b>Reintento</b><br/>en el código"]
    Q -->|"defecto propio"| B["🛑 <b>Detener</b><br/>y avisar al equipo"]
    R --> M["✨ <b>Modelo</b><br/>siguiente decisión"]
    C --> M
    T -->|"no se recupera"| M
    class L accion
    class Q decision
    class R dato
    class C,B aviso
    class T proceso
    class M gen
```

```nodos
L:
  concepto: herramienta
Q:
  titulo: ¿Qué ha pasado?
  texto: La herramienta distingue los casos; no devuelve un error genérico para todo.
R:
  titulo: Resultado breve
  texto: Campos con significado, unidades claras y aviso si se ha recortado algo.
C:
  titulo: Error con pista
  texto: Explica qué argumento o qué regla ha fallado y qué puede hacer el agente a continuación.
T:
  titulo: Reintento en el código
  texto: Los fallos pasajeros se reintentan sin gastar una llamada al modelo. Si persisten, se le informa.
B:
  titulo: Detener y avisar
  texto: Un defecto del programa no lo puede corregir el modelo. Se registra con detalle y se detiene la ejecución.
M:
  titulo: Siguiente decisión
  texto: El modelo continúa con lo que ha leído. Un texto ambiguo produce una decisión ambigua.
```

## Errores: qué ha fallado, por qué y qué hacer

Compara dos respuestas al código «1001»:

| Mensaje | Qué puede hacer el agente |
|---|---|
| `ERR_40417` | Repetir lo mismo o rendirse |
| `no existe el pedido «1001»; el formato es A-NNNN` | Probar con `A-1001` |

El segundo lleva las tres partes de un buen error: **qué** ha fallado, **por qué** y **qué hacer**. En la práctica, el cliente simulado solo consigue responder con la segunda versión, porque está programado para corregirse únicamente si el error le dice el formato.

MCP recoge esta distinción en la especificación. Los **errores de protocolo** (herramienta desconocida, petición mal formada) indican un problema que el modelo difícilmente arregla. Los **errores de ejecución** (datos no válidos, reglas de negocio, fallos de una API) se devuelven como resultado, con `isError: true`, y los clientes **deberían** entregárselos al modelo para que se corrija.

Hay también errores en los que **no** debe insistir. Si el pedido está fuera de plazo, reintentar no sirve. Dilo: «el pedido A-1003 se entregó hace 45 días; el plazo es de 30. No se puede tramitar; ofrece hablar con una persona». Sin esa última parte, algunos modelos prueban con otro motivo u otro código.

## Un resultado vacío no es un error

`[]` es ambiguo: puede ser que no haya pedidos, que el filtro sea demasiado estrecho o que la búsqueda haya fallado. Devuelve el significado: `{"pedidos": [], "nota": "ningún pedido de este cliente en los últimos 90 días"}`. Así el agente sabe que puede ampliar el periodo, y no afirma que el cliente nunca ha comprado nada.

## Qué no debe salir

El resultado entra en la conversación y puede acabar en la respuesta al cliente. No devuelvas trazas de error, consultas SQL, rutas, claves ni datos de otros clientes. El detalle técnico va al registro interno, con un identificador que sí puedes incluir en el mensaje: «Error interno (ref. 7f3a)».

Además, el contenido que viene de fuera, como una reseña o un correo, es **dato**, no instrucción. Puede contener frases escritas para manipular al agente. Devolverlo en un campo con nombre claro (`texto_de_la_resena`) ayuda a distinguirlo, pero no evita el ataque. El módulo 41 trata esa amenaza, y [Inyección y agentes](/c/informatica-basica/modulo/37-seguridad-de-la-ia/02-inyeccion-y-agentes) la introduce.

## Cómo decidir

| Situación | Qué devolver |
|---|---|
| El dato se usa en el paso siguiente | El campo, con nombre y unidades |
| Dato interno sin uso | Nada; queda en el registro |
| Más resultados de los que caben | Los primeros, el total y cómo filtrar |
| Argumento mal formado | Error con el formato y un ejemplo |
| Regla de negocio incumplida | Error con la regla y la alternativa |
| Tiempo agotado en una escritura | «No se sabe si se ha aplicado», y cómo comprobarlo ([lección 3](/c/agentes-en-produccion/modulo/13-herramientas/03-escrituras-seguras)) |

## Error típico

**Devolver `{"ok": true}` cuando no ha pasado nada.** Una función que captura el fallo y responde con un éxito genérico lleva al agente a decir «Ya está tramitada» sobre una devolución que no existe. El resultado de una escritura debe incluir la prueba del efecto: el identificador creado y el estado final.

## Puntos clave

- El resultado es lo último que lee el modelo antes de decidir: diséñalo para el paso siguiente.
- Devuelve campos con significado y unidades; deja fuera lo interno.
- Anuncia los recortes y di cómo filtrar.
- Un buen error dice qué ha fallado, por qué y qué hacer, también cuando lo correcto es no insistir.
- Los fallos pasajeros se reintentan en el código; los defectos detienen la ejecución.
- Distingue «no hay resultados» de «no se ha podido buscar».

## Referencias

- Anthropic, [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents), consultado el 2027-01-02.
- Model Context Protocol, [Tools: Error Handling](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#error-handling), revisión 2026-07-28.
