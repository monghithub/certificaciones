# Aleatoriedad y secretos

## Objetivos de aprendizaje

- **5.1** Distinguir un generador aleatorio criptográfico de uno que no lo es.
- **5.2** Generar tokens, claves e identificadores seguros.
- **5.3** Guardar y repartir los secretos de una aplicación fuera del código.
- **5.4** Responder a un secreto filtrado: rotar, revocar y revisar.

Las pruebas usan Python 3.12. Gran parte de los fallos reales de criptografía no están en los algoritmos, sino en cómo se generan y se guardan las claves.

## Aleatorio no es impredecible

El módulo `random` de Python usa el algoritmo **Mersenne Twister**: rápido y con buenas propiedades estadísticas para simulaciones, pero **predecible**. Su estado interno se reconstruye a partir de 624 salidas de 32 bits. En la prueba, tras observar 624 números de un generador con semilla desconocida:

```text
tras observar 624 salidas, las 5 siguientes coinciden: True
token «aleatorio» de la víctima: 8583649615601854702 | predicción: 8583649615601854702
```

Un atacante que vea suficientes valores (identificadores, códigos de invitación) puede predecir el siguiente token de recuperación de contraseña. La documentación de Python lo advierte: los generadores de `random` **no deben usarse para seguridad**; para eso está el módulo `secrets`.

```mermaid
flowchart LR
    Q{"<b>¿Lo puede aprovechar<br/>un atacante si lo adivina?</b>"}
    R["<b>random</b><br/>simulaciones, pruebas, juegos"]
    S["<b>secrets / os.urandom</b><br/>tokens, claves, sales"]
    Q -->|"no"| R
    Q -->|"sí"| S
    class Q decision
    class R componente
    class S idea
    class S foco
```

```nodos
Q:
  titulo: La pregunta
  texto: Si alguien gana algo adivinando el valor (un token, una clave, un identificador de sesión), hace falta un generador criptográfico.
R:
  titulo: random
  texto: Mersenne Twister. Reproducible con una semilla, lo que es útil en pruebas, pero predecible a partir de sus salidas.
S:
  concepto: csprng
```

## Generar bien

| Necesidad | En Python |
|---|---|
| Token para una URL (recuperar contraseña, invitación) | `secrets.token_urlsafe(32)` |
| Token en hexadecimal | `secrets.token_hex(32)` |
| Clave de 256 bits | `os.urandom(32)`, o `AESGCM.generate_key(256)` |
| Comparar tokens | `secrets.compare_digest(a, b)` |
| Identificador no secuencial | `uuid.uuid4()` |

`secrets.token_urlsafe(32)` usa 32 bytes aleatorios (256 bits) y los codifica en 43 caracteres, como `U3vJnDNO3BDmAtMQHNzmimPqOyEMHsiTqvpC5e2iOH0`. En Java, el equivalente es `SecureRandom`.

Un UUID v4 es aleatorio, pero no se diseñó como secreto. Para un token de seguridad usa `secrets`.

## Gestionar los secretos

Un **secreto** es cualquier dato que da acceso: contraseñas de bases de datos, claves de API, claves de cifrado, certificados privados. Dónde guardarlo:

| Lugar | Valoración |
|---|---|
| En el código o en el repositorio | **Nunca.** Queda en la historia de Git aunque se borre después |
| Variables de entorno desde un `.env` con permisos 600, fuera de Git | Aceptable en un servidor pequeño; cuidado con los volcados y los registros |
| Gestor de secretos (Vault, el de la nube, secretos de Kubernetes cifrados) | Lo recomendable: acceso por identidad, auditoría y rotación |

Prácticas de la hoja de ayuda de la OWASP:

- **Mínimo privilegio:** cada servicio, solo los secretos que necesita.
- **Rotación:** cambiar los secretos de forma periódica, y de inmediato si se sospecha una filtración. Mejor aún, credenciales temporales que caducan solas.
- **Auditoría:** saber quién leyó qué secreto y cuándo.
- **Separar las claves de los datos:** con el **cifrado de sobre**, cada dato se cifra con su propia clave y esa clave se cifra con una clave maestra que vive en un servicio de gestión de claves y nunca sale de él.
- **No registrarlos:** ni en los registros de la aplicación, ni en los mensajes de error, ni en la salida de la CI.

## Si un secreto se filtra

Un secreto subido a un repositorio, incluso uno privado o durante unos minutos, se da por **comprometido**. Borrar el commit no basta: puede haberse clonado, y hay servicios que rastrean los repositorios públicos en busca de claves. El orden:

1. **Revocar o rotar** el secreto, para que deje de funcionar. Es lo primero.
2. **Revisar los registros** del servicio afectado por si se usó.
3. **Limpiar** la historia del repositorio si procede, sabiendo que no sustituye a lo anterior.
4. **Prevenir:** análisis de secretos en la CI y en la forja. GitHub analiza los repositorios en busca de secretos conocidos, y su protección de push puede bloquear un push que los contenga.

## Puntos clave

- `random` es predecible: 624 salidas bastaron para predecir las siguientes.
- Para tokens, claves y sales usa `secrets` u `os.urandom` (en Java, `SecureRandom`).
- `secrets.token_urlsafe(32)` da 256 bits; compara tokens con `compare_digest`.
- Nunca guardes secretos en el código ni en el repositorio; usa un gestor con mínimo privilegio, auditoría y rotación.
- El cifrado de sobre separa las claves de los datos.
- Ante una filtración, lo primero es revocar o rotar, no borrar el commit.

## Referencias

- Python, [secrets](https://docs.python.org/3/library/secrets.html) y [random](https://docs.python.org/3/library/random.html).
- OWASP, [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- GitHub Docs, [Secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning).
