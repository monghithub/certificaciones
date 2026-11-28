# Capas y direcciones

## Objetivos de aprendizaje

- **1.1** Describir las capas del modelo TCP/IP y cómo se encapsulan los datos.
- **1.2** Leer direcciones IPv4 e IPv6 y redes en notación CIDR.
- **1.3** Reconocer los rangos especiales: privados, loopback, enlace local y NAT de operador.
- **1.4** Explicar qué es un puerto y qué hace el NAT de un router.

Los cálculos de redes se han hecho con el módulo `ipaddress` de Python, y los datos del sistema, en un Linux con núcleo 7.0.

## Capas

Cada capa resuelve un problema y se apoya en la de debajo. El modelo de Internet (RFC 1122) tiene cuatro:

| Capa | Qué resuelve | Ejemplos |
|---|---|---|
| Aplicación | Lo que quiere hacer el programa | HTTP, DNS, SSH |
| Transporte | Entre qué procesos y con qué garantías | TCP, UDP, QUIC |
| Internet | Cómo llega un paquete de un equipo a otro a través de varias redes | IP (v4 y v6), ICMP |
| Enlace | Cómo viaja entre dos equipos de la misma red | Ethernet, wifi |

Al enviar, cada capa **encapsula** lo que recibe de arriba: añade su cabecera y lo pasa abajo. El receptor lo desenvuelve en orden inverso.

```mermaid
flowchart LR
    subgraph ETH["<b>Trama Ethernet</b><br/>direcciones MAC"]
        subgraph IPV["<b>Paquete IP</b><br/>IP de origen y destino"]
            subgraph SEG["<b>Segmento TCP</b><br/>puertos de origen y destino"]
                APP["<b>Petición HTTP</b><br/>GET /productos/1"]
            end
        end
    end
    class APP idea
    class APP foco
```

```nodos
ETH:
  titulo: Enlace
  texto: Lleva la trama hasta el siguiente equipo de la red local, como el router. En cada salto se envuelve en una trama nueva.
IPV:
  concepto: direccion-ip
SEG:
  concepto: puerto
APP:
  concepto: modelo-tcp-ip
```

Un router solo mira hasta la capa de internet: lee la IP de destino y decide por dónde reenviar. No necesita entender HTTP.

## Direcciones y CIDR

Una **dirección IPv4** tiene 32 bits, escritos como cuatro números de 0 a 255: `192.168.1.10`. Una **IPv6** tiene 128 bits en grupos hexadecimales, y `::` abrevia una racha de ceros: `2a04:4e42:600::347` es una de las direcciones IPv6 de `curl.se`.

La **notación CIDR** indica una red: la dirección y cuántos bits iniciales son fijos.

| Red | Bits fijos | Direcciones | Rango |
|---|---|---|---|
| `192.168.1.0/24` | 24 | 256 | 192.168.1.0 a 192.168.1.255 |
| `192.168.1.0/26` | 26 | 64 | 192.168.1.0 a 192.168.1.63 |
| `10.1.2.0/23` | 23 | 512 | 10.1.2.0 a 10.1.3.255 (máscara 255.255.254.0) |
| `10.0.0.0/8` | 8 | 16 777 216 | 10.0.0.0 a 10.255.255.255 |

Cada bit menos en el prefijo duplica el tamaño de la red: hay 2^(32 − prefijo) direcciones. `192.168.1.141` pertenece a `192.168.1.0/24`; `192.168.2.5`, no. Las reglas de cortafuegos, las listas de IP permitidas y las redes de contenedores se escriben así.

## Rangos especiales

| Rango | Para qué | Norma |
|---|---|---|
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | Redes privadas: no se enrutan en Internet | RFC 1918 |
| `127.0.0.0/8` y `::1` | Loopback: el propio equipo | RFC 1122, RFC 4291 |
| `169.254.0.0/16` y `fe80::/10` | Enlace local: solo la red física, sin router | RFC 3927, RFC 4291 |
| `100.64.0.0/10` | NAT de operador (CGNAT), entre el cliente y su proveedor | RFC 6598 |
| `fc00::/7` | Direcciones locales únicas de IPv6, el equivalente a las privadas | RFC 4193 |

Dos ejemplos que aparecen en otros temas: `169.254.169.254` es la dirección de enlace local de los servicios de metadatos de la nube (el objetivo típico de un SSRF), y `172.22.0.0/24` es una red privada que Docker crea para los contenedores. El rango `100.64.0.0/10` no es privado ni global: Python lo clasificó así, con `is_private` e `is_global` en falso.

## Puertos y NAT

La IP lleva el paquete al equipo; el **puerto** (16 bits, de 0 a 65535) lo lleva al proceso. Una conexión TCP queda identificada por la cuaterna **IP y puerto de origen, IP y puerto de destino**:

| Tipo de puerto | Rango | Ejemplo |
|---|---|---|
| Bien conocidos | 0 a 1023 | 22 (SSH), 53 (DNS), 80 (HTTP), 443 (HTTPS) |
| Registrados | 1024 a 49151 | 5432 (PostgreSQL), 8080 |
| Efímeros (en este Linux) | 32768 a 60999 | Los que elige el cliente para su lado de la conexión |

El rango efímero se lee en `/proc/sys/net/ipv4/ip_local_port_range`.

Un router doméstico hace **NAT**: los equipos de la red privada salen a Internet con la única IP pública del router, que anota cada conexión (IP y puerto internos frente a su puerto público) para devolver las respuestas. Consecuencias:

- Desde fuera no se puede iniciar una conexión hacia un equipo interno, salvo que el router **redirija un puerto**.
- Con CGNAT hay un segundo NAT en el operador, y ni siquiera redirigir puertos en casa basta para recibir conexiones.
- IPv6 tiene direcciones de sobra para no necesitar NAT. Ahí, lo que filtra las conexiones entrantes es el cortafuegos.

## Puntos clave

- Aplicación, transporte, internet y enlace: cada capa encapsula a la de arriba.
- Un router decide con la IP de destino; no mira la aplicación.
- IPv4 tiene 32 bits e IPv6, 128.
- En CIDR, `/24` son 256 direcciones y cada bit menos duplica la red.
- Los rangos privados (`10/8`, `172.16/12`, `192.168/16`) no se enrutan en Internet.
- `127.0.0.1` es el propio equipo; `169.254.0.0/16`, el enlace local; `100.64.0.0/10`, el NAT del operador.
- Un puerto identifica el proceso; una conexión TCP, la cuaterna de IP y puertos de los dos extremos.
- Con NAT, las conexiones entrantes necesitan redirigir un puerto.

## Referencias

- IETF, [RFC 1122: Requirements for Internet Hosts](https://www.rfc-editor.org/rfc/rfc1122.html).
- IETF, [RFC 4632: Classless Inter-domain Routing](https://www.rfc-editor.org/rfc/rfc4632.html).
- IETF, [RFC 1918: Address Allocation for Private Internets](https://www.rfc-editor.org/rfc/rfc1918.html) y [RFC 6598: Shared Address Space](https://www.rfc-editor.org/rfc/rfc6598.html).
- IETF, [RFC 4193: Unique Local IPv6 Unicast Addresses](https://www.rfc-editor.org/rfc/rfc4193.html).
- Python, [ipaddress](https://docs.python.org/3/library/ipaddress.html).
