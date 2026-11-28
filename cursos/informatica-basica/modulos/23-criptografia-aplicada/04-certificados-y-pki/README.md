# Certificados y PKI

## Objetivos de aprendizaje

- **4.1** Explicar qué es un certificado y qué vincula.
- **4.2** Crear una CA interna, una solicitud de firma (CSR) y un certificado de servidor.
- **4.3** Verificar un certificado y diagnosticar los errores de cadena y de nombre.
- **4.4** Saber cuándo usar TLS mutuo y cómo se gestionan la revocación y la caducidad.

Las pruebas usan OpenSSL 3.5. El tema de TCP/IP, DNS y TLS mostró los certificados públicos de Let's Encrypt; aquí se crea una CA propia para servicios internos.

## Qué es un certificado

Una clave pública por sí sola no dice de quién es. Un **certificado X.509** vincula una clave pública con unos **nombres**, durante un **periodo**, y lo firma una **autoridad de certificación** (CA). Quien confía en la CA puede confiar en ese vínculo.

```text
issuer=CN=CA interna de la tienda
subject=CN=api.tienda.internal
X509v3 Subject Alternative Name: DNS:api.tienda.internal
X509v3 Basic Constraints: CA:FALSE
X509v3 Extended Key Usage: TLS Web Server Authentication
```

| Campo | Para qué |
|---|---|
| Subject Alternative Name | Los nombres para los que vale; es lo que se comprueba |
| Basic Constraints `CA:FALSE` | Este certificado no puede firmar otros |
| Extended Key Usage | Para qué se puede usar: autenticar un servidor, un cliente… |
| Validez | Desde y hasta cuándo |

## Una CA interna

Para servicios internos (`api.tienda.internal`) no hace falta una CA pública: basta una propia en la que confíen tus clientes.

```mermaid
sequenceDiagram
    participant SRV as Servidor api
    participant CA as CA interna
    participant CLI as Cliente
    Note over SRV: genera su clave privada (no sale de aquí)
    SRV->>CA: CSR: clave pública y nombre, firmada
    Note over CA: comprueba la petición y firma
    CA-->>SRV: certificado de 90 días
    CLI->>SRV: conexión TLS
    SRV-->>CLI: certificado
    Note over CLI: valida con ca.crt: firma, nombre y fechas
```

```nodos
SRV:
  titulo: Servidor
  texto: Genera su clave privada y la guarda con permisos 600. Solo envía la CSR.
CA:
  concepto: csr
CLI:
  titulo: Cliente
  texto: Tiene ca.crt como CA de confianza. Sin ella, el certificado no se valida.
```

Los pasos con OpenSSL, con claves de curva elíptica P-256:

```bash
# 1. La CA: clave y certificado autofirmado, marcado como CA
openssl req -x509 -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
  -keyout ca.key -out ca.crt -days 3650 -subj "/CN=CA interna de la tienda" \
  -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign"

# 2. El servidor: su clave y una solicitud de firma (CSR)
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
  -keyout api.key -out api.csr -subj "/CN=api.tienda.internal"

# 3. La CA firma la CSR, con el nombre en el SAN, para 90 días
openssl x509 -req -in api.csr -CA ca.crt -CAkey ca.key -CAcreateserial \
  -out api.crt -days 90 -extfile ext.cnf
```

`ext.cnf` contiene `subjectAltName=DNS:api.tienda.internal`, `basicConstraints=CA:FALSE`, `keyUsage=digitalSignature` y `extendedKeyUsage=serverAuth`. La clave del servidor quedó con permisos `600`.

La **clave de la CA** es lo más delicado: quien la tenga puede emitir certificados para cualquier nombre interno. Se guarda fuera de los servidores, idealmente en un HSM o un servicio de gestión de claves.

## Verificar y diagnosticar

```text
$ openssl verify -CAfile ca.crt api.crt
api.crt: OK
$ openssl verify api.crt
error 20 at 0 depth lookup: unable to get local issuer certificate
$ openssl verify -CAfile ca.crt -verify_hostname otra.tienda.internal api.crt
error 62 at 0 depth lookup: hostname mismatch
```

| Error | Causa | Solución |
|---|---|---|
| 20, *unable to get local issuer certificate* | El cliente no tiene la CA, o falta un intermedio en la cadena | Instalar la CA en el cliente; enviar la cadena completa |
| 62, *hostname mismatch* | El nombre no está en el SAN | Emitir el certificado con el nombre correcto |
| 10, *certificate has expired* | Caducado | Renovar, y automatizar la renovación |

## TLS mutuo, revocación y caducidad

En TLS normal, solo el servidor presenta certificado. En **TLS mutuo** (mTLS), también el cliente, y el servidor lo valida con su CA: se usa para autenticar servicios entre sí sin contraseñas. Las mallas de servicios (*service mesh*) lo aplican de forma automática entre todos los pods.

Si una clave privada se filtra, hay que **revocar** su certificado: las CA publican listas de revocación (CRL) y responden consultas OCSP. En la práctica, los clientes no siempre las consultan, y por eso la tendencia es acortar la vida de los certificados: con 90 días, o 47 desde 2029 para los públicos, un certificado robado deja de servir pronto. Eso solo funciona con **renovación automática**.

## Puntos clave

- Un certificado vincula una clave pública con unos nombres (SAN), un periodo y la firma de una CA.
- `CA:FALSE` impide que un certificado de servidor firme otros.
- La clave privada no sale del servidor: a la CA se envía una CSR.
- Para servicios internos basta una CA propia; su clave es lo más delicado del sistema.
- Error 20: falta la CA o un intermedio. Error 62: el nombre no está en el SAN.
- TLS mutuo autentica también al cliente; la vida corta de los certificados exige renovarlos de forma automática.

## Referencias

- OpenSSL, [openssl-req](https://docs.openssl.org/3.5/man1/openssl-req/) y [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/).
- IETF, [RFC 5280: certificados X.509](https://www.rfc-editor.org/rfc/rfc5280.html).
