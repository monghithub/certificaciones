# El OWASP Top 10

## Objetivos de aprendizaje

- **1.1** Conocer las categorías del OWASP Top 10:2025.
- **1.2** Aplicar los principios generales: no confiar en la entrada, mínimo privilegio y defensa en profundidad.
- **1.3** Situar la seguridad a lo largo del desarrollo.

Los ataques del tema se han reproducido contra una aplicación FastAPI **deliberadamente vulnerable**, ejecutada solo en `127.0.0.1`, que tiene una versión vulnerable (`/v/…`) y otra corregida (`/s/…`) de cada ruta. Practica estas técnicas únicamente en sistemas propios o con autorización expresa.

## La lista

**OWASP** (*Open Worldwide Application Security Project*) publica el **Top 10**, las diez categorías de riesgo más importantes en aplicaciones web, a partir de datos de vulnerabilidades reales. La edición vigente es la de **2025**:

| | Categoría | En este tema |
|---|---|---|
| A01 | Control de acceso roto (incluye SSRF y CSRF) | Lección 2 |
| A02 | Configuración de seguridad incorrecta | Lección 5 |
| A03 | Fallos en la cadena de suministro de software | Lección 5 |
| A04 | Fallos criptográficos | Lección 4 |
| A05 | Inyección (incluye XSS) | Lección 3 |
| A06 | Diseño inseguro | Esta lección |
| A07 | Fallos de autenticación | Lección 4 |
| A08 | Fallos de integridad del software o de los datos | Lección 5 y tema de CI/CD |
| A09 | Fallos de registro y alerta de seguridad | Lección 5 |
| A10 | Mala gestión de condiciones excepcionales | Lección 5 |

Respecto a 2021, el **control de acceso** sigue el primero y ahora absorbe SSRF; aparecen dos categorías: **cadena de suministro** (A03, que amplía la de componentes vulnerables) y **condiciones excepcionales** (A10: errores mal tratados, fallar abierto).

## Principios

Casi todas las categorías se reducen a unas pocas ideas:

- **No confíes en la entrada**: todo lo que llega de fuera (parámetros, cabeceras, cookies, ficheros, respuestas de otros servicios) puede estar manipulado. Valida y trátalo como dato, nunca como código.
- **Comprueba en el servidor**: ocultar un botón o validar en el navegador es comodidad, no seguridad.
- **Mínimo privilegio**: cada usuario, servicio y credencial con los permisos justos.
- **Denegar por defecto**: si no hay una regla que permita algo, se deniega.
- **Defensa en profundidad**: varias capas independientes; si falla una, quedan las otras.

## Diseño inseguro

A06 recuerda que algunos fallos no son errores de código, sino de **diseño**: una recuperación de contraseña basada en «preguntas de seguridad», un flujo de compra que no limita intentos, un sistema que confía en el precio que envía el cliente. Ninguna revisión de código los arregla. Se evitan con **modelado de amenazas** al diseñar: ¿qué puede salir mal?, ¿quién querría abusar de esto y cómo?

## La seguridad en el ciclo de desarrollo

| Momento | Práctica |
|---|---|
| Diseño | Modelado de amenazas, requisitos de seguridad (OWASP ASVS) |
| Código | Bibliotecas seguras por defecto, revisión entre pares |
| CI | Análisis de dependencias, de secretos y estático |
| Producción | Cabeceras, registro de eventos de seguridad, alertas |

## Puntos clave

- El Top 10:2025 lo encabeza el control de acceso, que ahora incluye SSRF y CSRF.
- Novedades: fallos en la cadena de suministro (A03) y mala gestión de condiciones excepcionales (A10).
- No confíes en la entrada, comprueba en el servidor, mínimo privilegio, denegar por defecto y defensa en profundidad.
- El diseño inseguro se evita pensando en las amenazas al diseñar, no revisando código.

## Referencias

- OWASP, [Top 10:2025](https://owasp.org/Top10/2025/).
- OWASP, [Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/).
