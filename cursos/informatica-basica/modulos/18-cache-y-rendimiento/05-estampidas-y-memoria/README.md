# Estampidas y memoria

## Objetivos de aprendizaje

- **5.1** Reproducir una estampida y protegerse con un cerrojo en Redis.
- **5.2** Explicar por qué hay que volver a mirar la caché después de conseguir el cerrojo.
- **5.3** Elegir la política de expulsión de Redis según el uso.
- **5.4** Reconocer las claves calientes y cómo repartir su carga.

Las pruebas usan Python 3.12 con 50 hilos y Redis 8.10 en Docker.

## La estampida

Una clave muy leída caduca y, en ese instante, 50 peticiones la buscan a la vez. Ninguna la encuentra, así que las 50 van al origen, justo lo que la caché debía evitar. Repetido tres veces con un origen que tarda 200 ms:

```text
sin protección:                            50 llamadas al origen en 0.32 s
con cerrojo en Redis:                       2 llamadas al origen en 0.41 s
con cerrojo y volviendo a mirar la caché:   1 llamadas al origen en 0.23 s
```

## Un cerrojo en Redis

Solo quien consigue el cerrojo regenera la clave; los demás esperan un poco y vuelven a leer:

```python
def con_cerrojo(pid):
    while True:
        v = r.get(f"p:{pid}")
        if v: return json.loads(v)
        if r.set(f"cerrojo:{pid}", "1", nx=True, ex=5):   # solo uno lo consigue
            try:
                v = r.get(f"p:{pid}")                      # otro pudo regenerarla mientras tanto
                if v: return json.loads(v)
                d = origen(pid); r.set(f"p:{pid}", json.dumps(d), ex=60); return d
            finally:
                r.delete(f"cerrojo:{pid}")
        time.sleep(0.02)                                   # los demás esperan y vuelven a leer
```

```mermaid
flowchart TD
    G["<b>GET p:1</b>"]
    H["<b>Devuelve el valor</b>"]
    L{"<b>SET cerrojo NX EX 5</b>"}
    R["<b>Vuelve a mirar la caché</b>"]
    O["<b>Lee del origen</b><br/>y guarda con TTL"]
    E["<b>Espera 20 ms</b>"]
    G -->|"está"| H
    G -->|"no está"| L
    L -->|"lo consigue"| R
    R -->|"no está"| O
    R -->|"está"| H
    L -->|"otro lo tiene"| E
    E --> G
    class G,E accion
    class L decision
    class R proceso
    class R foco
    class O dato
    class H componente
```

```nodos
G:
  titulo: Leer la caché
  texto: En el camino normal, la clave está y no se toca el cerrojo.
L:
  concepto: estampida
R:
  titulo: Volver a mirar
  texto: Entre el primer GET y conseguir el cerrojo, otro hilo pudo regenerar la clave y soltarlo. Sin esta comprobación, en la prueba hubo 2 llamadas al origen en lugar de 1.
O:
  titulo: Origen
  texto: Solo llega aquí quien tiene el cerrojo y no encuentra la clave.
E:
  titulo: Esperar y reintentar
  texto: Los demás no van al origen; esperan un poco y vuelven a leer.
H:
  titulo: Respuesta
  texto: Sale de la caché, la cargara quien la cargara.
```

Detalles que importan:

- **`NX` y `EX` en la misma orden:** `SET … NX EX 5` crea el cerrojo solo si no existe y le pone caducidad de forma atómica. Si el proceso muere con el cerrojo, caduca solo.
- **Volver a mirar:** sin esa segunda lectura, un hilo que falló el primer `GET` y consigue el cerrojo justo cuando otro lo suelta vuelve a ir al origen.
- **Un cerrojo así no sirve para la exclusión mutua estricta:** si el origen tarda más que el `EX`, otro puede entrar. Para evitar estampidas basta; para proteger datos, la documentación de Redis describe algoritmos más cuidadosos.

Alternativas: **refrescar antes de caducar** (en segundo plano, cuando quede poco TTL) o **stale-while-revalidate** (lección 3), que sirven el valor antiguo y no dejan a nadie esperando.

## Cuando Redis se llena

Con `maxmemory` limitado a 4 MB y escribiendo 20 000 valores de 1 KB:

```text
política por defecto: noeviction | maxmemory: 0
noeviction:  claves=2557 expulsadas=0     error="command not allowed when used memory > 'maxmemory'."
allkeys-lru: claves=2544 expulsadas=17433 error=None
```

| Política | Qué hace al llenarse | Para qué |
|---|---|---|
| `noeviction` (por defecto) | **Rechaza las escrituras** con error | Redis como almacén de datos que no se pueden perder |
| `allkeys-lru` | Quita las claves usadas hace más tiempo | Caché general |
| `allkeys-lfu` | Quita las claves usadas con menos frecuencia | Caché con unas pocas claves muy populares |
| `volatile-lru`, `volatile-ttl`… | Solo quita claves con TTL | Mezcla de caché y datos permanentes en la misma instancia |

Un Redis usado como caché con la política por defecto **empieza a dar errores** en lugar de olvidar claves antiguas: la aplicación falla al escribir en la caché. Hay que fijar `maxmemory` y una política `allkeys-*`. Y `maxmemory 0`, el valor por defecto en 64 bits, significa sin límite: Redis crece hasta que el sistema se queda sin memoria.

## Claves calientes

Una sola clave que recibe una parte enorme del tráfico (la portada, el producto del anuncio de la tele) satura el nodo de Redis que la tiene, aunque el resto del clúster esté tranquilo. Se mitiga con:

- una **copia en la memoria del proceso** con TTL de pocos segundos delante de Redis (lección 2);
- **repartir la clave** en varias copias, `portada:1` … `portada:8`, y leer una al azar.

## Puntos clave

- Una estampida manda al origen todas las peticiones que encuentran a la vez una clave caducada; en la prueba, 50 llamadas.
- Un cerrojo con `SET NX EX` deja regenerar a uno solo; los demás esperan y vuelven a leer.
- Tras conseguir el cerrojo, vuelve a mirar la caché: sin eso hubo 2 llamadas al origen en lugar de 1.
- Refrescar antes de caducar o stale-while-revalidate evitan además que alguien espere.
- La política por defecto de Redis, `noeviction`, rechaza escrituras al llenarse; para caché usa `maxmemory` y `allkeys-lru` o `allkeys-lfu`.
- Las claves calientes se alivian con una copia corta en el proceso o repartiéndolas en varias claves.

## Referencias

- Redis, [Key eviction](https://redis.io/docs/latest/develop/reference/eviction/).
- Redis, [SET](https://redis.io/docs/latest/commands/set/) y [Distributed locks with Redis](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/).
