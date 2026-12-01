# Autenticación y criptografía

## Objetivos de aprendizaje

- **4.1** Guardar contraseñas con una función lenta y con sal.
- **4.2** Proteger las sesiones con los atributos de las cookies.
- **4.3** Reforzar la autenticación: MFA, límites de intentos y contraseñas.
- **4.4** Aplicar la criptografía de forma correcta: TLS y bibliotecas probadas.

## Contraseñas

Las contraseñas **nunca** se guardan en claro ni cifradas (se podrían descifrar): se guarda un **hash**. Pero no cualquier hash. Medido en el laboratorio:

```text
SHA-256: 0.24 µs por intento → 4,152,575 intentos/s
Argon2id: 37.2 ms por intento → 27 intentos/s
Argon2id es unas 154,468 veces más lento
```

SHA-256 está diseñado para ser **rápido**, y eso ayuda al atacante: con una tarjeta gráfica, prueba miles de millones de contraseñas por segundo contra una base de datos robada. **Argon2id** está diseñado para ser **lento y consumir memoria** (la biblioteca `argon2-cffi` usa por defecto 3 pasadas, 64 MiB y 4 hilos). Para un usuario que inicia sesión, 37 ms no se notan; para un atacante, multiplica el coste por cien mil.

```python
from argon2 import PasswordHasher

ph = PasswordHasher()
h = ph.hash("secreto")       # $argon2id$v=19$m=65536,t=3,p=4$fuWgflvBbQJYnublMlp6zw$ofe1On…
ph.verify(h, "secreto")      # True
ph.verify(h, "Secreto")      # VerifyMismatchError
```

- Cada hash lleva una **sal** aleatoria: dos usuarios con la misma contraseña tienen hashes distintos (comprobado: `True`), y las tablas precalculadas no sirven.
- El hash guarda sus **parámetros**, así que se pueden endurecer con el tiempo y volver a calcular al iniciar sesión.

OWASP recomienda **Argon2id** con al menos 19 MiB de memoria, 2 iteraciones y paralelismo 1; si no está disponible, scrypt, y bcrypt para sistemas heredados.

## Sesiones y cookies

| Atributo | Efecto |
|---|---|
| `HttpOnly` | JavaScript no puede leer la cookie: un XSS no la roba directamente |
| `Secure` | Solo se envía por HTTPS |
| `SameSite=Lax` | No se envía en peticiones iniciadas desde otros sitios (lección 2) |

Además: identificador de sesión largo y aleatorio, **renovarlo** al iniciar sesión, caducidad por inactividad y cierre de sesión que la invalide en el servidor.

## Autenticación robusta

- **MFA** (segundo factor): la medida más eficaz contra contraseñas robadas. Preferibles las llaves de acceso (*passkeys*) o una aplicación de autenticación a los SMS.
- **Límites de intentos** y retrasos crecientes contra la fuerza bruta y el relleno de credenciales.
- **Contraseñas**: la guía NIST SP 800-63B pide longitud mínima y comprobarlas contra listas de contraseñas filtradas, en vez de reglas de composición y cambios periódicos obligatorios.
- **Mensajes neutros**: «usuario o contraseña incorrectos», sin revelar cuál de los dos falla.
- Mejor aún, delegar en un proveedor de identidad (OIDC con Keycloak o Entra ID, en sus temas).

## Criptografía

- **TLS** en todas las conexiones, también las internas; HSTS para que el navegador no vuelva a HTTP.
- **No inventes** criptografía: usa bibliotecas probadas y sus valores por defecto modernos.
- Algoritmos obsoletos (MD5, SHA-1 para firmas, DES) fuera.
- Claves y secretos en un gestor de secretos, nunca en el código ni en el repositorio.
- Números aleatorios para seguridad con un generador criptográfico (`secrets` en Python, `SecureRandom` en Java), no con `random`.

## Puntos clave

- Contraseñas con Argon2id: 27 intentos por segundo frente a más de 4 millones con SHA-256.
- La sal hace distintos los hashes de contraseñas iguales; el hash guarda sus parámetros.
- Cookies de sesión con `HttpOnly`, `Secure` y `SameSite`; renuévala al iniciar sesión.
- MFA, límites de intentos y comprobación contra contraseñas filtradas.
- TLS en todo, bibliotecas probadas y generadores aleatorios criptográficos.

## Referencias

- OWASP, [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- OWASP, [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
- OWASP, [A04:2025 Cryptographic Failures](https://owasp.org/Top10/2025/A04_2025-Cryptographic_Failures/) y [A07:2025 Authentication Failures](https://owasp.org/Top10/2025/A07_2025-Authentication_Failures/).
- NIST, [SP 800-63B-4: Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html).
