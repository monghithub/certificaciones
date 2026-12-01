# Datos

## Objetivos de aprendizaje

- **4.1** Aplicar el patrón de base de datos por servicio.
- **4.2** Mantener la consistencia entre servicios sin transacciones distribuidas.
- **4.3** Resolver consultas que necesitan datos de varios servicios.

## Base de datos por servicio

Cada servicio es **dueño** de sus datos: solo él lee y escribe su base de datos; los demás los obtienen por su **API** o por sus **eventos**. Puede ser un esquema propio en el mismo servidor de PostgreSQL; lo que importa es que nadie más lo toque.

```mermaid
flowchart LR
    subgraph SP["<b>Pedidos</b>"]
        AP["<b>API de pedidos</b>"]
        BP[("<b>BD de pedidos</b>")]
    end
    subgraph SI["<b>Inventario</b>"]
        AI["<b>API de inventario</b>"]
        BI[("<b>BD de inventario</b>")]
    end
    AP --> BP
    AI --> BI
    AP -->|"API o eventos"| AI
    AP -.-x|"nunca sus tablas"| BI
    class AP,AI servicio
    class BP,BI dato
    class BI foco
```

```nodos
SP:
  concepto: microservicio
SI:
  concepto: bd-por-servicio
AP:
  titulo: API de pedidos
  texto: Necesita datos del inventario y los obtiene por su API o escuchando sus eventos.
AI:
  titulo: API de inventario
  texto: La única puerta a los datos de inventario. Es donde se aplican sus reglas.
BP:
  titulo: BD de pedidos
  texto: Solo la toca el servicio de pedidos. Puede ser un esquema propio en el mismo PostgreSQL.
BI:
  titulo: BD de inventario
  texto: Si pedidos leyera estas tablas, un cambio de esquema le rompería sin aviso y los servicios ya no se podrían desplegar por separado. Es la vía rápida al monolito distribuido.
  seccion: 14-microservicios/01-que-son-y-cuando#ventajas-y-costes
```

Compartir tablas entre servicios parece cómodo, pero:

- Un cambio de esquema rompe a otros servicios **sin que nadie se entere** hasta producción.
- Los servicios ya no se pueden desplegar ni escalar de forma independiente.
- Las reglas del dueño se pueden saltar escribiendo directamente en sus tablas.

Es la vía más rápida al monolito distribuido.

## Consistencia sin transacciones distribuidas

Sin base de datos común, una operación que afecta a varios servicios (crear el pedido, reservar stock, cobrar) **no cabe en una transacción**. Las transacciones distribuidas (2PC) bloquean recursos y dependen de que todos estén disponibles, así que en microservicios se evitan. En su lugar:

- **Sagas**: una secuencia de transacciones locales, cada una en su servicio, con **acciones compensatorias** si algo falla (cancelar la reserva si el cobro es rechazado).
- **Outbox**: guardar el cambio y el evento en la misma transacción local, y publicarlo después, para no perder eventos.
- **Consumidores idempotentes**, porque los eventos pueden llegar más de una vez.

Las tres técnicas se practican con PostgreSQL y Kafka en el tema de arquitectura dirigida por eventos. El precio es la **consistencia eventual**: durante un momento, el pedido existe y el cobro aún no.

## Consultas entre servicios

«Pedidos de un cliente con el estado de su envío» necesita datos de Pedidos, Clientes y Envíos. Dos patrones:

- **Composición de APIs**: un componente (la pasarela o un servicio) llama a los tres y combina. Sencillo, pero suma latencias y falla si falla cualquiera.
- **Vista de lectura (CQRS)**: un servicio se suscribe a los eventos de los otros y mantiene **su propia copia** de lo que necesita, ya combinada para esa consulta. Rápido y disponible, pero con datos **eventualmente** al día.

Duplicar datos entre servicios es **normal** en esta arquitectura, siempre que haya un único **dueño** y los demás tengan copias derivadas.

## Puntos clave

- Cada servicio es dueño de sus datos; nadie más accede a su base de datos.
- Compartir tablas rompe la independencia y lleva al monolito distribuido.
- Sin transacciones distribuidas: sagas con compensaciones, outbox y consumidores idempotentes.
- Consultas entre servicios: composición de APIs o vistas de lectura alimentadas por eventos.
- Copias de datos sí, pero con un único dueño.

## Referencias

- Chris Richardson, [Database per service](https://microservices.io/patterns/data/database-per-service.html).
- Chris Richardson, [API composition](https://microservices.io/patterns/data/api-composition.html).
- James Lewis y Martin Fowler, [Microservices](https://martinfowler.com/articles/microservices.html).
