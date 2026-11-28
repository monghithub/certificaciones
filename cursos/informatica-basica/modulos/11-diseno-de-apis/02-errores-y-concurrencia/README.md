# Errores y concurrencia

## Objetivos de aprendizaje

- **2.1** Devolver los errores con Problem Details (RFC 9457) y elegir bien el código de estado.
- **2.2** Dar al cliente información útil sin filtrar detalles internos.
- **2.3** Evitar que dos clientes se pisen los cambios con ETag e `If-Match`.
- **2.4** Configurar Problem Details en Spring Boot.

Los resultados son de la API de catálogo de la lección anterior, en Spring Boot 4.2.

## Un formato para los errores

Cada API que inventa su propio formato de error obliga a cada cliente a aprender uno nuevo. El **RFC 9457** (*Problem Details for HTTP APIs*, que sustituye al RFC 7807) define uno común, con el tipo de contenido `application/problem+json`:

| Campo | Contenido |
|---|---|
| `type` | URI que identifica el tipo de problema y, si se puede, lleva a su documentación |
| `title` | Resumen del tipo de problema, igual para todos los casos de ese tipo |
| `status` | El código de estado HTTP |
| `detail` | Explicación de este caso concreto |
| `instance` | URI de esta ocurrencia del problema |

A esos se añaden los **miembros de extensión** que necesite cada tipo de problema. Con `spring.mvc.problemdetails.enabled=true`, un producto sin nombre y con precio negativo devolvió:

```text
HTTP/1.1 400
Content-Type: application/problem+json
{"detail":"Invalid request content.","status":400,"title":"Bad Request"}
```

Es válido, pero no dice **qué** está mal. Con un manejador propio que añade un `type` y la lista de errores:

```json
{
  "type": "https://tienda.example/problemas/validacion",
  "title": "Datos no válidos",
  "status": 400,
  "detail": "Hay campos no válidos",
  "errores": [
    {"campo": "nombre", "motivo": "must not be blank"},
    {"campo": "precio", "motivo": "must be greater than 0"}
  ]
}
```

El cliente puede marcar cada campo del formulario, y el `type` le permite distinguir este problema de otros con el mismo código 400.

## El código correcto

| Situación | Código |
|---|---|
| Petición mal formada (JSON roto) o datos que no cumplen las reglas | `400` (o `422` si el cuerpo se entiende pero su contenido no es válido) |
| Sin credenciales válidas | `401`, con `WWW-Authenticate` |
| Autenticado, pero sin permiso | `403` |
| El recurso no existe | `404` |
| Conflicto con el estado actual (por ejemplo, un nombre duplicado) | `409` |
| La versión que leíste ya no es la actual | `412` |
| Hace falta una condición (`If-Match`) y no se envió | `428` |
| Demasiadas peticiones | `429`, con `Retry-After` |
| Error inesperado del servidor | `500` |
| El servidor no puede atender ahora | `503`, con `Retry-After` |

Dos reglas para el contenido:

- **Nada de detalles internos** en `detail`: ni trazas de pila, ni consultas SQL, ni rutas de ficheros. Van al registro del servidor, con un identificador que el cliente pueda citar.
- **Un 404 en lugar de un 403** cuando el usuario no debe ni saber que el recurso existe, por ejemplo el pedido de otro cliente.

## Concurrencia optimista con If-Match

Ana y Luis abren a la vez el mismo producto, versión 1. Ana guarda el precio 300; después Luis guarda el 280 con los datos que leyó antes. Sin control, el cambio de Ana desaparece: es una **actualización perdida**.

La solución en HTTP es la **concurrencia optimista**: cada respuesta lleva el **ETag** de la versión, y para modificar, el cliente lo envía en **`If-Match`**.

```mermaid
sequenceDiagram
    participant A as Ana
    participant API as API
    participant L as Luis
    A->>API: GET /productos/1
    API-->>A: ETag "1"
    L->>API: GET /productos/1
    API-->>L: ETag "1"
    A->>API: PUT, If-Match "1", precio 300
    API-->>A: 200, ETag "2"
    L->>API: PUT, If-Match "1", precio 280
    API-->>L: 412 Precondition Failed
    Note over L: vuelve a leer, ve el 300 y decide
```

```nodos
A:
  titulo: Ana
  texto: Su cambio se aplica porque envía el ETag de la versión actual.
API:
  concepto: concurrencia-optimista-http
L:
  titulo: Luis
  texto: Recibe 412 porque leyó la versión 1, que ya no es la actual. Su cambio no pisa el de Ana.
```

Las respuestas reales de la API de prueba:

```text
PUT /productos/1 sin If-Match              → 428 Precondition Required
PUT /productos/1 con If-Match: "1"         → 200, ETag: "2"
PUT /productos/1 con If-Match: "1" otra vez → 412 {"detail":"El producto ha cambiado desde que lo leíste"}
```

Exigir `If-Match` (con `428` si falta) obliga a todos los clientes a pensar en la concurrencia. Es la misma idea que el bloqueo optimista de una base de datos con una columna de versión, llevada hasta el cliente.

## Problem Details en Spring Boot

| Pieza | Qué hace |
|---|---|
| `spring.mvc.problemdetails.enabled=true` | Las excepciones de Spring MVC se responden como Problem Details |
| `ResponseStatusException(HttpStatus.NOT_FOUND, "…")` | Lanza un error con su código; el texto va en `detail` |
| `ProblemDetail.forStatusAndDetail(…)` y `setProperty(…)` | Construye uno a medida, con miembros de extensión |
| `@RestControllerAdvice` con `@ExceptionHandler` | Traduce excepciones a Problem Details en un solo sitio |

Un detalle que costó encontrar: el manejador propio no se aplicaba, porque el que registra Spring Boot al activar la propiedad atendía antes la misma excepción. Hubo que anotar el propio con `@Order(Ordered.HIGHEST_PRECEDENCE)`:

```java
@RestControllerAdvice
@Order(Ordered.HIGHEST_PRECEDENCE)
public class Errores {
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ProblemDetail validacion(MethodArgumentNotValidException e) {
        ProblemDetail p = ProblemDetail.forStatusAndDetail(HttpStatus.BAD_REQUEST, "Hay campos no válidos");
        p.setType(URI.create("https://tienda.example/problemas/validacion"));
        p.setTitle("Datos no válidos");
        p.setProperty("errores", e.getBindingResult().getFieldErrors().stream()
                .map(f -> Map.of("campo", f.getField(), "motivo", String.valueOf(f.getDefaultMessage())))
                .toList());
        return p;
    }
}
```

## Puntos clave

- Usa Problem Details (`application/problem+json`): `type`, `title`, `status`, `detail` e `instance`, más los miembros que necesites.
- El `type` distingue problemas con el mismo código; los miembros de extensión dan el detalle (qué campos fallan).
- El código de estado dice la clase de error: 400 datos, 401 credenciales, 403 permiso, 404, 409 conflicto, 412 versión, 429 límite.
- No pongas trazas ni datos internos en la respuesta.
- ETag más `If-Match` evita las actualizaciones perdidas: 412 si la versión cambió, 428 si falta la condición.
- En Spring Boot, activa `spring.mvc.problemdetails.enabled` y centraliza los errores en un `@RestControllerAdvice` con prioridad.

## Referencias

- IETF, [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html).
- IETF, [RFC 9110, sección 13: peticiones condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#section-13) y [RFC 6585: código 428](https://www.rfc-editor.org/rfc/rfc6585.html).
- Spring Framework, [Error Responses](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html).
