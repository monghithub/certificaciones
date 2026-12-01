# Hash y contraseñas

## Objetivos de aprendizaje

- **1.1** Explicar qué garantiza una función hash criptográfica y para qué se usa.
- **1.2** Explicar por qué un hash rápido no sirve para guardar contraseñas.
- **1.3** Guardar contraseñas con argon2id, sal y los parámetros recomendados.
- **1.4** Conocer las alternativas (scrypt, bcrypt, PBKDF2) y sus límites.

Los resultados son de Python 3.12 con `hashlib`, argon2-cffi 25.1 y bcrypt 5.0, en un equipo de sobremesa. Las cifras de velocidad dependen del equipo; lo que importa es la proporción.

## Funciones hash

Una **función hash criptográfica** convierte cualquier dato en un **resumen** de tamaño fijo, 256 bits en SHA-256. Propiedades:

| Propiedad | Significado |
|---|---|
| Determinista | La misma entrada da el mismo resumen |
| Unidireccional | A partir del resumen no se puede obtener la entrada |
| Resistente a colisiones | Es inviable encontrar dos entradas con el mismo resumen |
| Efecto avalancha | Un cambio mínimo cambia el resumen por completo |

```text
b'hola'   b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79
b'hola.'  3b952738efe124f6b34181cb9e608432741ab05df195462dc98b26f50f9ef217
b'Hola'   e633f4fc79badea1dc5db970cf397c8248bac47cc3acf9915ba60b5d76b0e88f
bits distintos entre hola y hola.: 125 de 256
```

Añadir un punto cambió casi la mitad de los bits, como se espera de un buen hash. Se usa para comprobar la integridad de un fichero descargado, identificar contenido (los objetos de Git, la caché de Docker) y como pieza de firmas y HMAC.

**MD5 y SHA-1 están rotos** frente a colisiones: no se usan para nada de seguridad. SHA-256, SHA-512 y SHA-3 son las opciones actuales.

## Por qué un hash rápido no sirve para contraseñas

Si una base de datos se filtra, el atacante prueba contraseñas candidatas (diccionarios, combinaciones) y compara sus hashes con los robados. Cuantos más hashes calcule por segundo, antes las encuentra. En la prueba:

```text
SHA-256:  2 116 052 hashes por segundo, en un solo hilo de Python
argon2id: 85 ms por hash, unos 12 por segundo
```

SHA-256 está diseñado para ser rápido, y una tarjeta gráfica calcula muchísimos más que un hilo de Python. Para contraseñas hace falta lo contrario: una función **lenta a propósito** y que necesite **mucha memoria**, para que el ataque no se pueda acelerar con hardware barato. Es la diferencia entre probar millones de contraseñas por segundo y probar decenas.

## argon2id

**argon2id** ganó en 2015 la Password Hashing Competition y se define en el RFC 9106. La OWASP recomienda como **mínimo** 19 MiB de memoria, 2 iteraciones y 1 hilo. Los valores por defecto de argon2-cffi son más altos:

```text
parámetros por defecto: 3 pasadas, 65536 KiB, 4 hilos
$argon2id$v=19$m=65536,t=3,p=4$CkW8wWGx6IQ10lUmzib3fg$tmZOjCWnowmdOrbuMJh0zY8db0CJLTONIPT1tYWorSE
```

```mermaid
flowchart LR
    PW["<b>Contraseña</b><br/>del usuario"]
    SAL["<b>Sal aleatoria</b><br/>distinta por usuario"]
    A2["<b>argon2id</b><br/>64 MiB, 3 pasadas"]
    BD[("<b>Base de datos</b><br/>algoritmo, parámetros, sal y hash")]
    PW --> A2
    SAL --> A2
    A2 --> BD
    class PW actor
    class SAL dato
    class A2 proceso
    class BD dato
    class A2 foco
```

```nodos
PW:
  titulo: Contraseña
  texto: Nunca se guarda ni se escribe en los registros. Solo se usa para calcular el hash.
SAL:
  concepto: sal
A2:
  concepto: hash-de-contrasenas
BD:
  titulo: Lo que se guarda
  texto: Una sola cadena con todo lo necesario para verificar, incluidos el algoritmo y los parámetros. Así se pueden endurecer los parámetros más adelante y volver a calcular el hash al iniciar sesión.
```

La cadena guarda el algoritmo, los parámetros, la **sal** y el resultado. La sal es aleatoria y distinta en cada hash: dos usuarios con la misma contraseña tienen hashes distintos, y las tablas precalculadas no sirven.

```text
dos hashes de «contrasena»: …fwlCboyuF2AWAfVYL8YkdZqjZLESvY | …ood4vL+Ykdw7QrkVZygQ625VGGfsZM
verifica bien: True
verifica mal: VerifyMismatchError
```

Con Spring Security, `Argon2PasswordEncoder` hace lo mismo en Java. Nunca escribas tu propio esquema de hash de contraseñas.

## Alternativas y sus límites

| Algoritmo | Cuándo | Recomendación de OWASP |
|---|---|---|
| **argon2id** | Primera opción | 19 MiB, 2 iteraciones, 1 hilo como mínimo |
| **scrypt** | Si no hay argon2id | Coste de CPU y memoria 2^17, bloque 8, paralelismo 1 |
| **bcrypt** | Sistemas existentes | Factor de trabajo 10 o más; límite de 72 bytes |
| **PBKDF2** | Si se exige FIPS-140 | 600 000 iteraciones con HMAC-SHA-256 |

El **límite de 72 bytes de bcrypt** es un detalle peligroso: las versiones anteriores truncaban en silencio, así que dos contraseñas largas que empezaran igual daban el mismo hash. bcrypt 5.0 ya lo rechaza:

```text
bcrypt con más de 72 bytes: password cannot be longer than 72 bytes, truncate manually if necessary
```

## Puntos clave

- Un hash criptográfico es determinista, unidireccional, resistente a colisiones y con efecto avalancha.
- MD5 y SHA-1 están rotos; usa SHA-256 o superior para integridad.
- Un hash rápido como SHA-256 no protege contraseñas: millones de pruebas por segundo frente a decenas con argon2id.
- Guarda contraseñas con argon2id, con al menos 19 MiB, 2 iteraciones y 1 hilo, y una sal por contraseña.
- La cadena resultante incluye algoritmo, parámetros y sal; permite endurecer los parámetros sin migrar a la fuerza.
- bcrypt solo para sistemas existentes, con su límite de 72 bytes; PBKDF2 si se exige FIPS.

## Referencias

- OWASP, [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- IETF, [RFC 9106: Argon2](https://www.rfc-editor.org/rfc/rfc9106.html).
- NIST, [FIPS 180-4: Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final).
