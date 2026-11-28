# Recursos y REST

## Objetivos de aprendizaje

- **1.1** Explicar qué es REST y qué es una API HTTP «a la REST» en la práctica.
- **1.2** Modelar una API como recursos con URI estables.
- **1.3** Usar los métodos y los códigos de estado con su semántica.
- **1.4** Situar una API en el modelo de madurez de Richardson.

Los ejemplos son de una API de catálogo en **Spring Boot 4.2** con Java 25, arrancada en local y probada con curl. El código del controlador está al final de la lección.

## REST y las API HTTP

**REST** es un estilo de arquitectura que Roy Fielding describió en su tesis doctoral (2000) a partir del diseño de la web. Sus restricciones principales:

| Restricción | Qué pide |
|---|---|
| Cliente-servidor | Separar la interfaz del almacenamiento |
| Sin estado | Cada petición lleva todo lo necesario para entenderla |
| Cacheable | Las respuestas indican si se pueden guardar |
| Interfaz uniforme | Recursos identificados por URI, manipulados mediante representaciones, con mensajes autodescriptivos y enlaces |
| Sistema en capas | Puede haber intermediarios (proxies, cachés) sin que el cliente lo sepa |

Casi ninguna API que se llama «REST» cumple todas, en especial la de los enlaces (hipermedia). En la práctica, «API REST» suele significar una **API HTTP bien diseñada**: recursos, métodos con su significado y códigos de estado correctos. Es lo que trata este tema.

## Recursos y URI

Un **recurso** es cualquier cosa con identidad propia: un producto, un pedido, la colección de pedidos de un cliente. Se identifica con una URI, y la acción la dice el **método**, no la URI:

| Bien | Mal | Por qué |
|---|---|---|
| `GET /productos/8` | `GET /obtenerProducto?id=8` | La URI nombra el recurso; el método, la acción |
| `POST /productos` | `POST /productos/crear` | Crear en una colección es un POST a la colección |
| `DELETE /productos/8` | `GET /productos/8/borrar` | Un GET no debe cambiar estado |
| `GET /clientes/42/pedidos` | `GET /pedidosDeCliente?c=42` | La relación se expresa con la jerarquía |
| `POST /pedidos/7/cancelacion` | `POST /cancelarPedido` | Una acción que no encaja en CRUD se modela como un recurso nuevo |

Convenciones habituales: sustantivos en plural para las colecciones, minúsculas con guiones (`/lineas-de-pedido`), identificadores estables (no el nombre, que cambia) y los filtros en la consulta (`/productos?categoria=bicis`).

## Métodos y códigos

Las respuestas reales de la API de prueba:

```text
GET    /productos?limite=3        → 200 con una página de productos
POST   /productos                 → 201 Created, Location: /productos/8, ETag: "1"
POST   /productos (datos malos)   → 400, Content-Type: application/problem+json
PUT    /productos/1 sin If-Match  → 428 Precondition Required
GET    /productos/99              → 404
```

```mermaid
sequenceDiagram
    participant C as Cliente
    participant API as API de catálogo
    C->>API: POST /productos {"nombre":"Cesta","precio":25}
    API-->>C: 201 Created, Location /productos/8, ETag "1"
    C->>API: GET /productos/8
    API-->>C: 200, ETag "1"
    C->>API: PUT /productos/8, If-Match "1"
    API-->>C: 200, ETag "2"
```

```nodos
C:
  titulo: Cliente
  texto: Sigue la cabecera Location para encontrar el recurso creado y guarda el ETag para modificarlo después sin pisar a nadie.
API:
  concepto: recurso
```

| Método | Uso en una API | Respuesta típica |
|---|---|---|
| `GET` | Leer un recurso o una colección | `200`, `404` |
| `POST` | Crear en una colección, o lanzar una acción | `201` con `Location`, `202` si es asíncrono |
| `PUT` | Sustituir el recurso entero | `200` o `204` |
| `PATCH` | Cambiar parte del recurso | `200` o `204` |
| `DELETE` | Borrar | `204` |

`201 Created` con `Location` dice al cliente dónde está el recurso nuevo. `202 Accepted` indica que la operación se hará después (por ejemplo, un informe que tarda minutos) y suele devolver dónde consultar su estado.

## El modelo de madurez de Richardson

Leonard Richardson propuso, y Martin Fowler popularizó, una escala para valorar una API HTTP:

| Nivel | Qué tiene | Ejemplo |
|---|---|---|
| 0 | Un único punto de entrada; HTTP como transporte | `POST /api` con `{"accion":"obtenerProducto","id":8}` |
| 1 | Recursos | `POST /productos/8` para todo |
| 2 | Métodos y códigos de HTTP | `GET /productos/8` → `200`; `DELETE` → `204` |
| 3 | Hipermedia: la respuesta enlaza las acciones posibles | `{"id":8, "enlaces": {"cancelar": "/pedidos/8/cancelacion"}}` |

La API de prueba está en el **nivel 2**, como la mayoría de las API públicas. El nivel 3 ayuda a clientes genéricos, pero la mayoría de los clientes se escriben contra una documentación concreta y no lo aprovechan.

## El controlador

Las partes del controlador de Spring Boot que producen las respuestas anteriores:

```java
@PostMapping("/productos")
public ResponseEntity<Producto> crear(@Valid @RequestBody NuevoProducto nuevo) {
    long id;
    synchronized (this) { id = ++secuencia; }
    Producto p = new Producto(id, nuevo.nombre(), nuevo.precio(), 1);
    productos.put(id, p);
    return ResponseEntity.created(URI.create("/productos/" + id)).eTag("\"1\"").body(p);
}

@GetMapping("/productos/{id}")
public ResponseEntity<Producto> obtener(@PathVariable long id) {
    Producto p = Optional.ofNullable(productos.get(id))
            .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND, "No existe el producto " + id));
    return ResponseEntity.ok().eTag("\"" + p.version() + "\"").body(p);
}
```

## Puntos clave

- REST es un estilo con restricciones precisas; en la práctica, «API REST» suele significar una API HTTP con recursos, métodos y códigos bien usados.
- La URI nombra el recurso y el método dice la acción: nada de verbos en la ruta.
- Las acciones que no encajan en CRUD se modelan como recursos (`/pedidos/7/cancelacion`).
- Crear devuelve `201` con `Location`; una operación asíncrona, `202`.
- El modelo de Richardson va del nivel 0 (un único punto de entrada) al 3 (hipermedia); la mayoría de las API están en el 2.

## Referencias

- Roy T. Fielding, [Architectural Styles and the Design of Network-based Software Architectures, capítulo 5: REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).
- Martin Fowler, [Richardson Maturity Model](https://martinfowler.com/articles/richardsonMaturityModel.html).
- IETF, [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html).
