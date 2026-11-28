# TCP y UDP

## Objetivos de aprendizaje

- **2.1** Describir cómo se abre y se cierra una conexión TCP y lo que cuesta.
- **2.2** Explicar qué garantiza TCP: fiabilidad, orden, control de flujo y de congestión.
- **2.3** Distinguir «conexión rechazada» de «tiempo de espera agotado».
- **2.4** Elegir entre TCP y UDP.

TCP se define en el **RFC 9293** y UDP en el **RFC 768**. Las pruebas usan curl, `ss` y sockets de Python en Linux.

## Abrir y cerrar una conexión

TCP abre una conexión con un **saludo en tres pasos**:

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: SYN
    S-->>C: SYN-ACK
    C->>S: ACK (y ya puede enviar datos)
    Note over C,S: conexión ESTABLISHED: flujo de bytes fiable y ordenado
    C->>S: FIN
    S-->>C: ACK y FIN
    C->>S: ACK
    Note over C: TIME_WAIT: quien cerró primero espera un tiempo
```

```nodos
C:
  concepto: saludo-tcp
S:
  concepto: tcp
```

El saludo cuesta **un viaje de ida y vuelta** (RTT) antes de enviar el primer byte. Con TLS 1.3 encima, un saludo completo añade otro (lección 4). Por eso reutilizar conexiones (*keep-alive*, HTTP/2) ahorra tanto. curl muestra los tiempos acumulados de cada fase. Dos peticiones a `https://curl.se/`:

```text
dns=0.0017  tcp=0.0059  tls=0.0157  primer_byte=0.0663  total=0.0665
dns=0.0015  tcp=0.0061  tls=0.0129  primer_byte=0.0184  total=0.0203
```

La conexión TCP costó unos 4 ms tras resolver el nombre, y TLS, otros 7 a 10 ms. Se obtiene con `curl -w '%{time_connect} %{time_appconnect}…'`.

Al cerrar, el extremo que envía el primer `FIN` queda en **`TIME_WAIT`** un tiempo, para que los paquetes retrasados no se mezclen con una conexión nueva entre los mismos puertos. Tras una petición con curl al servidor de prueba, `ss` lo mostró en el lado de curl, que cerró primero:

```text
$ ss -tan state time-wait '( dport = :8201 )'
Local Address:Port   Peer Address:Port
127.0.0.1:45882      127.0.0.1:8201
```

Un cliente que abre y cierra miles de conexiones por segundo puede quedarse sin puertos efímeros libres. La solución es **reutilizar conexiones** con un *pool*.

## Lo que garantiza TCP

| Garantía | Cómo |
|---|---|
| **Entrega fiable** | Cada byte se numera; el receptor confirma (ACK) y el emisor retransmite lo que no se confirma |
| **Orden** | El receptor reordena por número de secuencia antes de entregar a la aplicación |
| **Control de flujo** | El receptor anuncia cuánto puede aceptar (ventana) para no desbordarse |
| **Control de congestión** | El emisor reduce el ritmo si detecta pérdidas, para no saturar la red |

TCP entrega un **flujo de bytes**, no mensajes. Si envías dos mensajes de 100 bytes, el otro extremo puede leer 150 y luego 50. Los protocolos de aplicación marcan dónde acaba cada mensaje, como hace HTTP con `Content-Length`.

## Rechazada o sin respuesta

Dos fallos distintos al conectar, con mensajes distintos:

```text
$ curl http://127.0.0.1:9/
curl: (7) Failed to connect to 127.0.0.1 port 9 after 0 ms: Could not connect to server

$ curl --connect-timeout 3 http://10.255.255.1/
curl: (28) Connection timed out after 3002 milliseconds
```

| Síntoma | Qué pasa | Causas típicas |
|---|---|---|
| **Rechazada**, al instante | El equipo responde con `RST`: no hay nadie escuchando en ese puerto | El servicio está caído, escucha en otro puerto o solo en `127.0.0.1` |
| **Tiempo agotado**, tras esperar | Nadie responde al `SYN` | Un cortafuegos descarta el paquete, la IP no existe o no hay ruta |

Saber cuál de los dos ocurre ahorra mucho tiempo: el primero dice «llego al equipo, pero no hay servicio»; el segundo, «no llego» o «algo me descarta». Con `ss -ltn` se ven los puertos en escucha y en qué dirección: `127.0.0.1:8201` solo acepta conexiones del propio equipo, y `0.0.0.0:8201`, de cualquier interfaz.

## UDP

UDP envía **datagramas** sueltos: sin saludo, sin confirmaciones, sin orden. Cada datagrama llega entero o no llega. Enviar a un puerto UDP cerrado con Python **no dio ningún error**:

```text
sendto a un puerto UDP cerrado: 4 bytes enviados, sin error
recv en un socket UDP conectado: ConnectionRefusedError [Errno 111] Connection refused
```

El equipo de destino contestó con un mensaje ICMP de «puerto inaccesible», y el sistema solo lo comunicó en una operación posterior sobre el socket conectado. Con UDP, la aplicación decide qué hacer si algo se pierde.

| | TCP | UDP |
|---|---|---|
| Conexión | Saludo en tres pasos | Ninguna |
| Fiabilidad y orden | Sí | No |
| Unidad | Flujo de bytes | Datagrama |
| Coste inicial | Un RTT | Ninguno |
| Usos | HTTP/1.1 y HTTP/2, SSH, bases de datos | DNS, vídeo y voz en tiempo real, QUIC (HTTP/3) |

QUIC demuestra que UDP no es «el protocolo poco fiable»: es una base mínima sobre la que construir otro transporte con sus propias garantías.

## Puntos clave

- El saludo SYN, SYN-ACK y ACK cuesta un viaje de ida y vuelta, y un saludo completo de TLS 1.3, otro: reutiliza las conexiones.
- TCP entrega un flujo de bytes fiable y ordenado, con control de flujo y de congestión; no conserva los límites de los mensajes.
- Quien cierra primero queda en TIME_WAIT; miles de conexiones cortas pueden agotar los puertos efímeros.
- «Conexión rechazada» llega al instante: no hay nadie escuchando. «Tiempo agotado» es que nadie responde: cortafuegos, ruta o IP inexistente.
- `ss -ltn` muestra qué puertos escuchan y en qué dirección.
- UDP no tiene conexión, confirmaciones ni orden; lo usan DNS y QUIC.

## Referencias

- IETF, [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html).
- IETF, [RFC 768: User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768.html).
- Linux, [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html).
- Everything curl, [--write-out](https://everything.curl.dev/usingcurl/verbose/writeout.html).
