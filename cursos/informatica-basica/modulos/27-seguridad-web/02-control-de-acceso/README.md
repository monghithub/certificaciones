# Control de acceso

## Objetivos de aprendizaje

- **2.1** Detectar y corregir referencias directas inseguras a objetos (IDOR).
- **2.2** Aplicar el control de acceso en el servidor y denegar por defecto.
- **2.3** Evitar la falsificación de peticiones del lado del servidor (SSRF).
- **2.4** Explicar CSRF y su mitigación.

## IDOR

Autenticar (saber **quién** eres) no es autorizar (saber **qué** puedes hacer). La ruta vulnerable comprueba el token, pero no de quién es el pedido:

```python
@app.get("/v/pedidos/{pid}")
def pedido_vulnerable(pid: int, authorization: str = Header()):
    usuario(authorization)                       # solo comprueba que hay sesión
    fila = bd.execute("select id, usuario, total from pedidos where id = ?", (pid,)).fetchone()
```

Ana, autenticada, pide el pedido 2:

```text
GET /v/pedidos/2   (token de ana)  →  {"id":2,"usuario":"luis","total":350.0}
```

Basta cambiar un número para ver los datos de otro. Es una **IDOR** (*Insecure Direct Object Reference*), uno de los fallos más frecuentes. La corrección filtra por el propietario **en la propia consulta**:

```python
fila = bd.execute("select … from pedidos where id = ? and usuario = ?", (pid, u)).fetchone()
if fila is None:
    raise HTTPException(404)
```

```text
GET /s/pedidos/2   (token de ana)  →  404
GET /s/pedidos/1   (token de ana)  →  {"id":1,"usuario":"ana","total":20.0}
```

Responder **404** y no 403 evita confirmar que el pedido 2 existe. Usar identificadores no consecutivos (UUID) dificulta adivinarlos, pero **no sustituye** a la comprobación.

## Reglas

- La comprobación va **en el servidor**, en cada petición, cerca de los datos.
- **Denegar por defecto**: una ruta sin regla explícita se rechaza. Mejor centralizar (un decorador, un filtro, `@PreAuthorize` en Spring) que repetir `if` en cada ruta.
- Comprobar también **las acciones**, no solo las lecturas: modificar, borrar, cambiar el precio, ascenderse a administrador.

## SSRF

Una función de «previsualizar enlace» descarga la URL que da el usuario. Desde **dentro** de la red, el servidor alcanza lo que el atacante no puede:

```text
GET /v/previsualizar?url=http://127.0.0.1:18202/admin
→ {"inicio":"\"PANEL INTERNO: claves=AKIA-EJEMPLO\""}
```

En la nube, el objetivo típico es el servicio de metadatos (`169.254.169.254`), que entrega credenciales temporales. La corrección usa una **lista de destinos permitidos**:

```mermaid
flowchart LR
    ATK["<b>Atacante</b><br/>fuera de la red"]
    subgraph RED["<b>Red interna</b>"]
        SRV["<b>Servidor</b><br/>previsualizar enlace"]
        ADM["<b>Panel interno</b><br/>127.0.0.1:18202/admin"]
        MET["<b>Metadatos de la nube</b><br/>169.254.169.254"]
    end
    ATK -->|"pide previsualizar 127.0.0.1:18202/admin"| SRV
    SRV -->|"lo descarga por él"| ADM
    SRV -.-> MET
    ATK -.-x|"no llega directamente"| ADM
    class ATK aviso
    class SRV servicio
    class ADM,MET dato
    class SRV foco
```

```nodos
ATK:
  titulo: Atacante
  texto: No alcanza la red interna, pero controla la URL que el servidor descarga.
RED:
  titulo: Red interna
  texto: Lo que el servidor ve desde dentro y el atacante no.
SRV:
  concepto: ssrf
ADM:
  titulo: Panel interno
  texto: En la prueba devolvió «PANEL INTERNO, claves=AKIA-EJEMPLO» a través de la previsualización.
MET:
  titulo: Servicio de metadatos
  texto: El objetivo típico en la nube, porque entrega credenciales temporales.
```

```python
p = urlparse(url)
if p.scheme != "https" or p.hostname not in PERMITIDOS:
    raise HTTPException(400, "destino no permitido")
httpx.get(url, timeout=3, follow_redirects=False)
```

```text
GET /s/previsualizar?url=http://127.0.0.1:18202/admin  →  {"detail":"destino no permitido"}
```

Sin seguir redirecciones, porque un dominio permitido podría redirigir a uno interno. Las listas de **prohibidos** («todo menos 127.0.0.1») fallan: hay muchas formas de escribir la misma dirección. Como capa adicional, limita por red a dónde puede conectar el servidor.

## CSRF

En **CSRF** (*Cross-Site Request Forgery*), una página maliciosa hace que el navegador de la víctima envíe una petición a tu sitio, y el navegador adjunta sus cookies de sesión. Defensas:

- Cookies de sesión con **`SameSite=Lax`** o `Strict`: el navegador no las envía en peticiones iniciadas desde otros sitios (salvo, con `Lax`, en navegaciones de nivel superior con GET).
- **Tokens anti-CSRF** en los formularios que cambian estado.
- No cambiar estado con GET.

Las APIs que se autentican con un token en la cabecera `Authorization` (no con cookies) no son vulnerables a CSRF, porque el navegador no añade esa cabecera solo.

```mermaid
sequenceDiagram
    participant V as Navegador de la víctima
    participant MAL as Página maliciosa
    participant SITIO as Tu sitio
    V->>SITIO: inicia sesión
    SITIO-->>V: cookie de sesión
    V->>MAL: visita otra página
    MAL-->>V: formulario oculto que envía a tu sitio
    V->>SITIO: POST que cambia estado (el navegador adjunta la cookie)
    alt sin defensas
        SITIO-->>V: acepta: parece una petición de la víctima
    else SameSite=Lax y token anti-CSRF
        SITIO-->>V: rechaza: falta la cookie o el token
    end
```

```nodos
V:
  titulo: Navegador de la víctima
  texto: Adjunta las cookies del sitio aunque la petición la origine otra página. Esa es la raíz del problema.
MAL:
  titulo: Página maliciosa
  texto: No puede leer la respuesta ni la cookie. Le basta con provocar la petición.
SITIO:
  concepto: csrf
```

## Puntos clave

- Autenticar no es autorizar: comprueba la propiedad en cada petición, en el servidor.
- Filtra por propietario en la consulta y responde 404; los UUID no sustituyen a la comprobación.
- Deniega por defecto y centraliza las reglas.
- SSRF: lista de destinos permitidos, sin seguir redirecciones, y límites de red.
- CSRF: `SameSite`, tokens anti-CSRF y nada de cambios de estado por GET.

## Referencias

- OWASP, [A01:2025 Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/).
- OWASP, [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).
- OWASP, [SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).
- OWASP, [CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).
- MDN, [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie).
