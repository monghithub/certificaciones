# Cookies y sesiones

## Objetivos de aprendizaje

- **3.1** Explicar cómo las cookies dan estado a un protocolo que no lo tiene.
- **3.2** Configurar los atributos de una cookie: Domain, Path, Expires y Max-Age, Secure y HttpOnly.
- **3.3** Elegir el valor de SameSite y predecir cuándo envía el navegador la cookie.
- **3.4** Comparar una sesión con cookie y un token en la cabecera Authorization.

Las cookies se definen en el **RFC 6265**. El atributo `SameSite` y los prefijos de nombre vienen de su revisión, **rfc6265bis**: a noviembre de 2026 el IETF ya la ha aprobado y espera número de RFC en la cola del RFC Editor, y los navegadores ya la aplican. Los resultados son de Chromium contra el servidor de prueba.

## Estado sobre un protocolo sin estado

HTTP no recuerda nada entre peticiones. La cookie lo resuelve así:

1. El servidor responde con `Set-Cookie: sesion=abc123; Path=/; HttpOnly; SameSite=Lax`.
2. El navegador la guarda.
3. En las peticiones siguientes al mismo sitio, la reenvía: `Cookie: sesion=abc123`.

Con eso el servidor reconoce al usuario: busca `abc123` en su almacén de sesiones. El valor debe ser **aleatorio e imposible de adivinar**, y no debe contener datos que el usuario pueda cambiar (como `rol=admin`).

## Atributos

| Atributo | Efecto |
|---|---|
| `Expires=fecha` / `Max-Age=segundos` | Cuándo caduca. Sin ninguno de los dos es una **cookie de sesión**: se borra al cerrar el navegador |
| `Domain=tienda.example` | La envía también a los subdominios. Sin `Domain`, solo al host exacto que la creó, que es lo más restrictivo |
| `Path=/` | Solo en las rutas que empiezan así. No es una barrera de seguridad |
| `Secure` | Solo por HTTPS |
| `HttpOnly` | JavaScript no la ve en `document.cookie`, aunque se sigue enviando en las peticiones |
| `SameSite=Strict\|Lax\|None` | Si se envía en peticiones que vienen de otro sitio (ver abajo) |

`HttpOnly` comprobado: con `sesion` marcada como `HttpOnly` y `estricta` sin marcar, `document.cookie` en la página del sitio devolvió solo `"estricta=1"`, aunque el servidor recibió las dos. Si un atacante consigue ejecutar JavaScript en la página (XSS), no puede leer la cookie de sesión.

Los **prefijos** de rfc6265bis añaden garantías que el navegador comprueba: una cookie `__Host-sesion` solo se acepta con `Secure`, `Path=/` y sin `Domain`, así que no puede fijarla un subdominio.

## SameSite

Un **sitio** es el esquema más el dominio registrable: `https://tienda.example` y `https://api.tienda.example` son del mismo sitio, aunque de distinto origen (lección 4). En la prueba se usaron `127.0.0.1` y `localhost`, que son sitios distintos.

| Valor | Se envía desde otro sitio |
|---|---|
| `Strict` | No. Ni siquiera al seguir un enlace |
| `Lax` | Solo en navegaciones de nivel superior con métodos seguros (seguir un enlace con GET) |
| `None` | Sí, siempre. Exige `Secure` |

El servidor fijó `sesion` con `SameSite=Lax` y `estricta` con `SameSite=Strict`. Lo que recibió en cada caso:

```text
desde el mismo sitio, GET               →  sesion=abc123; estricta=1
desde otro sitio, siguiendo un enlace   →  sesion=abc123
desde otro sitio, formulario POST       →  sin cookie
desde otro sitio, fetch con credentials →  sin cookie
```

```mermaid
flowchart LR
    P["<b>Petición a tu sitio</b>"]
    MS{"<b>¿Viene del<br/>mismo sitio?</b>"}
    NAV{"<b>¿Navegación de nivel<br/>superior con GET?</b>"}
    TODAS["<b>Lax y Strict</b><br/>se envían"]
    LAX["<b>Solo Lax</b><br/>se envía"]
    NING["<b>Ni Lax ni Strict</b><br/>solo None"]
    P --> MS
    MS -->|"sí"| TODAS
    MS -->|"no"| NAV
    NAV -->|"sí: un enlace"| LAX
    NAV -->|"no: POST, fetch, iframe"| NING
    class P actor
    class MS,NAV decision
    class TODAS,LAX componente
    class NING aviso
    class NAV foco
```

```nodos
P:
  titulo: Petición
  texto: El navegador decide qué cookies adjunta según de dónde parte la petición y de qué tipo es.
MS:
  titulo: ¿Mismo sitio?
  texto: Mismo esquema y mismo dominio registrable. Dos subdominios del mismo dominio son el mismo sitio.
NAV:
  concepto: samesite
TODAS:
  titulo: Mismo sitio
  texto: Viajan las cookies Strict y las Lax.
LAX:
  titulo: Enlace desde otro sitio
  texto: El usuario llega a tu web con su sesión iniciada (Lax), pero sin las cookies Strict.
NING:
  titulo: POST o petición en segundo plano
  texto: "Es el caso de un ataque CSRF: el formulario POST de la prueba llegó al servidor sin cookie, así que no pudo actuar en nombre del usuario."
```

`Lax` es un buen punto de partida para la cookie de sesión: el usuario que llega por un enlace sigue identificado y un formulario de otro sitio no puede actuar en su nombre (**CSRF**). Chromium trata como `Lax` las cookies sin `SameSite`, pero no todos los navegadores lo hacen: indícalo de forma explícita. `SameSite` no sustituye a un token anti-CSRF en los formularios importantes; es una capa más.

## Cookie o token

| | Sesión con cookie | Token en `Authorization: Bearer …` |
|---|---|---|
| Quién lo envía | El navegador, solo | El código del cliente, de forma explícita |
| Riesgo de CSRF | Sí, por eso existe `SameSite` | No: el navegador no añade la cabecera por su cuenta |
| Riesgo si hay XSS | Con `HttpOnly`, el script no la lee, aunque puede hacer peticiones | Si el token está en `localStorage`, el script lo lee y lo roba |
| Revocar | Borrar la sesión en el servidor | Difícil si el token es autocontenido (JWT) y largo |
| Uso típico | Aplicaciones web con servidor propio | APIs consumidas por otros servicios o aplicaciones móviles |

Para una aplicación web clásica, una cookie `HttpOnly; Secure; SameSite=Lax` con un identificador aleatorio es la opción más sencilla y segura. Los flujos de tokens se ven en el tema de OAuth 2.0 y OpenID Connect.

## Puntos clave

- `Set-Cookie` pide guardar una cookie; el navegador la devuelve en `Cookie`.
- El valor de una cookie de sesión debe ser aleatorio, nunca datos que el usuario pueda manipular.
- Sin `Expires` ni `Max-Age`, la cookie desaparece al cerrar el navegador.
- `Secure` la limita a HTTPS; `HttpOnly` la oculta a JavaScript.
- `SameSite=Lax` la envía al seguir un enlace desde otro sitio, pero no en un POST ni en un fetch desde otro sitio; `Strict`, nunca desde otro sitio; `None` exige `Secure`.
- Sin `Domain`, la cookie es solo del host exacto; con `Domain`, también de sus subdominios.
- Las cookies dan riesgo de CSRF; los tokens en `localStorage`, de robo por XSS.

## Referencias

- IETF, [RFC 6265: HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265).
- IETF, [Cookies: HTTP State Management Mechanism (rfc6265bis)](https://datatracker.ietf.org/doc/draft-ietf-httpbis-rfc6265bis/).
- MDN, [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) y [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies).
- web.dev, [SameSite cookies explained](https://web.dev/articles/samesite-cookies-explained).
