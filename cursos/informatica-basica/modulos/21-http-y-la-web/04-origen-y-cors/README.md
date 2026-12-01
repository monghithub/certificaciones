# El origen y CORS

## Objetivos de aprendizaje

- **4.1** Determinar si dos URL son del mismo origen y qué impide la política del mismo origen.
- **4.2** Distinguir una petición simple de una que necesita verificación previa.
- **4.3** Configurar las cabeceras CORS del servidor.
- **4.4** Explicar qué protege CORS y qué no.

CORS se define en el **estándar Fetch** del WHATWG. Todos los resultados son de Chromium sin interfaz: una página en `http://127.0.0.1:8202` hace peticiones a una API en `http://127.0.0.1:8201`. El registro del servidor muestra qué peticiones llegaron.

## El origen

El **origen** de una URL es la terna **esquema + host + puerto**:

| URL comparada con `https://tienda.example` | ¿Mismo origen? | Motivo |
|---|---|---|
| `https://tienda.example/pedidos` | Sí | Solo cambia la ruta |
| `http://tienda.example` | No | Otro esquema |
| `https://api.tienda.example` | No | Otro host, aunque sea un subdominio |
| `https://tienda.example:8443` | No | Otro puerto |

La **política del mismo origen** impide que el JavaScript de una página **lea** las respuestas de otro origen. Sin ella, cualquier web que visitaras podría hacer `fetch` a tu banco, donde tienes la sesión iniciada, y leer tus movimientos.

Fíjate en el verbo: la política impide **leer**, no **enviar**. Una página puede mandar peticiones a otros orígenes desde siempre (formularios, imágenes, scripts). Por eso el origen y el sitio (el de `SameSite`, lección 3) son dos ideas distintas que protegen cosas distintas.

## CORS: el servidor da permiso

**CORS** (*Cross-Origin Resource Sharing*) es la forma en que un servidor dice al navegador «este otro origen puede leer mis respuestas». La cabecera básica:

```text
Access-Control-Allow-Origin: http://127.0.0.1:8202
```

Primera prueba, dos `GET` desde la página:

```text
GET /productos/1   (sin cabeceras CORS)                  →  TypeError: Failed to fetch
GET /cors          (con Access-Control-Allow-Origin)     →  200 {"ok":true}
```

En los dos casos **la petición llegó al servidor**. En el primero, el navegador recibió la respuesta y no la entregó al script; la consola mostró «*has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present*».

## Peticiones simples y verificación previa

Hay peticiones que una página podía hacer antes de que existiera CORS, como un formulario. Para esas, el navegador envía la petición y luego decide si el script puede leer la respuesta. Son las **peticiones simples**:

- método `GET`, `HEAD` o `POST`;
- solo cabeceras de una lista segura, como `Accept`, `Accept-Language`, `Content-Language` o `Content-Type`;
- y, si hay `Content-Type`, solo `application/x-www-form-urlencoded`, `multipart/form-data` o `text/plain`.

Todo lo demás (un `PUT`, un `DELETE`, una cabecera propia como `X-Token`, un `POST` con `application/json`) necesita una **verificación previa** (*preflight*): antes de la petición real, el navegador pregunta con `OPTIONS`.

```mermaid
sequenceDiagram
    participant JS as Página en 127.0.0.1:8202
    participant N as Navegador
    participant API as API en 127.0.0.1:8201
    JS->>N: fetch PUT con cabecera X-Token
    N->>API: OPTIONS, Origin y Access-Control-Request-Method PUT
    API-->>N: 204, Allow-Origin, Allow-Methods PUT, Allow-Headers X-Token
    N->>API: PUT con X-Token
    API-->>N: 200 con Access-Control-Allow-Origin
    N-->>JS: entrega la respuesta
```

```nodos
JS:
  concepto: politica-mismo-origen
N:
  concepto: preflight
API:
  concepto: cors
```

Lo que llegó al servidor en cada caso:

| Caso | Peticiones recibidas | Resultado en la página |
|---|---|---|
| PUT con `X-Token`, el preflight no da permiso | Solo `OPTIONS` | Error. El `PUT` **no se envió** |
| PUT con `X-Token`, el preflight da permiso, la respuesta sin CORS | `OPTIONS` y `PUT` | Error, aunque el `PUT` **se ejecutó** |
| PUT con `X-Token`, preflight y respuesta con CORS | `OPTIONS` y `PUT` | `200 {"actualizado":true}` |
| POST con `Content-Type: text/plain` (simple) | `POST`, sin preflight | Error al leer, pero el `POST` **se ejecutó** |

## Las cabeceras del servidor

| Cabecera | En qué respuesta | Para qué |
|---|---|---|
| `Access-Control-Allow-Origin` | Preflight y respuesta real | El origen permitido, o `*` |
| `Access-Control-Allow-Methods` | Preflight | Métodos permitidos además de los simples |
| `Access-Control-Allow-Headers` | Preflight | Cabeceras de petición permitidas |
| `Access-Control-Max-Age` | Preflight | Cuántos segundos puede reutilizar el navegador este permiso |
| `Access-Control-Allow-Credentials: true` | Preflight y respuesta real | Permite enviar cookies y leer la respuesta con ellas |
| `Access-Control-Expose-Headers` | Respuesta real | Cabeceras de la respuesta que el script puede leer |

Con credenciales (cookies), `Access-Control-Allow-Origin` **no puede ser `*`**: tiene que ser el origen concreto. Un servidor que copia cualquier `Origin` que recibe en `Allow-Origin` junto con `Allow-Credentials: true` desactiva la protección para todo el mundo. Usa una **lista de orígenes permitidos**.

## Lo que CORS no protege

- **No protege el servidor.** Las peticiones simples se ejecutan antes de que el navegador mire las cabeceras: el `POST` con `text/plain` de la prueba llegó y se ejecutó. La autorización se decide en el servidor, para cada petición.
- **No es una defensa contra CSRF.** Un formulario de otro sitio puede enviar un POST a tu aplicación; contra eso están `SameSite` y los tokens anti-CSRF.
- **Solo lo aplican los navegadores.** curl, Postman o un servidor ignoran CORS por completo.

CORS **relaja** la política del mismo origen para que tu propio *frontend* pueda leer tu API desde otro origen. No añade seguridad a la API.

## Puntos clave

- Origen es esquema, host y puerto; un subdominio es otro origen.
- La política del mismo origen impide leer respuestas de otro origen, no enviar peticiones.
- Las peticiones simples se envían directamente; las demás, solo si la verificación previa `OPTIONS` las permite.
- La respuesta real también necesita `Access-Control-Allow-Origin`, o el script no la puede leer aunque se haya ejecutado.
- Con cookies, `Allow-Origin` no puede ser `*` y nunca debe copiar el `Origin` recibido sin comprobarlo.
- CORS no protege la API ni evita CSRF: la autorización va en el servidor.

## Referencias

- WHATWG, [Fetch Standard: CORS protocol](https://fetch.spec.whatwg.org/#http-cors-protocol).
- MDN, [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS).
- MDN, [Same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy).
