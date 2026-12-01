# Peticiones y respuestas

## Objetivos de aprendizaje

- **1.1** Describir las partes de una petición y de una respuesta HTTP.
- **1.2** Elegir el método según su semántica: seguro, idempotente o ninguno de los dos.
- **1.3** Interpretar los códigos de estado por su clase y distinguir los más habituales.
- **1.4** Inspeccionar el tráfico HTTP con curl.

Todo lo que se muestra aquí se ha comprobado con curl 8.18 contra un pequeño servidor escrito con la biblioteca estándar de Python. La semántica de HTTP (métodos, códigos y cabeceras) se define en el **RFC 9110** y es la misma en HTTP/1.1, HTTP/2 y HTTP/3. Lo que cambia entre versiones es cómo viajan los mensajes (lección 5).

## Un intercambio completo

HTTP es un protocolo de **petición y respuesta**: el cliente pide y el servidor contesta. Con `curl -v` se ve el intercambio en HTTP/1.1, donde los mensajes son texto:

```text
> GET /productos/1 HTTP/1.1
> Host: 127.0.0.1:8201
> User-Agent: curl/8.18.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Content-Type: application/json
< ETag: "90d8299fa0d86f5d"
< Cache-Control: max-age=60
< Content-Length: 47
<
{"id": 1, "nombre": "Bicicleta", "precio": 300}
```

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: línea de petición: GET /productos/1 HTTP/1.1
    C->>S: cabeceras: Host, Accept…
    Note over C,S: línea en blanco y, si lo hay, cuerpo
    S-->>C: línea de estado: HTTP/1.1 200 OK
    S-->>C: cabeceras: Content-Type, ETag, Cache-Control…
    S-->>C: cuerpo: el JSON del producto
```

```nodos
C:
  titulo: Cliente
  texto: Un navegador, curl u otro servicio. Indica el método, el recurso y, en HTTP/1.1, el host, que es obligatorio.
S:
  concepto: http
```

| Parte | En la petición | En la respuesta |
|---|---|---|
| Primera línea | Método, destino y versión | Versión, código de estado y frase |
| Cabeceras | `Host`, `Accept`, `Authorization`, `Cookie`… | `Content-Type`, `Cache-Control`, `Set-Cookie`… |
| Cuerpo | Opcional: los datos de un POST o un PUT | La representación del recurso, si la hay |

Cada petición es **independiente**: HTTP no tiene estado. Para recordar quién es el usuario entre peticiones hacen falta cookies o tokens (lección 3).

## Métodos

El método dice qué se pide hacer con el recurso. El RFC 9110 define dos propiedades que importan en la práctica:

- **Seguro:** de solo lectura. El cliente no pide ningún cambio.
- **Idempotente:** repetir la petición tiene el mismo efecto que hacerla una vez. Un cliente puede reintentarla si no sabe si llegó.

| Método | Uso | Seguro | Idempotente |
|---|---|---|---|
| `GET` | Obtener una representación | Sí | Sí |
| `HEAD` | Como GET, pero solo las cabeceras | Sí | Sí |
| `OPTIONS` | Qué admite el recurso | Sí | Sí |
| `POST` | Procesar datos: crear, enviar un formulario… | No | No |
| `PUT` | Crear o sustituir el recurso entero | No | Sí |
| `DELETE` | Borrar el recurso | No | Sí |
| `PATCH` | Modificar parte del recurso (RFC 5789) | No | No, en general |

`DELETE` es idempotente aunque la segunda llamada devuelva otro código: lo que cuenta es el **efecto** en el servidor, que tras la primera ya está borrado. `POST`, en cambio, puede crear un pedido nuevo en cada intento; por eso un pago o un pedido necesitan una clave de idempotencia propia si se quieren reintentar.

Un `GET` que cambia estado (`/borrar?id=3`) rompe el contrato: los navegadores lo precargan, los rastreadores lo siguen y las cachés lo repiten.

## Códigos de estado

La primera cifra da la **clase**. Un cliente que no conoce un código concreto lo trata como el `x00` de su clase.

| Clase | Significado | Ejemplos |
|---|---|---|
| 1xx | Informativo | `100 Continue` |
| 2xx | Éxito | `200 OK`, `201 Created`, `204 No Content` |
| 3xx | Redirección | `301`, `302`, `304 Not Modified`, `307`, `308` |
| 4xx | Error del cliente | `400`, `401`, `403`, `404`, `405`, `409`, `429` |
| 5xx | Error del servidor | `500`, `502`, `503`, `504` |

Respuestas reales del servidor de prueba:

```text
POST /productos  {"nombre":"Casco","precio":40}  →  201 Created, Location: /productos/2
POST /productos  no es json                      →  400, {"error":"JSON no valido"}
GET  /productos/9                                →  404, {"error":"no existe"}
PUT  /productos/1                                →  405 Method Not Allowed, Allow: GET, HEAD
DELETE /productos/2                              →  204 No Content
GET  /antigua                                    →  301 Moved Permanently, Location: /productos/1
```

Parejas que se confunden a menudo:

| Pareja | Diferencia |
|---|---|
| `401` y `403` | `401`: no hay credenciales válidas (el servidor debe indicar cómo autenticarse con `WWW-Authenticate`). `403`: se sabe quién eres, pero no tienes permiso |
| `301`/`302` y `308`/`307` | Las cuatro redirigen. `308` y `307` prohíben cambiar el método; con `301` y `302` los clientes pueden pasar un POST a GET |
| `400` y `422` | `400`: la petición está mal formada. `422`: se entiende, pero su contenido no es válido |
| `500` y `503` | `500`: error inesperado. `503`: el servidor no puede atender ahora, a menudo con `Retry-After` |

## Inspeccionar con curl

| Opción | Qué hace |
|---|---|
| `-v` | Muestra la petición (`>`) y la respuesta (`<`) con sus cabeceras |
| `-i` | Incluye las cabeceras de la respuesta en la salida |
| `-I` | Hace un `HEAD`: solo cabeceras |
| `-X MÉTODO` | Cambia el método de la petición |
| `-d datos` | Envía un cuerpo, y por defecto usa POST |
| `-H 'Cabecera: valor'` | Añade una cabecera |
| `-L` | Sigue las redirecciones |
| `-w '%{http_code}'` | Imprime datos de la transferencia, como el código |

Una trampa comprobada: `curl -X HEAD url` **se queda esperando**. Cambia la palabra del método, pero curl sigue esperando el cuerpo que anuncia `Content-Length`, y un HEAD nunca lo trae. El manual de curl lo advierte: para un HEAD se usa `-I`.

## Puntos clave

- Una petición tiene método, destino, cabeceras y cuerpo opcional; una respuesta, código de estado, cabeceras y cuerpo.
- HTTP no tiene estado: cada petición se entiende sola.
- Los métodos seguros solo leen. Los idempotentes se pueden repetir sin cambiar el resultado: GET, HEAD, OPTIONS, PUT y DELETE, pero no POST.
- Un GET nunca debe cambiar estado.
- La primera cifra del código da la clase: 2xx éxito, 3xx redirección, 4xx error del cliente y 5xx error del servidor.
- 401 es «no sé quién eres» y 403 es «sé quién eres y no puedes».
- `curl -v` muestra el intercambio completo; para un HEAD se usa `-I`, no `-X HEAD`.

## Referencias

- IETF, [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) (métodos, propiedades y códigos de estado).
- IETF, [RFC 9112: HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112) (formato de los mensajes).
- MDN, [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status).
- curl, [manual de curl](https://curl.se/docs/manpage.html).
