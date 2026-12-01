# HTTP/2 y HTTP/3

## Objetivos de aprendizaje

- **5.1** Explicar las limitaciones de HTTP/1.1 con muchas peticiones.
- **5.2** Describir cómo multiplexa HTTP/2 y cómo se negocia con ALPN.
- **5.3** Explicar qué resuelve HTTP/3 al cambiar TCP por QUIC.
- **5.4** Saber qué cambia y qué no para quien desarrolla una aplicación.

Las tres versiones comparten la **misma semántica** (RFC 9110): métodos, códigos, cabeceras y caché no cambian. Cambia cómo viajan los mensajes. Las pruebas usan curl 8.18 contra un nginx 1.27 local con TLS, y contra sitios públicos para ver cómo anuncian HTTP/3.

## HTTP/1.1: una petición cada vez

En HTTP/1.1 (RFC 9112) los mensajes son texto y, en una conexión, las respuestas llegan **en orden**: hasta que no termina una, no empieza la siguiente. Si una respuesta es lenta, las de detrás esperan (**bloqueo de cabeza de línea**). Para cargar en paralelo, el cliente abre **varias conexiones**, cada una con su saludo TCP y TLS.

Tres peticiones en paralelo con curl:

```text
HTTP/1.1:  3 conexiones TCP+TLS
HTTP/2:    1 conexión, con los flujos 1, 3 y 5
```

## HTTP/2: flujos en una conexión

HTTP/2 (RFC 9113) cambia el formato, no el significado:

- Los mensajes se parten en **tramas binarias**.
- Cada petición y su respuesta forman un **flujo** (*stream*) con su número. Los flujos se **intercalan** en la misma conexión: una respuesta lenta no frena a las demás. Los que abre el cliente llevan números impares, como los 1, 3 y 5 de la prueba.
- Las cabeceras se comprimen con **HPACK** (RFC 7541), que evita repetir en cada petición las mismas cabeceras largas.

```mermaid
flowchart LR
    subgraph H1["<b>HTTP/1.1</b>"]
        C1["<b>Conexión 1</b><br/>GET /a"]
        C2["<b>Conexión 2</b><br/>GET /b"]
        C3["<b>Conexión 3</b><br/>GET /c"]
    end
    subgraph H2["<b>HTTP/2</b>"]
        UNA["<b>Una conexión</b><br/>flujos 1, 3 y 5 intercalados"]
    end
    SRV["<b>Servidor</b>"]
    C1 --> SRV
    C2 --> SRV
    C3 --> SRV
    UNA --> SRV
    class C1,C2,C3 componente
    class UNA proceso
    class SRV servicio
    class UNA foco
```

```nodos
H1:
  titulo: HTTP/1.1
  texto: Una respuesta detrás de otra en cada conexión. Para ir en paralelo hacen falta varias conexiones, cada una con su saludo TCP y TLS.
C1:
  titulo: Una conexión por petición en curso
  texto: En la prueba, curl abrió tres conexiones para tres peticiones paralelas.
C2:
  titulo: Conexión 2
  texto: Otro saludo TCP y TLS.
C3:
  titulo: Conexión 3
  texto: Y otro más.
H2:
  concepto: http2
UNA:
  titulo: Multiplexación
  texto: Las tramas de varios flujos se intercalan en una sola conexión. Los flujos que abre el cliente llevan números impares.
SRV:
  titulo: Servidor
  texto: El mismo nginx en los dos casos. Lo que cambia es el protocolo que se negocia con ALPN.
```

### Negociación con ALPN

Los navegadores solo usan HTTP/2 sobre **TLS**. Durante el saludo TLS, la extensión **ALPN** (RFC 7301) acuerda el protocolo:

```text
* ALPN: curl offers h2,http/1.1
* ALPN: server accepted h2
* using HTTP/2
> GET / HTTP/2
< HTTP/2 200
```

Con `--http1.1`, curl solo ofreció `http/1.1` y el servidor la aceptó. En claro, sin TLS, `curl --http2` intentó el mecanismo antiguo `Upgrade: h2c`, que el RFC 9113 declara obsoleto, y nginx respondió en HTTP/1.1.

Por su diseño, algunas técnicas de HTTP/1.1 sobran con HTTP/2. **Repartir los recursos entre varios dominios** (*domain sharding*) obliga a abrir varias conexiones y pierde la ventaja de una sola. **Juntar muchos ficheros en uno** para ahorrar peticiones hace que, al cambiar uno, haya que volver a descargarlos todos. Y el **server push**, que permitía al servidor enviar recursos sin que se pidieran, lo retiró Chromium en 2022.

## HTTP/3: QUIC en lugar de TCP

HTTP/2 elimina el bloqueo entre peticiones, pero todos sus flujos viajan en **una conexión TCP**. TCP entrega los bytes en orden: si se pierde un paquete, **todos** los flujos esperan a que se retransmita. Es el bloqueo de cabeza de línea, ahora en el transporte.

HTTP/3 (RFC 9114) va sobre **QUIC** (RFC 9000), un transporte sobre **UDP**:

| | HTTP/2 | HTTP/3 |
|---|---|---|
| Transporte | TCP | QUIC sobre UDP |
| Cifrado | TLS encima de TCP | TLS 1.3 integrado en QUIC |
| Paquete perdido | Frena todos los flujos | Solo frena su flujo |
| Saludo inicial | TCP y después TLS | Uno solo, combinado |
| Cambio de red (wifi a datos) | La conexión se rompe | Puede continuar, porque QUIC identifica la conexión por un ID y no por la IP |

```mermaid
flowchart LR
    subgraph PILA2["<b>HTTP/1.1 y HTTP/2</b>"]
        direction TB
        A2["<b>HTTP</b>"] --- T2["<b>TLS</b>"] --- TCP["<b>TCP</b>"]
    end
    subgraph PILA3["<b>HTTP/3</b>"]
        direction TB
        A3["<b>HTTP/3</b>"] --- Q["<b>QUIC</b><br/>con TLS 1.3 integrado"] --- UDP["<b>UDP</b>"]
    end
    PILA2 ~~~ PILA3
    class A2,A3 idea
    class T2 capa
    class TCP,UDP componente
    class Q proceso
    class Q foco
```

```nodos
PILA2:
  titulo: Sobre TCP
  texto: TCP entrega los bytes en orden. Un paquete perdido detiene todo lo que viaja detrás, aunque sea de otro flujo.
A2:
  titulo: HTTP/1.1 o HTTP/2
  texto: La misma semántica que HTTP/3.
T2:
  titulo: TLS
  texto: Una capa aparte sobre TCP, con su propio saludo.
TCP:
  titulo: TCP
  texto: Transporte fiable y ordenado. Se ve en el tema de TCP/IP, DNS y TLS.
PILA3:
  concepto: http3
A3:
  titulo: HTTP/3
  texto: Cada flujo HTTP va en un flujo QUIC independiente.
Q:
  titulo: QUIC
  texto: Fiabilidad y control de congestión por flujo, y cifrado integrado. Una pérdida solo frena al flujo afectado.
UDP:
  titulo: UDP
  texto: Transporte mínimo, sin orden ni fiabilidad; QUIC añade lo que hace falta. Algunas redes corporativas bloquean UDP, y el navegador vuelve a HTTP/2.
```

El navegador no sabe de antemano si un servidor habla HTTP/3. El servidor lo anuncia, por ejemplo con **`Alt-Svc`** en una respuesta HTTP/2. Dos sitios públicos, consultados con HTTP/2:

```text
www.cloudflare.com   alt-svc: h3=":443"; ma=86400
www.google.com       alt-svc: h3=":443"; ma=2592000,h3-29=":443"; ma=2592000
```

`h3=":443"` significa «también hablo HTTP/3 en el puerto 443», y `ma`, durante cuántos segundos vale el anuncio. Si UDP está bloqueado, el navegador sigue con HTTP/2.

## Qué cambia para el desarrollador

- **Nada en la semántica:** el mismo código de servidor sirve en las tres versiones. Lo normal es que el proxy o la CDN de delante hablen HTTP/2 y HTTP/3 con los clientes, y HTTP/1.1 o HTTP/2 con la aplicación.
- **Cabeceras en minúscula:** en HTTP/2 y HTTP/3 los nombres de cabecera van en minúscula (`alt-svc`, no `Alt-Svc`). Compara siempre sin distinguir mayúsculas, como manda HTTP.
- **Los trucos de HTTP/1.1 sobran:** varios dominios o ficheros gigantes para ahorrar conexiones ya no compensan.
- **HTTPS por delante:** HTTP/2 en los navegadores y HTTP/3 siempre exigen TLS.

## Puntos clave

- HTTP/1.1, HTTP/2 y HTTP/3 comparten semántica; cambia el formato y el transporte.
- HTTP/1.1 atiende una respuesta cada vez por conexión, y por eso los clientes abren varias.
- HTTP/2 intercala flujos en una sola conexión y comprime las cabeceras con HPACK; en la prueba, tres peticiones usaron una conexión con los flujos 1, 3 y 5.
- ALPN acuerda `h2` o `http/1.1` durante el saludo TLS.
- Sobre TCP, un paquete perdido frena todos los flujos; HTTP/3 lo evita con QUIC sobre UDP.
- QUIC integra TLS 1.3 y puede sobrevivir a un cambio de red.
- Un servidor anuncia HTTP/3 con `Alt-Svc: h3=":443"`, y el navegador vuelve a HTTP/2 si UDP no pasa.

## Referencias

- IETF, [RFC 9113: HTTP/2](https://www.rfc-editor.org/rfc/rfc9113).
- IETF, [RFC 9114: HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).
- IETF, [RFC 9000: QUIC](https://www.rfc-editor.org/rfc/rfc9000).
- IETF, [RFC 7301: TLS Application-Layer Protocol Negotiation](https://www.rfc-editor.org/rfc/rfc7301).
- IETF, [RFC 7838: HTTP Alternative Services](https://www.rfc-editor.org/rfc/rfc7838.html).
