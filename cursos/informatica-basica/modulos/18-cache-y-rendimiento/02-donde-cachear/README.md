# Dónde cachear

## Objetivos de aprendizaje

- **2.1** Recorrer las capas donde se puede cachear, del navegador a la base de datos.
- **2.2** Comparar el coste de leer de cada capa con datos medidos.
- **2.3** Elegir entre una caché en el proceso y una compartida como Redis.
- **2.4** Diseñar las claves de caché y medir la tasa de aciertos.

Los tiempos son de Python 3.12 y Redis 8.10 en el mismo equipo (Redis en Docker).

## Capas

Un dato puede guardarse en muchos sitios entre el usuario y la base de datos. Cuanto más cerca del usuario, menos viaje, pero más difícil de invalidar:

```mermaid
flowchart LR
    N["<b>Navegador</b><br/>Cache-Control"]
    CDN["<b>CDN o proxy</b><br/>caché compartida"]
    APP["<b>Memoria del proceso</b><br/>lru_cache, Caffeine"]
    R[("<b>Redis</b><br/>compartida entre instancias")]
    BD[("<b>Base de datos</b><br/>su propia caché de páginas")]
    N --> CDN --> APP --> R --> BD
    class N actor
    class CDN servicio
    class APP componente
    class R,BD dato
    class R foco
```

```nodos
N:
  titulo: Navegador
  texto: Se controla con Cache-Control y ETag. Es la caché más barata, pero no se puede invalidar desde el servidor.
  seccion: 18-cache-y-rendimiento/01-medir-antes-de-optimizar#es-una-caché-la-respuesta
CDN:
  titulo: CDN o proxy inverso
  texto: Comparte respuestas entre muchos usuarios. Nunca debe guardar respuestas que dependan del usuario.
APP:
  titulo: Memoria del proceso
  texto: La más rápida (decenas de nanosegundos), pero cada instancia tiene su copia y se pierde al reiniciar.
R:
  titulo: Redis
  texto: Una sola copia para todas las instancias, a un viaje de red. Es la opción habitual para datos de aplicación.
BD:
  titulo: Base de datos
  texto: Ya guarda en memoria las páginas que más se leen. Una consulta bien indexada sobre datos calientes puede ser más rápida de lo que se cree.
```

Las cachés HTTP (navegador y CDN) se ven en el tema de HTTP y la web. Este tema se centra en la caché de la aplicación.

## Lo que cuesta cada capa

El mismo producto, leído de tres sitios:

```text
lru_cache en el proceso:       0.06 µs
Redis en local:              280.1 µs
origen (consulta simulada): 20107 µs
```

Cada capa está a **órdenes de magnitud** de la siguiente: unos 60 nanosegundos frente a unos 280 microsegundos, frente a 20 milisegundos. La lectura de Redis incluye el viaje por la red de Docker y deserializar el JSON. En una red real entre máquinas, súmale la latencia de la red.

## En el proceso o compartida

| | En el proceso (`lru_cache`, Caffeine en Java) | Compartida (Redis) |
|---|---|---|
| Velocidad | Nanosegundos | Cientos de microsegundos a milisegundos |
| Copias | Una por instancia: 10 instancias, 10 copias | Una sola |
| Invalidación | Hay que avisar a todas las instancias | Un `DEL` basta |
| Reinicio | Se pierde | Sobrevive al reinicio de la aplicación |
| Memoria | La del propio proceso | La de Redis |

Combinarlas es habitual: una caché **pequeña y de vida corta en el proceso** para las claves muy calientes, delante de Redis. El precio es que, durante esa vida corta, cada instancia puede tener una versión distinta.

## Claves y tasa de aciertos

- **Claves con espacio de nombres y versión:** `producto:v2:7`. Al cambiar el formato de lo que se guarda, se sube la versión y las claves antiguas caducan solas.
- **Todo lo que cambia la respuesta va en la clave:** el idioma, la moneda, los permisos. Si la respuesta depende del usuario, la clave también.
- **Mide los aciertos:** `functools.lru_cache` los cuenta solo. Tras 2000 lecturas del mismo producto:

```text
CacheInfo(hits=2000, misses=1, maxsize=1000, currsize=1)
```

En Redis, `INFO stats` da `keyspace_hits` y `keyspace_misses`. Una tasa de aciertos baja significa que la caché añade trabajo sin ahorrar casi nada.

## Puntos clave

- Se puede cachear en el navegador, una CDN, la memoria del proceso, Redis y la propia base de datos; más cerca es más rápido y más difícil de invalidar.
- En la prueba: 0,06 µs en memoria, 280 µs en Redis y 20 ms en el origen.
- La caché en el proceso es la más rápida, pero hay una copia por instancia; Redis da una sola copia compartida.
- Una caché pequeña en el proceso delante de Redis sirve para las claves muy calientes.
- Pon en la clave todo lo que cambia la respuesta, con espacio de nombres y versión.
- Mide la tasa de aciertos: si es baja, la caché sobra o está mal diseñada.

## Referencias

- Python, [functools.lru_cache](https://docs.python.org/3/library/functools.html).
- Redis, [Keys and values](https://redis.io/docs/latest/develop/use/keyspace/).
- Spring Framework, [Cache Abstraction](https://docs.spring.io/spring-framework/reference/integration/cache.html).
