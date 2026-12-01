# Paginación e idempotencia

## Objetivos de aprendizaje

- **3.1** Elegir entre paginación por desplazamiento y por cursor.
- **3.2** Diseñar filtros, ordenación y tamaños de página.
- **3.3** Hacer seguro el reintento de un POST con una clave de idempotencia.
- **3.4** Decidir qué hace el servidor cuando la clave se reutiliza.

Los resultados son de la API de catálogo en Spring Boot 4.2 y de una simulación en Python.

## Desplazamiento o cursor

| | Desplazamiento (`?pagina=3&tamano=20`) | Cursor (`?cursor=Mw&limite=20`) |
|---|---|---|
| Cómo avanza | Salta N elementos | Continúa tras el último elemento visto |
| Saltar a la página 37 | Sí | No |
| Si la colección cambia entre páginas | Se saltan o se repiten elementos | Ni se salta ni se repite nada |
| Coste en la base de datos | `OFFSET` recorre lo que salta: más lento cuanto más lejos | Un rango sobre un índice: constante |

El problema del desplazamiento, simulado con diez elementos y páginas de tres, cuando alguien borra el elemento 2 entre la primera y la segunda página:

```text
desplazamiento: [1, 2, 3] [5, 6, 7] → se salta el [4]
cursor:         [1, 2, 3] [4, 5, 6] → continúa tras el 3
```

La API de prueba pagina por cursor. Cada página devuelve el cursor de la siguiente, codificado en Base64 para que el cliente lo trate como **opaco** y no construya cursores por su cuenta:

```text
GET /productos?limite=3
{"datos":[{"id":1,…},{"id":2,…},{"id":3,…}],"siguiente":"Mw"}

GET /productos?limite=3&cursor=Mw
{"datos":[{"id":4,…},{"id":5,…},{"id":6,…}],"siguiente":"Ng"}
```

Cuando no hay más páginas, `siguiente` es `null`. Otra opción es la cabecera estándar `Link` con `rel="next"` (RFC 8288).

## Filtros, orden y límites

- **Filtros en la consulta:** `/productos?categoria=bicis&precio_max=500`.
- **Orden explícito y estable:** `?orden=-precio`, y siempre un desempate único (el id). Sin él, dos elementos con el mismo precio pueden cambiar de página entre peticiones.
- **Límite por defecto y máximo:** sin límite, un cliente puede pedir un millón de filas. La API de prueba usa 3 por defecto; en una real se elige un máximo y se rechaza o se recorta lo que lo supera.
- **Total opcional:** calcular el total exacto (`COUNT(*)`) es caro en tablas grandes. Muchas API no lo dan, o lo dan aparte.

## Reintentar un POST sin duplicar

Un cliente envía `POST /pedidos` y la conexión se corta antes de la respuesta. ¿Se creó el pedido? Si reintenta, puede crear dos. POST no es idempotente (tema de HTTP).

La solución es una **clave de idempotencia**: el cliente genera un identificador único por operación y lo envía en la cabecera `Idempotency-Key`. El servidor guarda la respuesta asociada a la clave y, si la clave vuelve a llegar, devuelve **la misma respuesta** sin repetir la operación.

```mermaid
sequenceDiagram
    participant C as Cliente
    participant API as API
    participant BD as Pedidos
    C->>API: POST /pedidos, Idempotency-Key 7b1c-pedido-42
    API->>BD: crea el pedido cd0aa425
    API--xC: la respuesta se pierde
    C->>API: reintento con la misma clave
    Note over API: clave conocida: devuelve la respuesta guardada
    API-->>C: 201, pedido cd0aa425
```

```nodos
C:
  titulo: Cliente
  texto: Genera una clave nueva por operación (un UUID) y la reutiliza en todos los reintentos de esa operación.
API:
  concepto: clave-idempotencia
BD:
  titulo: Pedidos
  texto: Tras los dos envíos, la API de prueba tenía un solo pedido.
```

En la prueba, dos envíos con la misma clave devolvieron el mismo pedido y el total de pedidos siguió en uno:

```text
POST /pedidos  Idempotency-Key: 7b1c-pedido-42  {"producto":1,"cantidad":2}  → 201 {"id":"cd0aa425",…}
POST /pedidos  Idempotency-Key: 7b1c-pedido-42  {"producto":1,"cantidad":2}  → 201 {"id":"cd0aa425",…}
GET  /pedidos/total                                                           → 1
```

## Cuando la clave se reutiliza mal

La cabecera `Idempotency-Key` se está normalizando en el IETF: a noviembre de 2026, el borrador del grupo de trabajo HTTPAPI va por la versión 08 y aún no es RFC. Propone estas respuestas:

| Situación | Respuesta |
|---|---|
| El recurso exige la clave y no llega | `400 Bad Request` |
| La clave ya se usó con **otra** petición distinta | `422 Unprocessable Content` |
| Llega la misma clave mientras la primera petición se está procesando | `409 Conflict` |

En la prueba, la misma clave con otra cantidad:

```text
POST /pedidos  Idempotency-Key: 7b1c-pedido-42  {"producto":1,"cantidad":5}
→ 422 {"detail":"La clave ya se usó con otra petición","status":422,"title":"Unprocessable Content"}
```

En producción, la clave y su respuesta se guardan en un almacén compartido (la base de datos, Redis) con una caducidad, por ejemplo de 24 horas. Si la API tiene varias instancias, un mapa en memoria como el de la prueba no sirve. La comprobación y la creación deben ser atómicas, para que dos reintentos simultáneos no creen dos pedidos.

## Puntos clave

- El desplazamiento permite saltar de página, pero salta o repite elementos si la colección cambia, y se vuelve lento cuanto más lejos.
- El cursor continúa tras el último elemento visto: estable y barato. Trátalo como opaco.
- Ordena siempre con un desempate único y pon un límite máximo de tamaño.
- Una clave de idempotencia hace seguro reintentar un POST: la misma clave devuelve la misma respuesta.
- Misma clave con otra petición: `422`; sin clave cuando se exige: `400`; en curso: `409`.
- Guarda las claves en un almacén compartido y con caducidad, y compruébalas de forma atómica.

## Referencias

- IETF, [The Idempotency-Key HTTP Header Field (borrador)](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/).
- IETF, [RFC 8288: Web Linking](https://www.rfc-editor.org/rfc/rfc8288.html).
- IETF, [RFC 9110, sección 9.2.2: métodos idempotentes](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2).
