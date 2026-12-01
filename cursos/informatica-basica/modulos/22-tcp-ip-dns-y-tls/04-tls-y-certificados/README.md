# TLS y certificados

## Objetivos de aprendizaje

- **4.1** Explicar qué protege TLS y cómo es el saludo de TLS 1.3.
- **4.2** Describir un certificado y cómo se valida su cadena de confianza.
- **4.3** Diagnosticar los errores de certificado más habituales.
- **4.4** Explicar SNI y la renovación automática de certificados.

TLS 1.3 se define en el **RFC 8446** y los certificados X.509, en el **RFC 5280**. Las pruebas usan `openssl s_client` 3.5 y curl contra `curl.se` y contra los sitios de prueba de `badssl.com`, preparados con certificados defectuosos a propósito.

## Qué protege TLS

| Propiedad | Qué evita |
|---|---|
| **Confidencialidad** | Que alguien en la red lea el tráfico |
| **Integridad** | Que lo modifique sin que se note |
| **Autenticación del servidor** | Que otro se haga pasar por él, gracias al certificado |

TLS **no** oculta a qué IP te conectas, y el nombre del sitio suele viajar en claro en el saludo (SNI, al final de la lección).

## El saludo de TLS 1.3

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor
    C->>S: ClientHello: versiones, cifrados, clave pública efímera, SNI
    S-->>C: ServerHello: elige cifrado y responde con su clave efímera
    Note over C,S: ya comparten un secreto: lo que sigue va cifrado
    S-->>C: Certificate y CertificateVerify: demuestra que tiene la clave privada
    S-->>C: Finished
    C->>S: Finished y los primeros datos de la aplicación
```

```nodos
C:
  titulo: Cliente
  texto: Comprueba la cadena del certificado, el nombre y las fechas antes de enviar sus datos.
S:
  concepto: tls
```

TLS 1.3 completa el saludo en **un viaje de ida y vuelta**, y el certificado ya viaja cifrado. Con `curl.se`:

```text
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_128_GCM_SHA256
Peer certificate: CN=curl.se
Verification: OK
Negotiated TLS1.3 group: X25519MLKEM768
```

El grupo `X25519MLKEM768` es un **intercambio híbrido poscuántico**: combina X25519 con ML-KEM, para que el tráfico grabado hoy no se pueda descifrar con un futuro ordenador cuántico. OpenSSL 3.5 lo negocia por defecto si el servidor lo admite.

## Certificados y cadena de confianza

El certificado vincula una **clave pública** con unos **nombres**, durante un **periodo**, con la **firma** de una autoridad de certificación (CA):

```text
subject=CN=curl.se
issuer=C=US, O=Let's Encrypt, CN=YR2
notBefore=Oct  3 13:48:01 2026 GMT
notAfter=Jan  1 13:48:00 2027 GMT
X509v3 Subject Alternative Name: DNS:curl.se
```

Los nombres válidos son los de **Subject Alternative Name** (SAN); el `CN` ya no se usa para validar. El cliente acepta el certificado si puede construir una **cadena** de firmas hasta una raíz de su almacén de confianza:

```mermaid
flowchart LR
    HOJA["<b>CN=curl.se</b><br/>certificado del servidor"]
    INT["<b>Let's Encrypt YR2</b><br/>intermedio"]
    RAIZ["<b>ISRG Root YR</b>"]
    X1["<b>ISRG Root X1</b><br/>en el almacén del cliente"]
    HOJA -->|"firmado por"| INT -->|"firmado por"| RAIZ -->|"firmada por"| X1
    class HOJA componente
    class INT,RAIZ servicio
    class X1 dato
    class X1 foco
```

```nodos
HOJA:
  concepto: certificado
INT:
  titulo: Certificado intermedio
  texto: La raíz no firma directamente los certificados de los sitios; lo hacen intermedios. El servidor debe enviar la cadena completa, no solo su certificado.
RAIZ:
  titulo: Raíz nueva, con firma cruzada
  texto: Una raíz reciente, firmada también por la antigua ISRG Root X1. Así la aceptan los clientes que todavía solo tienen X1 en su almacén.
X1:
  concepto: autoridad-certificacion
```

La cadena que envió `curl.se` tenía tres certificados: el suyo, el intermedio YR2 y la raíz YR firmada por ISRG Root X1, que es la que el sistema tiene como de confianza.

## Errores habituales

Con curl contra los sitios de prueba:

| Sitio | Error | Causa |
|---|---|---|
| `expired.badssl.com` | `certificate has expired (10)` | `notAfter` ya pasó |
| `self-signed.badssl.com` | `self-signed certificate (18)` | Lo firma él mismo; no hay cadena hasta una raíz |
| `untrusted-root.badssl.com` | `self-signed certificate in certificate chain (19)` | La cadena acaba en una raíz que el cliente no tiene |
| `wrong.host.badssl.com` | `no alternative certificate subject name matches target hostname` | El nombre no está en el SAN |

En los cuatro casos curl termina con el código 60. Con `-k` (`--insecure`), la petición al certificado autofirmado devolvió **200**: curl deja de validar y cualquiera en medio podría suplantar al servidor. `-k` sirve para una prueba puntual en local, nunca en un script o en producción. Para un certificado propio de pruebas, la opción correcta es indicar su CA con `--cacert`, como se hizo en el tema de HTTP.

Otro error frecuente en servidores propios es enviar **solo** el certificado del sitio, sin el intermedio. Algunos clientes lo completan por su cuenta y otros fallan, así que parece un problema que «solo le pasa a algunos».

## SNI y renovación

Una misma IP sirve muchos sitios con certificados distintos. El cliente indica a cuál quiere llegar con la extensión **SNI** del `ClientHello`. Conectando a una IP de `curl.se` sin enviar SNI, el servidor de su CDN devolvió un certificado por defecto, que no sirve:

```text
$ openssl s_client -connect 151.101.1.91:443 -noservername
subject=CN=n.sni-347-default.ssl.fastly.net
```

Los certificados de Let's Encrypt duran **90 días** (el de `curl.se`, del 3 de octubre al 1 de enero) y se renuevan solos con el protocolo **ACME**. El CA/Browser Forum aprobó en 2025 reducir la validez máxima de los certificados públicos de 398 días a **47**, en etapas entre marzo de 2026 y marzo de 2029. Renovar a mano deja de ser viable: hay que automatizarlo y vigilar las fechas de caducidad.

## Puntos clave

- TLS da confidencialidad, integridad y autenticación del servidor; no oculta la IP de destino.
- TLS 1.3 completa el saludo en un viaje de ida y vuelta y cifra el certificado.
- Los nombres válidos de un certificado están en el SAN.
- El cliente valida la cadena hasta una raíz de confianza, las fechas y el nombre; el servidor debe enviar los intermedios.
- `-k` desactiva toda la validación; para certificados propios, usa `--cacert`.
- SNI permite servir muchos sitios desde una IP; sin él, se recibe un certificado por defecto.
- Los certificados duran cada vez menos (47 días como máximo desde 2029): automatiza la renovación con ACME.

## Referencias

- IETF, [RFC 8446: TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html).
- IETF, [RFC 5280: certificados X.509](https://www.rfc-editor.org/rfc/rfc5280.html).
- IETF, [RFC 6066: extensiones de TLS, incluida SNI](https://www.rfc-editor.org/rfc/rfc6066.html).
- Let's Encrypt, [Chains of Trust](https://letsencrypt.org/certificates/).
- CA/Browser Forum, [Ballot SC081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/).
- OpenSSL, [openssl-s_client](https://docs.openssl.org/3.5/man1/openssl-s_client/).
