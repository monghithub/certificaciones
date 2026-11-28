# Invalidación

## Objetivos de aprendizaje

- **4.1** Explicar por qué invalidar una caché es difícil.
- **4.2** Reproducir la carrera que deja un dato obsoleto con cache-aside.
- **4.3** Elegir entre borrar y actualizar la entrada al escribir.
- **4.4** Combinar TTL, versiones y eventos para limitar el tiempo de inconsistencia.

Las pruebas usan Python 3.12 con dos hilos y Redis 8.10.

## La parte difícil

Martin Fowler recoge una frase de Phil Karlton: «solo hay dos cosas difíciles en informática: invalidar cachés y poner nombres». Una caché es una **copia**, y en cuanto el origen cambia, la copia miente hasta que alguien la quita o la actualiza. Con lecturas y escrituras concurrentes, ese «alguien» puede llegar tarde.

## La carrera de cache-aside

El patrón habitual es: al leer, si no está en caché, leer de la base de datos y guardarlo; al escribir, actualizar la base de datos y **borrar** la entrada. Con un lector y un escritor intercalados así:

```mermaid
sequenceDiagram
    participant L as Lector
    participant C as Redis
    participant BD as Base de datos
    participant E as Escritor
    L->>C: GET p:2 → no está
    L->>BD: lee precio 10
    E->>BD: precio = 12
    E->>C: DEL p:2
    L->>C: SET p:2 = 10
    Note over C,BD: caché 10, base de datos 12, hasta que caduque
```

```nodos
L:
  titulo: Lector
  texto: Leyó de la base de datos antes del cambio, pero escribió en la caché después de la invalidación.
C:
  concepto: invalidacion
BD:
  titulo: Base de datos
  texto: Ya tiene el valor nuevo.
E:
  titulo: Escritor
  texto: Hizo lo correcto, actualizar y borrar, pero su borrado llegó antes de que el lector guardara el valor antiguo.
```

En la prueba, forzando ese orden con dos hilos:

```text
BD: {'precio': 12} | caché: {'precio': 10} ← obsoleta hasta que caduque, y sin TTL, para siempre
```

La ventana es pequeña (el lector tiene que tardar más que el escritor entre leer y guardar), pero con mucho tráfico ocurre. Por eso el **TTL** no es opcional: es lo que garantiza que el error tenga fecha de caducidad.

## Borrar o actualizar

Al escribir, ¿se borra la entrada o se escribe el valor nuevo en la caché?

| Estrategia | Problema |
|---|---|
| **Borrar** la entrada | La carrera anterior, rara y acotada por el TTL |
| **Actualizar** la entrada con el valor nuevo | Dos escritores concurrentes pueden dejar en la caché el valor del que escribió **primero** en la base de datos, aunque llegue el último a la caché |

Borrar es lo más seguro: la siguiente lectura recarga del origen. Actualizar solo es seguro si las escrituras en la caché van **condicionadas a una versión** que solo puede crecer.

## Limitar la inconsistencia

| Técnica | Qué aporta |
|---|---|
| **TTL siempre** | Un dato equivocado tiene caducidad. Corto si el dato cambia a menudo |
| **Versión en el dato** | Guardar la versión junto al valor y no escribir una versión menor que la que hay |
| **Doble borrado diferido** | Borrar al escribir y volver a borrar unos cientos de milisegundos después, para cubrir la carrera |
| **Invalidación por eventos** | El servicio dueño del dato publica un evento al cambiar, y cada caché lo escucha y borra su entrada. Con la captura de cambios de la base de datos (CDC) no se depende de que el código se acuerde |
| **No cachear lo que no tolera retraso** | Saldos, stock al confirmar un pedido: se leen del origen |

Y siempre la pregunta previa: **¿cuánto tiempo puede estar mal este dato sin que importe?** Esa respuesta fija el TTL y decide si cachearlo.

## Puntos clave

- Invalidar es difícil porque la caché es una copia y las lecturas y escrituras se intercalan.
- Con cache-aside, un lector lento puede guardar un valor antiguo justo después de que el escritor borre la entrada.
- El TTL limita cuánto dura ese error; sin TTL, el dato equivocado puede quedarse para siempre.
- Al escribir, borra la entrada en lugar de actualizarla, salvo que las escrituras en la caché vayan con versión.
- Versiones, doble borrado diferido e invalidación por eventos (CDC) reducen la ventana de inconsistencia.
- Decide primero cuánto tiempo puede estar mal el dato; si la respuesta es «nada», no lo caches.

## Referencias

- Martin Fowler, [TwoHardThings](https://martinfowler.com/bliki/TwoHardThings.html).
- Redis, [SET](https://redis.io/docs/latest/commands/set/).
