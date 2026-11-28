# Contrato y evolución

## Objetivos de aprendizaje

- **4.1** Describir una API con OpenAPI y usar el contrato para encontrar errores.
- **4.2** Comparar el contrato primero con el contrato generado desde el código.
- **4.3** Distinguir los cambios compatibles de los incompatibles.
- **4.4** Versionar y retirar una API avisando a los clientes.

La API de catálogo usa springdoc-openapi 3.2.1, que genera el contrato desde el código en `/v3/api-docs`.

## OpenAPI

**OpenAPI** es un formato estándar, en YAML o JSON, para describir una API HTTP: rutas, parámetros, cuerpos, respuestas y esquemas de datos. La especificación vigente es la **3.2** (3.2.1 en noviembre de 2026); springdoc generó un documento **3.1.0**:

```text
openapi 3.1.0
paths: /pedidos, /pedidos/total, /productos, /productos/{id}, /v1/productos/{id}
schemas: NuevoProducto, Producto, NuevoPedido, Pedido, Pagina
```

Con el contrato se generan documentación, clientes en otros lenguajes, servidores de prueba (*mocks*) y validadores de peticiones.

Leerlo con atención encontró un error real. El esquema de entrada, generado a partir de las anotaciones de validación, era:

```json
"NuevoProducto": {
  "type": "object",
  "properties": {
    "nombre": {"type": "string", "minLength": 1},
    "precio": {"type": "number", "exclusiveMinimum": 0}
  },
  "required": ["nombre"]
}
```

`precio` **no era obligatorio**, porque `@Positive` admite nulos. Y en efecto:

```text
POST /productos {"nombre":"Sin precio"}  →  201 {"id":8,"nombre":"Sin precio","precio":null,"version":1}
```

Faltaba `@NotNull` en el código. El contrato lo mostraba a simple vista.

## Contrato primero o código primero

| | Código primero (generado) | Contrato primero |
|---|---|---|
| Cómo | Se escribe el código y una herramienta genera el contrato | Se escribe y se revisa el contrato; el código se genera o se valida contra él |
| Ventaja | Rápido; el contrato no se desincroniza del código | El diseño se discute antes de programar; otros equipos trabajan en paralelo con un servidor de prueba |
| Riesgo | El contrato refleja lo que hace el código, errores incluidos | Hace falta comprobar que la implementación lo cumple |

El contrato generado de la prueba mostró los límites del enfoque de código primero: para `GET /productos/{id}` solo documentaba la respuesta `200`, con el tipo de contenido `*/*`. **No aparecían** el `404`, el `412` ni el `428` que la API devuelve. Para que el contrato sea útil hay que anotar esas respuestas en el código, o escribir el contrato primero.

```mermaid
flowchart LR
    C["<b>Contrato OpenAPI</b><br/>revisado por el equipo"]
    S["<b>Servidor</b><br/>validado contra el contrato"]
    CL["<b>Clientes generados</b>"]
    M["<b>Servidor de prueba</b><br/>para trabajar en paralelo"]
    PR["<b>Pruebas de contrato</b><br/>en la CI"]
    C --> S
    C --> CL
    C --> M
    C --> PR
    PR -.->|"comprueba"| S
    class C idea
    class S servicio
    class CL,M componente
    class PR proceso
    class C foco
```

```nodos
C:
  concepto: contract-first
S:
  titulo: Servidor
  texto: Se genera el esqueleto desde el contrato o se valida cada petición y respuesta contra él.
CL:
  concepto: openapi
M:
  titulo: Servidor de prueba
  texto: Responde según los ejemplos del contrato. El frontend avanza sin esperar al backend.
PR:
  titulo: Pruebas de contrato
  texto: Comprueban en la CI que la implementación sigue cumpliendo el contrato, también tras cada cambio.
```

## Cambios compatibles e incompatibles

| Compatible (no rompe a nadie) | Incompatible (rompe a clientes) |
|---|---|
| Añadir un campo opcional a la respuesta | Quitar o renombrar un campo |
| Añadir un parámetro opcional | Hacer obligatorio un parámetro o un campo de entrada |
| Añadir un recurso o un método nuevo | Cambiar el tipo de un campo (`precio` de número a texto) |
| Aceptar más valores en la entrada | Aceptar menos valores, o cambiar el significado de uno |
| Añadir un valor a un enumerado… si los clientes lo toleran | Cambiar los códigos de estado o las URI |

Añadir campos solo es seguro si los clientes son **lectores tolerantes**: leen lo que necesitan e ignoran lo desconocido. Un cliente que valida la respuesta contra un esquema cerrado, o que falla con un valor de enumerado nuevo, se rompe con un cambio «compatible».

Para un cambio incompatible, la técnica **expandir y contraer** evita romper: se añade lo nuevo junto a lo viejo (`precio_centimos` además de `precio`), se migran los clientes y, cuando nadie usa lo viejo, se retira.

## Versionar y retirar

| Estrategia | Ejemplo | Comentario |
|---|---|---|
| En la ruta | `/v1/productos/8` | La más visible y fácil de enrutar y de cachear |
| En una cabecera | `Api-Version: 2026-11-01` | URI estables; menos visible |
| En el tipo de contenido | `Accept: application/vnd.tienda.v2+json` | Fiel a HTTP; incómodo de usar |

Lo importante no es dónde va la versión, sino **subirla lo menos posible**: casi todo se puede evolucionar con cambios compatibles. Cuando una versión se retira, se avisa en cada respuesta con cabeceras estándar:

```text
GET /v1/productos/2
Deprecation: @1798761600                          ← obsoleta desde el 1-1-2027 (RFC 9745)
Sunset: Sat, 01 May 2027 00:00:00 GMT             ← dejará de responder ese día (RFC 8594)
Link: </productos/2>; rel="successor-version"
```

`Deprecation` lleva una marca de tiempo Unix precedida de `@`; `Sunset`, una fecha HTTP. Los clientes pueden registrar avisos al verlas, y las métricas dicen quién sigue usando la versión antigua antes de apagarla.

## Puntos clave

- OpenAPI describe la API en un formato que leen personas y herramientas: documentación, clientes, servidores de prueba y validación.
- Leer el contrato encuentra errores: el de la prueba mostraba `precio` como opcional, y la API aceptaba productos sin precio.
- El contrato generado refleja el código, errores incluidos, y le faltan las respuestas no anotadas; el contrato primero obliga a diseñar antes.
- Añadir es compatible si los clientes son lectores tolerantes; quitar, renombrar o cambiar tipos rompe.
- Expandir y contraer permite hacer cambios incompatibles sin romper a nadie.
- Versiona poco; al retirar, avisa con `Deprecation`, `Sunset` y un enlace a la sucesora.

## Referencias

- OpenAPI Initiative, [OpenAPI Specification](https://spec.openapis.org/oas/latest.html).
- [springdoc-openapi](https://springdoc.org/).
- Martin Fowler, [Tolerant Reader](https://martinfowler.com/bliki/TolerantReader.html).
- IETF, [RFC 9745: The Deprecation HTTP Response Header Field](https://www.rfc-editor.org/rfc/rfc9745.html) y [RFC 8594: The Sunset HTTP Header Field](https://www.rfc-editor.org/rfc/rfc8594.html).
