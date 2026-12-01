# Fallos parciales

## Objetivos de aprendizaje

- **1.1** Explicar qué hace distinto a un sistema distribuido: los fallos parciales.
- **1.2** Interpretar un timeout como «no sé qué pasó», no como «falló».
- **1.3** Distinguir las semánticas de entrega: como mucho una vez, al menos una vez y efecto de una sola vez.
- **1.4** Reconocer las suposiciones falsas sobre la red que causan errores.

Los resultados son de Python 3.12, con un cliente y un servidor en el mismo equipo. El tema de microservicios trata los timeouts, el interruptor y los reintentos con espera exponencial; aquí se ve por qué hacen falta.

## Lo que cambia al distribuir

En un solo proceso, una llamada a función o termina o el programa entero falla. Entre dos máquinas aparece algo nuevo: el **fallo parcial**. Una parte falla y el resto sigue, y quien espera no sabe qué ha pasado:

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servicio de pagos
    C->>S: cobrar 50 €
    Note over S: ¿no llegó?<br/>¿llegó y está procesando?<br/>¿cobró y se perdió la respuesta?
    Note over C: 300 ms sin respuesta
```

```nodos
C:
  titulo: Cliente
  texto: Solo ve silencio. Desde su lado, las tres situaciones son idénticas.
S:
  concepto: fallo-parcial
```

Un **timeout** no dice que la operación fallara. Dice que **no se sabe**.

## Reintentar sin saber

Un servidor de pagos que tarda 500 ms en responder y un cliente con timeout de 300 ms que reintenta hasta tres veces:

```text
  intento 1: sin respuesta en 300 ms, reintento
  intento 2: sin respuesta en 300 ms, reintento
  intento 3: sin respuesta en 300 ms, reintento
sin clave de idempotencia: el cliente no sabe si se cobró
  cargos registrados: 3
```

El servidor procesó las tres peticiones: **tres cargos** por una compra, y el cliente cree que ninguno salió bien. Con una **clave de idempotencia** que el cliente repite en cada intento, el servidor reconoce la repetición:

```text
con clave de idempotencia: el cliente no sabe si se cobró
  cargos registrados: 1
```

El cliente sigue sin saber el resultado, pero ya puede reintentar sin miedo y, más tarde, consultar el estado por esa misma clave.

## Semánticas de entrega

| Semántica | Cómo se consigue | Riesgo |
|---|---|---|
| **Como mucho una vez** | No reintentar | Operaciones perdidas |
| **Al menos una vez** | Reintentar hasta recibir confirmación | Duplicados, como los tres cargos |
| **Efecto de una sola vez** | Al menos una vez **más** un receptor idempotente | Hay que guardar las claves ya procesadas |

La entrega «exactamente una vez» por la red no existe: lo que se consigue es que el **efecto** ocurra una sola vez, deduplicando en el receptor. Es lo mismo que hacen los consumidores idempotentes de Kafka o el outbox (temas de mensajería y de arquitectura dirigida por eventos).

## Suposiciones falsas

Las «falacias de la computación distribuida», una lista clásica de Sun Microsystems de los años noventa, recogen lo que los programadores suponen sin darse cuenta:

| Suposición | Realidad |
|---|---|
| La red es fiable | Se pierden paquetes, se cortan conexiones |
| La latencia es cero | Cada llamada cuesta de microsegundos a cientos de milisegundos |
| El ancho de banda es infinito | Las respuestas grandes saturan enlaces |
| La red es segura | Hay que cifrar y autenticar (temas de TLS y seguridad) |
| La topología no cambia | Los contenedores aparecen y desaparecen con otras IP |
| Hay un solo administrador | Cada equipo cambia su parte |
| El transporte no cuesta | Serializar y enviar tiene coste en CPU y dinero |
| La red es homogénea | Conviven versiones, protocolos y hardware distintos |

Y los reintentos deben llevar **espera exponencial con variación aleatoria** (jitter), como explica la Builders' Library de AWS: si todos los clientes reintentan a la vez, convierten un fallo breve en una avalancha.

## Puntos clave

- Lo propio de un sistema distribuido es el fallo parcial: una parte falla y las demás no lo saben.
- Un timeout significa «no sé qué pasó»: la operación pudo hacerse.
- Reintentar sin idempotencia duplica: en la prueba, tres cargos por una compra.
- Con una clave de idempotencia repetida en cada intento, el servidor aplica la operación una sola vez.
- «Exactamente una vez» por la red no existe; se consigue el efecto de una sola vez con al menos una vez más deduplicación.
- Reintenta con espera exponencial y variación aleatoria para no provocar avalanchas.

## Referencias

- Amazon Builders' Library, [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).
