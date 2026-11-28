# Mensajería asíncrona

## Objetivos de aprendizaje

- **1.1** Explicar qué aporta la comunicación asíncrona con mensajes frente a las llamadas directas.
- **1.2** Distinguir el canal punto a punto de la publicación-suscripción.
- **1.3** Situar Kafka y RabbitMQ y elegir entre ellos.

## Llamar o avisar

Cuando el servicio de pedidos confirma una compra, varios sistemas tienen que enterarse: facturación, envíos, el correo al cliente. Si pedidos **llama directamente** a cada uno:

- Si envíos está caído, la compra falla o hay que reintentar a mano.
- Pedidos tiene que conocer a cada destinatario y cambiar cada vez que aparece uno nuevo.
- El cliente espera a que respondan todos.

Con **mensajería asíncrona**, pedidos publica un mensaje («pedido confirmado») en un **broker** y sigue con su trabajo. Cada interesado lo recibe cuando puede. Se gana:

| Ventaja | Qué significa |
|---|---|
| **Desacoplamiento** | El productor no conoce a los consumidores; añadir uno nuevo no lo cambia |
| **Tolerancia a fallos** | Si un consumidor está caído, el mensaje espera en el broker |
| **Absorber picos** | Los consumidores procesan a su ritmo aunque lleguen muchos mensajes de golpe |

A cambio, hay que asumir la **consistencia eventual** (los sistemas se ponen al día con un pequeño retraso), mensajes duplicados o desordenados según el caso, y una pieza más que operar y vigilar.

## Dos tipos de canal

El libro *Enterprise Integration Patterns* (Gregor Hohpe y Bobby Woolf, 2003) dio nombre a los patrones de mensajería. Los dos canales básicos:

| Canal | Cada mensaje lo recibe | Para qué |
|---|---|---|
| **Punto a punto** (cola) | **Un** consumidor, aunque haya varios escuchando | Repartir trabajo: generar facturas entre varios procesos |
| **Publicación-suscripción** | **Todos** los suscriptores | Difundir eventos: facturación, envíos y correo se enteran de cada pedido |

## Kafka y RabbitMQ

| | RabbitMQ | Apache Kafka |
|---|---|---|
| Modelo | Broker de colas (AMQP): el mensaje se entrega y se borra cuando se confirma | **Registro** de eventos: se guardan durante un periodo de retención, se consuman o no |
| Releer mensajes antiguos | No es su modelo habitual | Sí: cada consumidor elige desde dónde leer |
| Enrutado | Muy flexible (intercambios, claves de enrutado) | Por tema y partición |
| Encaja en | Colas de trabajo, enrutado complejo, peticiones con respuesta | Flujos de eventos de alto volumen, varios consumidores independientes, reprocesar historia |

Kafka combina los dos canales con los **grupos de consumidores** (lección 3): dentro de un grupo, cada mensaje se reparte como en una cola; entre grupos, cada uno recibe todo, como en publicación-suscripción.

## Puntos clave

- La mensajería asíncrona desacopla productores y consumidores, tolera caídas y absorbe picos.
- El precio: consistencia eventual, posibles duplicados y una pieza más que operar.
- Punto a punto reparte trabajo; publicación-suscripción difunde eventos.
- RabbitMQ es un broker de colas; Kafka, un registro de eventos que se conservan y se pueden releer.
- Kafka hace de cola dentro de un grupo y de publicación-suscripción entre grupos.

## Referencias

- Gregor Hohpe y Bobby Woolf, [Enterprise Integration Patterns: messaging](https://www.enterpriseintegrationpatterns.com/patterns/messaging/).
- Apache Kafka, [Introduction](https://kafka.apache.org/41/getting-started/introduction/).
- RabbitMQ, [AMQP 0-9-1 model explained](https://www.rabbitmq.com/tutorials/amqp-concepts).
