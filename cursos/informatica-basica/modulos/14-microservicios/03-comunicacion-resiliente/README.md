# Comunicación resiliente

## Objetivos de aprendizaje

- **3.1** Elegir entre comunicación síncrona y asíncrona.
- **3.2** Proteger las llamadas con tiempos de espera e interruptores.
- **3.3** Reintentar con espera exponencial sin duplicar operaciones.

Las mediciones de esta lección salen de dos servicios FastAPI reales, `pedidos` y `inventario`, en `127.0.0.1`.

## Síncrona o asíncrona

- **Síncrona** (HTTP/REST, gRPC): el que llama espera la respuesta. Sencilla, pero **acopla en el tiempo**: si el otro está caído o lento, el que llama también.
- **Asíncrona** (mensajes, eventos): se publica y se sigue. Desacopla en el tiempo, a cambio de consistencia eventual (temas de mensajería y de arquitectura dirigida por eventos).

Regla práctica: síncrona para **consultas** que necesitan respuesta ya; asíncrona para **avisar** de hechos y para procesos largos.

## Tiempos de espera

`inventario` se vuelve lento (5 s por respuesta). `pedidos` lo llama **sin tiempo de espera**:

```text
inventario sano, sin timeout:   0.10 s, {200: 20}
inventario lento, sin timeout:  5.09 s, {200: 20}
```

Cada petición de `pedidos` queda **retenida** 5 s, ocupando conexiones y memoria. Con tráfico real, se agotan y `pedidos` deja de atender **todo**, también lo que no necesita inventario: un **fallo en cascada**. Toda llamada por red necesita un **tiempo de espera**, ajustado a lo que el que llama puede permitirse.

## Interruptor

Con un tiempo de espera de 0,5 s y un **interruptor** (*circuit breaker*) que se abre tras 3 fallos:

```text
inventario lento, protegido (1):  0.52 s, {504: 5}
inventario lento, protegido (2):  0.02 s, {503: 20}
inventario lento, protegido (3):  0.02 s, {503: 20}
```

Las primeras peticiones esperan 0,5 s y fallan (504). Con 3 fallos, el interruptor se **abre**: las siguientes fallan **al instante** (503), sin llamar a `inventario`. Así no se gastan recursos esperando y se deja respirar al servicio enfermo. Pasado un tiempo, el interruptor pasa a **semiabierto** y deja pasar una prueba: si va bien, se cierra.

```mermaid
stateDiagram-v2
    [*] --> Cerrado
    Cerrado --> Abierto: 3 fallos seguidos
    Abierto --> Semiabierto: pasa el tiempo de espera
    Semiabierto --> Cerrado: la prueba va bien
    Semiabierto --> Abierto: la prueba falla
```

```nodos
Cerrado:
  titulo: Cerrado
  texto: Estado normal. Las llamadas pasan y se cuentan los fallos (aquí, tiempos de espera de 0,5 s).
Abierto:
  concepto: circuit-breaker
Semiabierto:
  titulo: Semiabierto
  texto: Deja pasar una llamada de prueba. Si va bien, el interruptor se cierra. Si falla, vuelve a abrirse.
```

Fallar rápido permite **degradar**: mostrar el producto con «disponibilidad no confirmada» en vez de no mostrar nada.

## Reintentos e idempotencia

Muchos fallos son **transitorios**, y un reintento los supera. Pero hay que reintentar con cuidado:

- **Espera exponencial con variación aleatoria** (*backoff* con *jitter*): 100 ms, 200 ms, 400 ms… con algo de azar, para no sincronizar a miles de clientes contra un servicio que se recupera.
- **Límite** de intentos, y reintentar solo errores transitorios (no un 400).
- **Solo operaciones idempotentes**.

Un *timeout* no significa que la operación **no** se hiciera: quizá se hizo y la respuesta se perdió. `inventario` cobra y tarda 1 s en responder; el cliente espera 0,3 s y reintenta:

```text
== reintento tras timeout sin clave de idempotencia
  intento 1: timeout, se reintenta
  intento 2: timeout, se reintenta
  intento 3: timeout, se reintenta
  cobros realizados: 3
```

**Tres cobros** por una compra. Con una **clave de idempotencia**: el cliente genera un identificador único por operación, lo envía en una cabecera y lo repite en cada reintento; el servidor guarda el resultado por clave y, si la ve otra vez, lo devuelve sin repetir la operación:

```text
== reintento con Idempotency-Key
  intento 1: timeout, se reintenta con la misma clave
  respuesta {'cobro': 4}
  cobros realizados: 1
```

La cabecera `Idempotency-Key` se está estandarizando en un borrador del IETF (grupo httpapi) y la usan ya muchas APIs de pagos.

## Puntos clave

- Síncrona para consultas inmediatas; asíncrona para avisar de hechos y procesos largos.
- Sin tiempo de espera, un servicio lento retuvo cada petición 5 s: es el inicio de un fallo en cascada.
- El interruptor abierto hizo fallar en 0,02 s en vez de 0,5 s, sin cargar al servicio enfermo.
- Reintenta con espera exponencial y variación, con límite, y solo lo transitorio.
- Un *timeout* no implica que no se hiciera: sin clave de idempotencia hubo 3 cobros; con ella, 1.

## Referencias

- Martin Fowler, [Circuit Breaker](https://martinfowler.com/bliki/CircuitBreaker.html).
- Microsoft, [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) y [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry).
- AWS Builders' Library, [Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).
- IETF, [The Idempotency-Key HTTP Header Field](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/).
- gRPC, [Introduction](https://grpc.io/docs/what-is-grpc/introduction/).
