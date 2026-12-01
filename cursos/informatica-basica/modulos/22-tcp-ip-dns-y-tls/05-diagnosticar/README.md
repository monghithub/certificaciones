# Diagnosticar fallos de red

## Objetivos de aprendizaje

- **5.1** Aplicar un método por capas para localizar un fallo de conexión.
- **5.2** Elegir la herramienta adecuada para cada comprobación.
- **5.3** Interpretar los resultados de ping, tracepath y mtr sin sacar conclusiones falsas.
- **5.4** Reconocer el síntoma de los fallos más comunes: DNS, cortafuegos, servicio caído, certificado y aplicación.

Las herramientas son las del sistema: dig 9.20, ping, tracepath, mtr, nc, ss, openssl 3.5 y curl 8.18, en Linux.

## Un método por capas

«No funciona» puede ser cualquier cosa. Se avanza de abajo arriba y cada paso descarta una capa:

```mermaid
flowchart LR
    D{"<b>1. ¿DNS?</b>"}
    P{"<b>2. ¿Puerto?</b>"}
    T{"<b>3. ¿TLS?</b>"}
    H{"<b>4. ¿HTTP?</b>"}
    OK["<b>Aplicación</b><br/>logs, trazas"]
    FD["<b>DNS</b><br/>nombre, caché, resolvedor"]
    FP["<b>Red o servicio</b><br/>rechazada o tiempo agotado"]
    FT["<b>Certificado</b><br/>fecha, nombre, cadena"]
    D -->|"sí"| P
    D -->|"no"| FD
    P -->|"sí"| T
    P -->|"no"| FP
    T -->|"sí"| H
    T -->|"no"| FT
    H -->|"sí"| OK
    class D,P,T,H decision
    class FD,FP,FT aviso
    class OK idea
    class P foco
```

```nodos
D:
  titulo: ¿Resuelve el nombre?
  texto: Con dig. Si no resuelve, el fallo es de DNS y no tiene sentido mirar más arriba.
P:
  titulo: ¿Abre el puerto?
  texto: Distingue el rechazo inmediato (nadie escucha) del tiempo agotado (cortafuegos, ruta o IP que no responde). Es la comprobación que más información da.
  seccion: 22-tcp-ip-dns-y-tls/02-tcp-y-udp#rechazada-o-sin-respuesta
T:
  concepto: tls
H:
  titulo: ¿Responde bien HTTP?
  texto: Con curl -v se ven la petición, el código y las cabeceras. Un 502 o 504 suele venir de un proxy que no llega a la aplicación.
FD:
  titulo: Fallo de DNS
  texto: NXDOMAIN, SERVFAIL o una IP antigua en caché. Compara tu resolvedor con el autoritativo.
  seccion: 22-tcp-ip-dns-y-tls/03-dns#consultar-con-dig
FP:
  concepto: puerto
FT:
  concepto: certificado
OK:
  titulo: La red está bien
  texto: Si se llega a este punto, el problema está en la aplicación o en sus dependencias.
```

Pasos concretos para `https://curl.se/`:

```text
$ dig +short curl.se
151.101.1.91 …                                     → 1. el nombre resuelve
$ nc -vz -w 3 curl.se 443
Connection to curl.se (151.101.1.91) 443 port [tcp/https] succeeded!
                                                    → 2. el puerto abre
$ openssl s_client -connect curl.se:443 -servername curl.se -brief
Verification: OK                                    → 3. TLS valida
$ curl -sv https://curl.se/ -o /dev/null
< HTTP/2 200                                        → 4. HTTP responde
```

Si el paso 2 falla, el mensaje dice mucho: `nc` contra un puerto cerrado de este equipo respondió `Connection refused` al instante, mientras que contra una IP que no responde se agota el tiempo.

## La herramienta para cada pregunta

| Pregunta | Herramienta |
|---|---|
| ¿Qué IP tiene el nombre? ¿Qué devuelve cada servidor? | `dig`, `dig @servidor`, `dig +trace` |
| ¿Hay conectividad básica y cuánta latencia? | `ping` |
| ¿Por dónde va el tráfico y dónde se pierde? | `tracepath`, `mtr` |
| ¿Está abierto ese puerto? | `nc -vz host puerto`, `curl -v` |
| ¿Qué escucha en mi equipo, y en qué dirección? | `ss -ltnp` |
| ¿Cómo es el certificado y la cadena? | `openssl s_client -showcerts` |
| ¿Cuánto tarda cada fase? | `curl -w '%{time_namelookup} %{time_connect} %{time_appconnect} %{time_starttransfer}'` |

## Interpretar ping, tracepath y mtr

`ping` mide el viaje de ida y vuelta con ICMP. A `curl.se`, desde este equipo:

```text
3 packets transmitted, 3 received, 0% packet loss
rtt min/avg/max/mdev = 4.655/5.266/5.656/0.437 ms
```

Cuidado con las conclusiones:

- **Que ping falle no prueba que el servidor esté caído.** Muchos cortafuegos descartan ICMP. Comprueba el puerto real con `nc` o `curl`.
- **Que ping funcione no prueba que el servicio funcione.** El equipo responde, pero el proceso puede estar caído.

`tracepath` y `mtr` muestran los saltos (routers) del camino. En la prueba, el primer salto (el router de casa) y varios de los últimos mostraron `no reply`, y aun así el destino respondía:

```text
 1:  no reply
 2:  … 6.716ms          (router del operador)
 3:  10.14.…  7.310ms   (red interna del operador, con IP privada)
 …
 5:  no reply
```

Un salto sin respuesta suele ser un router que no contesta a estas sondas o les da poca prioridad, no una avería. `mtr` muestra además la pérdida de cada salto. Solo preocupa una pérdida que **empieza en un salto y continúa en todos los siguientes** hasta el destino.

## Síntomas habituales

| Síntoma | Causa probable | Siguiente paso |
|---|---|---|
| `Could not resolve host` | El nombre no existe o el resolvedor falla | `dig nombre`, `dig @1.1.1.1 nombre` |
| Funciona desde un sitio y desde otro no, tras cambiar DNS | Caché con el valor antiguo | Compara con `dig @autoritativo`; espera al TTL |
| `Connection refused` al instante | No hay servicio en ese puerto o escucha solo en `127.0.0.1` | `ss -ltnp` en el servidor |
| `Connection timed out` | Cortafuegos, grupo de seguridad o ruta | Reglas de cortafuegos; prueba desde la misma red |
| Error de certificado (código 60 de curl) | Caducado, nombre incorrecto o falta el intermedio | `openssl s_client -showcerts` |
| 502 o 504 de un proxy | El proxy no llega a la aplicación o esta tarda demasiado | Logs del proxy y de la aplicación |
| Lento solo la primera vez | DNS lento o saludos TCP y TLS | `curl -w` con los tiempos de cada fase |

## Puntos clave

- Diagnostica por capas: nombre, puerto, TLS y HTTP. Cada paso que funciona descarta una capa.
- La prueba del puerto (rechazo inmediato o tiempo agotado) es la que más información da.
- Que ping falle no prueba que el servidor esté caído, porque ICMP se filtra a menudo; prueba el puerto real.
- En tracepath y mtr, los saltos sin respuesta son normales; preocupa la pérdida que sigue hasta el destino.
- `ss -ltnp` en el servidor dice qué escucha y en qué dirección.
- `curl -w` separa el tiempo de DNS, TCP, TLS y servidor.

## Referencias

- Linux, [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html), [tracepath(8)](https://man7.org/linux/man-pages/man8/tracepath.8.html) y [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html).
- OpenBSD, [nc(1)](https://man.openbsd.org/nc.1), la versión de netcat de Debian y Ubuntu.
- ISC, [páginas de manual de BIND 9, incluida dig](https://bind9.readthedocs.io/en/latest/manpages.html).
- OpenSSL, [openssl-s_client](https://docs.openssl.org/3.5/man1/openssl-s_client/).
- Everything curl, [--write-out](https://everything.curl.dev/usingcurl/verbose/writeout.html).
