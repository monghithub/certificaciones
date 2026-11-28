# Familias NoSQL

## Objetivos de aprendizaje

- **1.1** Distinguir las cuatro familias NoSQL principales.
- **1.2** Decidir cuándo una base NoSQL encaja mejor que una relacional.
- **1.3** Explicar la persistencia políglota.

Los ejemplos del tema se han ejecutado con **MongoDB 9.0.8** (con 200 000 pedidos generados) y **Redis 8.10.3**, desde Python con pymongo 4.20 y redis-py 8.1.

## Cuatro familias

| Familia | Modelo | Ejemplos | Encaja con |
|---|---|---|---|
| **Documentos** | Documentos anidados (tipo JSON) con campos consultables | MongoDB, Couchbase | Entidades que se leen enteras: un pedido con sus líneas, un perfil, un catálogo con atributos variables |
| **Clave-valor** | Una clave y un valor (o una estructura) | Redis, Valkey, DynamoDB | Cachés, sesiones, contadores, colas, rankings |
| **Columna ancha** | Filas con muchas columnas, repartidas por una clave de partición | Cassandra, ScyllaDB | Escrituras masivas y series temporales con accesos conocidos |
| **Grafos** | Nodos y relaciones con propiedades | Neo4j | Relaciones profundas: redes sociales, recomendaciones, detección de fraude |

«NoSQL» describe lo que **no** son (relacionales) más que lo que son. Cada familia resuelve un problema distinto, y comparten poco más.

## ¿Relacional o NoSQL?

La pregunta correcta no es «cuál es mejor», sino **qué accesos** tendrá la aplicación:

- **Relacional** (PostgreSQL) es la opción por defecto: consultas que no conoces de antemano, joins, transacciones entre muchas tablas, integridad con claves foráneas. Además, PostgreSQL guarda y consulta JSON (`jsonb`) con índices.
- **Documentos** cuando los datos son **jerárquicos** y se leen juntos, el esquema varía entre registros y quieres repartir los datos entre servidores (*sharding*).
- **Clave-valor** cuando necesitas **latencia de microsegundos** sobre accesos por clave, o estructuras como contadores atómicos o conjuntos ordenados.
- **Columna ancha** con volúmenes enormes de escritura y consultas **conocidas de antemano** (se diseña una tabla por consulta).
- **Grafos** cuando las preguntas son sobre **caminos**: «amigos de amigos que compraron esto».

Un error común es elegir NoSQL «porque escala» para un sistema que cabe holgadamente en un PostgreSQL, y perder joins y transacciones a cambio de nada.

## Persistencia políglota

Un mismo sistema puede usar varias: PostgreSQL para pedidos y facturación, Redis para sesiones y caché, un motor de búsqueda para el catálogo. Es la **persistencia políglota**. Cada base añadida es una pieza más que operar, vigilar, copiar y mantener sincronizada: que cada una se justifique.

## Puntos clave

- Documentos, clave-valor, columna ancha y grafos resuelven problemas distintos.
- Elige por los patrones de acceso; la relacional es la opción por defecto.
- NoSQL suele ganar en escala horizontal o en un modelo concreto, y pierde joins o transacciones generales.
- Persistencia políglota: cada base, con su motivo, porque cada una cuesta operarla.

## Referencias

- Martin Fowler, [Polyglot Persistence](https://martinfowler.com/bliki/PolyglotPersistence.html).
- MongoDB, [Documents](https://www.mongodb.com/docs/manual/core/document/).
- Redis, [Data types](https://redis.io/docs/latest/develop/data-types/).
- Apache Cassandra, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html).
- Neo4j, [What is a graph database](https://neo4j.com/docs/getting-started/graph-database/).
