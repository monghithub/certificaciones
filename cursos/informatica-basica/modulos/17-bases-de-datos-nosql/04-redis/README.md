# Redis

## Objetivos de aprendizaje

- **4.1** Elegir la estructura de datos de Redis adecuada.
- **4.2** Usar operaciones atómicas en lugar de leer y escribir.
- **4.3** Implementar una caché con el patrón cache-aside y caducidad.
- **4.4** Conocer la persistencia y la política de memoria por defecto.

## Estructuras

**Redis** guarda claves cuyo valor es una **estructura de datos** en memoria, con operaciones específicas:

| Estructura | Uso típico |
|---|---|
| Cadena | Caché de un valor, contador (`INCR`) |
| Hash | Un objeto con campos (una sesión) |
| Lista | Cola sencilla |
| Conjunto | Elementos únicos (usuarios conectados) |
| Conjunto ordenado | Ranking por puntuación |
| Stream | Registro de eventos con grupos de consumidores |

Desde 2024 existe **Valkey**, una bifurcación comunitaria compatible, mantenida en la Linux Foundation.

## Operaciones atómicas

Contar visitas leyendo, sumando y escribiendo, con 8 hilos que hacen 1 000 incrementos cada uno:

```python
v = int(r.get("visitas"))
r.set("visitas", v + 1)          # GET + SET
r.incr("visitas")                # INCR
```

```text
8 hilos x 1000 incrementos → GET+SET: 1645 | INCR: 8000
```

Con GET+SET se **perdieron 6 355 incrementos**: dos hilos leen el mismo valor y los dos escriben el mismo resultado. `INCR` lo hace **dentro** de Redis en un paso, sin carrera. Redis ofrece muchas operaciones así (`INCRBY`, `SETNX`, `ZINCRBY`, `LPUSH`) y scripts en Lua o funciones para combinar varias de forma atómica.

## Caducidad

Una clave puede tener **TTL**:

```python
r.set("sesion:abc", "ana", ex=2)
# TTL inicial: 2 | existe: 1
# tras 2,2 s existe: 0 | TTL: -2      (-2: la clave no existe)
```

Ideal para sesiones, códigos de verificación o límites por ventana de tiempo.

## Cache-aside

```python
def obtener(pid):
    clave = f"producto:{pid}"
    if (v := r.get(clave)) is not None:
        return v                          # acierto
    v = producto_lento(pid)               # fallo: al origen (50 ms simulados)
    r.set(clave, v, ex=60)                # guardar con caducidad
    return v
```

```text
obtener(7) desde origen: 53.2 ms
obtener(7) desde caché: 0.6 ms
obtener(7) desde caché: 0.2 ms
tras invalidar, desde origen: 51.6 ms
```

Al **modificar** el producto, se borra su clave (`r.delete("producto:7")`) y la siguiente lectura vuelve al origen. Cuestiones a decidir:

```mermaid
sequenceDiagram
    participant APP as Aplicación
    participant R as Redis
    participant BD as Origen lento
    APP->>R: GET producto:7
    R-->>APP: nil (fallo)
    APP->>BD: consulta (unos 50 ms)
    BD-->>APP: producto
    APP->>R: SET producto:7 EX 60
    APP->>R: GET producto:7
    R-->>APP: acierto (menos de 1 ms)
    Note over APP,R: al modificar el producto, DEL producto:7
```

```nodos
APP:
  concepto: cache-aside
R:
  concepto: redis
BD:
  titulo: Origen
  texto: La base de datos o el servicio lento. En la prueba, 53,2 ms la primera vez y 51,6 ms tras invalidar, frente a 0,6 y 0,2 ms desde la caché.
```

- **Caducidad** siempre, aunque se invalide: limita el daño de una invalidación olvidada.
- La caché puede servir datos **algo antiguos**: úsala donde eso se tolere.
- Si una clave muy pedida caduca, muchas peticiones van a la vez al origen (*estampida*): se mitiga con caducidades con variación aleatoria o con un bloqueo para que solo una la regenere.

## Otros usos

```python
r.zadd("ranking", {"ana": 120, "luis": 340, "eva": 210, "juan": 90})
r.zincrby("ranking", 200, "ana")
r.zrange("ranking", 0, 2, desc=True, withscores=True)
# [('luis', 340.0), ('ana', 320.0), ('eva', 210.0)]
```

Un **limitador de peticiones** de ventana fija, 5 por segundo: `INCR` sobre una clave por usuario y segundo, con caducidad. Siete peticiones seguidas dieron `[True, True, True, True, True, False, False]`.

## Persistencia y memoria

La configuración por defecto del contenedor oficial de Redis 8.10:

```text
save: 3600 1 300 100 60 10000      appendonly: no
maxmemory: 0                       maxmemory-policy: noeviction
```

- **Persistencia**: solo instantáneas periódicas (RDB); si se cae entre dos, se pierden las últimas escrituras. Para más durabilidad, `appendonly yes` (AOF).
- **Memoria**: sin límite y sin desalojo. Como caché, conviene fijar `maxmemory` y una política como `allkeys-lru`, para que descarte las claves menos usadas en vez de rechazar escrituras.

Redis es una buena caché y un buen almacén auxiliar; para datos que no se pueden perder, la fuente de verdad suele ser otra base.

## Puntos clave

- Elige la estructura: cadenas, hashes, listas, conjuntos, conjuntos ordenados, streams.
- Operaciones atómicas en Redis: GET+SET perdió 6 355 de 8 000 incrementos; INCR, ninguno.
- TTL para sesiones, códigos y ventanas de tiempo.
- Cache-aside: de 53 ms a menos de 1 ms; invalida al modificar y pon siempre caducidad.
- Por defecto, instantáneas periódicas y memoria sin límite: configúralo según el uso.

## Referencias

- Redis, [Data types](https://redis.io/docs/latest/develop/data-types/) y [Sorted sets](https://redis.io/docs/latest/develop/data-types/sorted-sets/).
- Redis, [INCR](https://redis.io/docs/latest/commands/incr/) y [EXPIRE](https://redis.io/docs/latest/commands/expire/).
- Redis, [Persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) y [Key eviction](https://redis.io/docs/latest/develop/reference/eviction/).
- Redis, [Patterns](https://redis.io/docs/latest/develop/use/patterns/).
- [Valkey](https://valkey.io/).
