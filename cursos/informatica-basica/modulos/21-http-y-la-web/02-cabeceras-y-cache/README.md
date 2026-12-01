# Cabeceras y caché

## Objetivos de aprendizaje

- **2.1** Usar las cabeceras de representación y de negociación: Content-Type, Accept y la compresión.
- **2.2** Controlar la caché con Cache-Control y distinguir max-age, no-cache, no-store, private y public.
- **2.3** Revalidar una respuesta con ETag o Last-Modified y entender el 304.
- **2.4** Saber qué hace Vary y por qué importa en las cachés compartidas.

La caché se define en el **RFC 9111**, y las peticiones condicionales, en el RFC 9110. Los resultados son de curl 8.18 y de Chromium contra el servidor de prueba de la lección anterior.

## Representación y negociación

Un recurso puede tener varias **representaciones** (JSON o HTML, en español o en inglés, comprimida o no). Las cabeceras dicen cuál se pide y cuál se envía:

| Cabecera | Quién la envía | Para qué |
|---|---|---|
| `Content-Type` | Quien envía un cuerpo | Formato del cuerpo: `application/json`, `text/html; charset=utf-8` |
| `Accept` | Cliente | Formatos que acepta, con preferencia opcional (`q=0.8`) |
| `Accept-Encoding` / `Content-Encoding` | Cliente / servidor | Compresión aceptada y usada: `gzip`, `br`, `zstd` |
| `Accept-Language` / `Content-Language` | Cliente / servidor | Idioma pedido y servido |
| `Content-Length` | Quien envía un cuerpo | Tamaño del cuerpo en bytes |

Un error habitual es enviar JSON sin `Content-Type: application/json`: muchos servidores no lo interpretan como JSON y responden 400 o 415 (*Unsupported Media Type*).

## Cache-Control

Guardar una respuesta y reutilizarla ahorra viajes y carga. La cabecera **`Cache-Control`** de la respuesta dice cómo:

| Directiva | Significado |
|---|---|
| `max-age=60` | La respuesta es **fresca** durante 60 segundos: se puede reutilizar sin preguntar |
| `no-cache` | Se puede guardar, pero hay que **revalidarla** con el servidor antes de cada uso |
| `no-store` | No se debe guardar en ninguna caché |
| `private` | Solo la caché del propio usuario (el navegador); no un proxy o una CDN |
| `public` | Cualquier caché puede guardarla, incluidas las compartidas |
| `s-maxage=300` | Como `max-age`, pero solo para las cachés compartidas |
| `must-revalidate` | Una vez caducada, no se puede servir sin revalidar, ni siquiera si el servidor no responde |

La confusión más frecuente es `no-cache` frente a `no-store`. **`no-cache` no impide guardar**: obliga a preguntar antes de reutilizar. Para datos sensibles (una página con datos bancarios) la directiva correcta es `no-store`.

En Chromium, con `Cache-Control: max-age=60` en `/productos/1`:

```text
1.º fetch                        → llega al servidor
2.º fetch, dentro de max-age     → no llega: lo sirve la caché del navegador
3.º fetch con cache: 'no-cache'  → llega con If-None-Match; el servidor responde 304
4.º fetch con cache: 'no-store'  → llega sin condiciones; respuesta completa
```

Los cuatro devolvieron 200 a JavaScript: cuando el servidor contesta 304, el navegador entrega la copia que tenía.

## Revalidar: ETag, Last-Modified y 304

Cuando una respuesta deja de ser fresca, no hace falta descargarla otra vez si no ha cambiado. El cliente hace una **petición condicional** con el validador que recibió:

| Validador en la respuesta | Condición en la petición | Comparación |
|---|---|---|
| `ETag: "90d8299fa0d86f5d"` | `If-None-Match: "90d8299fa0d86f5d"` | ¿Sigue siendo la misma versión? |
| `Last-Modified: Sat, 21 Nov 2026 00:50:19 GMT` | `If-Modified-Since: …` | ¿Ha cambiado desde esa fecha? |

Si no ha cambiado, el servidor responde **304 Not Modified sin cuerpo**:

```text
GET /productos/1  If-None-Match: "90d8299fa0d86f5d"  →  304 Not Modified, Content-Length: 0
GET /productos/1  If-None-Match: "otro"              →  200 OK, con el producto
```

```mermaid
sequenceDiagram
    participant N as Navegador
    participant S as Servidor
    N->>S: GET /productos/1
    S-->>N: 200, ETag "90d8…", Cache-Control max-age=60
    Note over N: 60 s: la copia es fresca y se reutiliza sin preguntar
    N->>S: GET /productos/1, If-None-Match "90d8…"
    S-->>N: 304 Not Modified, sin cuerpo
    Note over N: usa la copia guardada otros 60 s
```

```nodos
N:
  concepto: peticion-condicional
S:
  concepto: etag
```

El ETag es preferible a la fecha: `Last-Modified` tiene precisión de segundos y un fichero puede cambiar dos veces en el mismo segundo. Un ETag que empieza por `W/` es **débil**: indica equivalencia, no igualdad byte a byte (por ejemplo, la misma página comprimida de dos formas).

## Vary y las cachés compartidas

Entre el navegador y el servidor puede haber **cachés compartidas**: un proxy inverso, una CDN. Guardan una respuesta y la sirven a muchos usuarios. La cabecera **`Vary`** les dice qué cabeceras de la petición cambian la respuesta:

```text
Vary: Accept-Encoding
```

Con ella, la caché guarda una copia comprimida con `br` y otra sin comprimir, y sirve a cada cliente la que pidió. Sin `Vary`, podría entregar la versión comprimida a un cliente que no sabe descomprimirla.

Dos riesgos al diseñar la caché:

- Una respuesta con datos de un usuario no debe acabar en una caché compartida: marca `private` (o `no-store`).
- `Vary: Cookie` o `Vary: User-Agent` producen casi una copia por usuario y anulan el beneficio de la caché.

## Puntos clave

- `Content-Type` dice qué se envía; `Accept`, qué se acepta.
- `max-age` da un tiempo de frescura en el que la copia se usa sin preguntar.
- `no-cache` permite guardar, pero obliga a revalidar; `no-store` prohíbe guardar.
- `private` excluye las cachés compartidas; úsalo con cualquier respuesta que dependa del usuario.
- Una petición condicional con `If-None-Match` o `If-Modified-Since` recibe 304 sin cuerpo si nada ha cambiado.
- El ETag es más preciso que `Last-Modified`.
- `Vary` indica qué cabeceras de la petición cambian la respuesta, para que una caché compartida no mezcle versiones.

## Referencias

- IETF, [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111).
- IETF, [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), secciones 8.8 (validadores) y 13 (peticiones condicionales).
- MDN, [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching).
