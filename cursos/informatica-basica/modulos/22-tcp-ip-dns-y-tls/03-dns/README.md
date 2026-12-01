# DNS

## Objetivos de aprendizaje

- **3.1** Describir cómo se resuelve un nombre, desde la raíz hasta el servidor autoritativo.
- **3.2** Reconocer los tipos de registro más habituales y cuándo usar cada uno.
- **3.3** Explicar el TTL y sus consecuencias al cambiar un registro.
- **3.4** Consultar el DNS con dig e interpretar la respuesta.

El DNS se define en los **RFC 1034 y 1035**. Las consultas se hicieron con dig 9.20 contra el resolvedor local del sistema y contra un resolvedor público.

## De la raíz al servidor autoritativo

El DNS es una **base de datos distribuida y jerárquica**. Nadie tiene todos los nombres: cada nivel sabe a quién **delegar** el siguiente.

```mermaid
sequenceDiagram
    participant APP as Aplicación
    participant R as Resolvedor recursivo
    participant RAIZ as Servidor raíz
    participant TLD as Servidor de .se
    participant AUT as Autoritativo de curl.se
    APP->>R: ¿A de curl.se?
    R->>RAIZ: ¿curl.se?
    RAIZ-->>R: pregunta a los servidores de .se
    R->>TLD: ¿curl.se?
    TLD-->>R: pregunta a ns1.haxx.se y otros
    R->>AUT: ¿curl.se?
    AUT-->>R: A 151.101.1.91, … (TTL)
    R-->>APP: las direcciones, y las guarda en caché
```

```nodos
APP:
  titulo: Aplicación
  texto: Pregunta a través del sistema operativo. No hace la resolución completa.
R:
  concepto: resolvedor
RAIZ:
  titulo: Servidores raíz
  texto: Trece nombres, de a.root-servers.net a m.root-servers.net, cada uno servido por muchas máquinas repartidas por el mundo. Solo saben quién gestiona cada dominio de primer nivel.
TLD:
  titulo: Dominio de primer nivel
  texto: Los servidores de .se saben qué servidores son autoritativos para curl.se.
AUT:
  concepto: dns
```

`dig +trace` hace ese recorrido y muestra cada respuesta:

```text
.        NS  a.root-servers.net. … m.root-servers.net.     (13 nombres)
se.      NS  a.ns.se.  b.ns.se. …                          (desde g.root-servers.net, 37 ms)
curl.se. NS  ns1.haxx.se.  nx1.named.se. …                 (desde x.ns.se, 56 ms)
curl.se. A   151.101.1.91  151.101.65.91 …                 (desde nx3.named.se, 61 ms)
```

En el uso normal, la aplicación no hace este recorrido: pregunta al **resolvedor recursivo** (el del router, el del proveedor o uno público), que lo hace por ella y **guarda las respuestas en caché**. La mayoría de las consultas se resuelven en milisegundos desde esa caché: la primera petición de la lección anterior tardó 1,7 ms en resolver `curl.se`.

## Tipos de registro

| Tipo | Contiene | Ejemplo real |
|---|---|---|
| `A` | Dirección IPv4 | `curl.se. A 151.101.1.91` (y tres más) |
| `AAAA` | Dirección IPv6 | `curl.se. AAAA 2a04:4e42:600::347` |
| `CNAME` | Alias: «este nombre es otro» | `www.github.com. CNAME github.com.` |
| `MX` | Servidores de correo, con prioridad | `gmail.com. MX 5 gmail-smtp-in.l.google.com.` |
| `NS` | Servidores autoritativos del dominio | `es. NS h.nic.es.` |
| `TXT` | Texto libre: verificaciones, SPF, DKIM | `curl.se. TXT "v=spf1 -all"` |
| `HTTPS` / `SVCB` | Parámetros de conexión, como los protocolos admitidos (RFC 9460) | `cloudflare.com. HTTPS 1 . alpn="h3,h2" ipv4hint=…` |

Detalles que causan errores:

- Un nombre con `CNAME` **no puede tener otros registros**. Por eso el dominio raíz de una zona (`tienda.example`) no puede ser un CNAME, ya que necesita sus `NS`; muchos proveedores ofrecen alias propios para ese caso.
- Varios `A` para el mismo nombre reparten el tráfico, pero no comprueban si cada IP está viva.
- En `MX`, el número **menor** tiene **más** prioridad.

## TTL y caché

Cada registro lleva un **TTL**: los segundos durante los que se puede guardar en caché. Consultando dos veces seguidas a un resolvedor público, el TTL bajó:

```text
www.wikipedia.org.  86336  IN  CNAME  dyna.wikimedia.org.
www.wikipedia.org.  86334  IN  CNAME  dyna.wikimedia.org.
```

El resolvedor devuelve lo que le queda de vida a su copia. Consecuencias:

- **Un TTL alto** ahorra consultas, pero un cambio tarda en verse: los resolvedores siguen sirviendo el valor antiguo hasta que caduca.
- **Antes de una migración**, baja el TTL con antelación (al menos el TTL antiguo) y súbelo cuando todo esté estable.
- Las respuestas negativas (`NXDOMAIN`, el nombre no existe) también se guardan en caché, con un TTL que fija la zona.

## Consultar con dig

| Comando | Para qué |
|---|---|
| `dig curl.se` | Registros A, con secciones de pregunta, respuesta y estadísticas |
| `dig curl.se AAAA` / `MX` / `TXT` | Otro tipo de registro |
| `dig +short curl.se` | Solo los datos |
| `dig +noall +answer curl.se` | Solo la sección de respuesta, con TTL |
| `dig @1.1.1.1 curl.se` | Preguntar a un resolvedor concreto |
| `dig +trace curl.se` | Recorrer la delegación desde la raíz |

El estado de la cabecera dice qué ha pasado: `NOERROR` (hay respuesta, aunque pueda estar vacía para ese tipo), `NXDOMAIN` (el nombre no existe) o `SERVFAIL` (el resolvedor no pudo obtener la respuesta). Para un nombre inventado:

```text
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN
```

Si una aplicación «no encuentra» un servidor, compara lo que devuelve tu resolvedor con lo que devuelve el autoritativo (`dig @ns1.haxx.se curl.se`). Si difieren, es caché.

## Puntos clave

- El DNS es jerárquico: raíz, dominio de primer nivel y servidor autoritativo, cada uno delegando en el siguiente.
- El resolvedor recursivo hace el recorrido por el cliente y guarda las respuestas durante su TTL.
- A es IPv4, AAAA IPv6, CNAME un alias, MX el correo y NS la delegación.
- Un nombre con CNAME no puede tener otros registros; el dominio raíz de una zona no puede ser CNAME.
- Baja el TTL antes de cambiar un registro importante.
- `NXDOMAIN` es «no existe»; `SERVFAIL`, «no he podido averiguarlo».
- `dig +trace` muestra la delegación completa y `dig @servidor`, lo que responde uno concreto.

## Referencias

- IETF, [RFC 1034: Domain Names, Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html).
- IETF, [RFC 1035: Domain Names, Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035.html).
- IETF, [RFC 9460: SVCB and HTTPS Resource Records](https://www.rfc-editor.org/rfc/rfc9460.html).
- IANA, [Root Servers](https://www.iana.org/domains/root/servers).
- ISC, [páginas de manual de BIND 9, incluida dig](https://bind9.readthedocs.io/en/latest/manpages.html).
