# Claves públicas y firmas

## Objetivos de aprendizaje

- **3.1** Explicar qué permite un par de claves: firmar, acordar un secreto y cifrar para alguien.
- **3.2** Firmar y verificar con Ed25519, y distinguir una firma de un HMAC.
- **3.3** Explicar cómo dos partes acuerdan una clave con X25519, como hace TLS.
- **3.4** Validar un JWT sin caer en las trampas conocidas.

Las pruebas usan `cryptography` 50.0 y PyJWT 2.15 en Python 3.12.

## Un par de claves

En la criptografía de **clave pública** cada parte tiene una **clave privada**, que nunca sale de su equipo, y una **pública**, que se reparte sin problema:

| Uso | Con la privada | Con la pública |
|---|---|---|
| **Firmar** | Quien firma | Cualquiera comprueba la firma |
| **Acordar un secreto** | Cada parte combina la suya… | …con la pública de la otra, y obtienen el mismo secreto |
| **Cifrar para alguien** | El destinatario descifra | Cualquiera cifra para él |

En la práctica casi nunca se cifran datos directamente con la pública: se **acuerda o se envía una clave simétrica** y con ella se cifran los datos con AES-GCM (lección 2). Es lo que se llama **cifrado híbrido**.

## Firmas: Ed25519

```text
firma de 64 bytes; clave pública de 32 bytes
verifica el original: OK
verifica el modificado: InvalidSignature
```

El mensaje firmado era `{"pedido":"cd0aa425","importe":60}`. Cambiar `60` por `6` invalidó la firma. Una firma demuestra **quién** firmó y que **nada ha cambiado**, y cualquiera puede comprobarla sin poder firmar.

**Ed25519** (RFC 8032) es la opción recomendada para firmas nuevas: rápida, con claves pequeñas y con menos formas de usarla mal que RSA o ECDSA.

### Firma o HMAC

Un **HMAC** (RFC 2104) también autentica un mensaje, pero con una **clave compartida**:

| | Firma (Ed25519, RSA) | HMAC (HMAC-SHA-256) |
|---|---|---|
| Claves | Privada para firmar, pública para verificar | La misma clave secreta en los dos lados |
| Quién puede verificar | Cualquiera | Solo quien tiene la clave |
| Quién puede crear | Solo el dueño de la privada | Cualquiera que pueda verificar |
| Uso típico | Actualizaciones de software, JWT entre organizaciones | Webhooks, JWT dentro de un mismo servicio |

Al comprobar un HMAC se usa una comparación en **tiempo constante** (`hmac.compare_digest`); un `==` normal puede delatar, por lo que tarda, cuántos caracteres coinciden.

## Acordar una clave: X25519

Dos partes que no comparten nada pueden obtener el mismo secreto intercambiando solo sus claves públicas:

```text
secreto compartido igual en los dos lados: True 32 bytes
```

```mermaid
sequenceDiagram
    participant A as Cliente
    participant S as Servidor
    Note over A: genera un par efímero (a, A)
    Note over S: genera un par efímero (s, S)
    A->>S: clave pública A
    S-->>A: clave pública S
    Note over A: X25519(a, S) = secreto
    Note over S: X25519(s, A) = el mismo secreto
    Note over A,S: derivan las claves de AES-GCM y cifran
```

```nodos
A:
  concepto: intercambio-de-claves
S:
  titulo: Servidor
  texto: En TLS, además firma el saludo con la clave de su certificado, para que el cliente sepa que habla con él y no con un intermediario.
  seccion: 23-criptografia-aplicada/04-certificados-y-pki#qué-es-un-certificado
```

Es lo que hace TLS 1.3 en cada conexión, y por eso, si alguien roba más tarde la clave del certificado, no puede descifrar las conexiones grabadas: las claves eran efímeras. En el tema de TCP/IP, la conexión a `curl.se` negoció `X25519MLKEM768`, que combina X25519 con ML-KEM (FIPS 203), un algoritmo resistente a ordenadores cuánticos.

## JWT

Un **JWT** tiene tres partes en Base64URL separadas por puntos: cabecera, carga y firma. **La carga se lee sin ninguna clave**:

```text
cabecera: {'alg': 'HS256', 'typ': 'JWT'} | carga: {'sub': 'ana', 'rol': 'cliente'} ← se lee sin la clave
```

No pongas en un JWT nada que no deba leer quien lo tenga. La firma solo impide **modificarlo**. Las trampas conocidas, recogidas en el RFC 8725:

| Trampa | Qué pasa | Defensa |
|---|---|---|
| `alg: none` | Un token sin firma que dice «no hace falta comprobar» | Fijar la lista de algoritmos admitidos |
| Confusión de algoritmos | Un token HS256 firmado con la clave **pública** RSA del servidor, que el servidor acepta como HMAC | Fijar el algoritmo esperado para cada clave |
| Secreto HS256 débil | Se adivina por fuerza bruta a partir de un token | Secretos aleatorios de al menos 256 bits |
| No validar `exp`, `aud`, `iss` | Tokens caducados o emitidos para otra API | Validar todas las afirmaciones |

PyJWT obliga a indicar los algoritmos. Con un token falso con `alg: none` y `rol: admin`:

```text
decode con algorithms=['HS256']: InvalidAlgorithmError - The specified alg value is not allowed
decode sin indicar algorithms:   DecodeError - It is required that you pass in a value for the "algorithms" argument
```

## Puntos clave

- La privada firma y descifra; la pública verifica y cifra. Para datos se usa cifrado híbrido.
- Ed25519 es la opción por defecto para firmar: firmas de 64 bytes y claves públicas de 32.
- Un HMAC usa una clave compartida: verifica quien puede crear; compáralo en tiempo constante.
- X25519 acuerda un secreto con claves públicas efímeras; TLS 1.3 lo hace en cada conexión.
- La carga de un JWT se lee sin clave; la firma solo impide modificarla.
- Al validar un JWT, fija los algoritmos admitidos y comprueba `exp`, `aud` e `iss`.

## Referencias

- IETF, [RFC 8032: EdDSA](https://www.rfc-editor.org/rfc/rfc8032.html) y [RFC 7748: X25519](https://www.rfc-editor.org/rfc/rfc7748.html).
- IETF, [RFC 2104: HMAC](https://www.rfc-editor.org/rfc/rfc2104.html).
- IETF, [RFC 8725: JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725.html).
- NIST, [FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final).
- [PyJWT](https://pyjwt.readthedocs.io/en/stable/).
