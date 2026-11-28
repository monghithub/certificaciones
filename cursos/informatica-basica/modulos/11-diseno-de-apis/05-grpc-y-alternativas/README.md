# gRPC y alternativas

## Objetivos de aprendizaje

- **5.1** Describir gRPC: contrato con Protocol Buffers, HTTP/2 y tipos de llamada.
- **5.2** Evolucionar un esquema de Protocol Buffers sin romper a los clientes.
- **5.3** Situar GraphQL y los webhooks frente a REST y gRPC.
- **5.4** Elegir el estilo de API según quién la consume.

El ejemplo de gRPC se ha ejecutado con grpcio 1.85 en Python: un servidor y un cliente en el mismo proceso. Python se usa aquí porque el ejemplo es más corto; en Java, el plugin de `protoc` genera el código equivalente.

## gRPC

**gRPC** es un marco de llamadas a procedimiento remoto. En lugar de recursos y métodos HTTP, se definen **servicios con métodos**, y el contrato se escribe en un fichero `.proto` de **Protocol Buffers**:

```protobuf
syntax = "proto3";

package tienda;

service Catalogo {
  rpc ObtenerProducto (PeticionProducto) returns (Producto);
  rpc VigilarPrecios (PeticionProducto) returns (stream Producto);
}

message PeticionProducto {
  int64 id = 1;
}

message Producto {
  int64 id = 1;
  string nombre = 2;
  int64 precio_centimos = 3;
}
```

`protoc` genera el código del cliente y del servidor en cada lenguaje. El cliente llama a `ObtenerProducto` como a una función local. La ejecución:

```text
unaria: Bicicleta 30000
bytes en protobuf: 17 | en JSON: 53
stream: 30000
stream: 29000
stream: 27500
error: NOT_FOUND | No existe el producto 9
```

| Rasgo | Qué aporta |
|---|---|
| **Protocol Buffers** | Formato binario compacto: el mismo producto ocupó 17 bytes, frente a 53 en JSON |
| **HTTP/2** | Muchas llamadas multiplexadas en una conexión |
| **Streaming** | Llamadas unarias, streaming del servidor (como `VigilarPrecios`), del cliente o en los dos sentidos |
| **Códigos de estado propios** | `NOT_FOUND`, `DEADLINE_EXCEEDED`, `UNAVAILABLE`… |
| **Plazos** (*deadlines*) | El cliente fija cuánto está dispuesto a esperar y el plazo viaja con la llamada |

El precio: no se puede probar con curl, los navegadores no hablan gRPC directamente (hace falta gRPC-Web y un proxy) y el binario no se lee a simple vista.

## Evolucionar un .proto

En el formato binario, los campos no se identifican por su nombre sino por su **número** (`= 1`, `= 2`). De ahí salen las reglas para no romper a nadie:

| Cambio | ¿Seguro? |
|---|---|
| Añadir un campo con un número nuevo | Sí: los clientes antiguos lo ignoran |
| Renombrar un campo manteniendo el número | En binario sí; en la representación JSON, no |
| Quitar un campo | Sí, si su número se marca como `reserved` |
| Reutilizar el número de un campo borrado | No: los clientes antiguos leerían el valor nuevo con el significado viejo |
| Cambiar el tipo de un campo | En general, no |

```protobuf
message Producto {
  reserved 3;                    // fue precio_centimos: no reutilizar
  int64 id = 1;
  string nombre = 2;
  int64 precio_con_iva = 4;
}
```

## Otras alternativas

**GraphQL.** Un único punto de entrada y un esquema tipado. El cliente pide **exactamente los campos** que necesita, de varios tipos relacionados, en una consulta:

```graphql
query {
  producto(id: 8) {
    nombre
    precio
    resenas(ultimas: 3) { nota texto }
  }
}
```

Encaja con muchos clientes distintos (web, móvil) que necesitan formas diferentes de los mismos datos. A cambio, todo va por POST a un mismo punto, así que la caché HTTP no ayuda; hay que limitar la complejidad de las consultas, y es fácil provocar el problema de N+1 consultas en el servidor.

**Webhooks.** La API llama al cliente cuando ocurre algo (`pedido.pagado`), en lugar de que el cliente pregunte una y otra vez. El receptor debe verificar la firma de cada llamada y ser idempotente, porque las entregas se reintentan. La especificación abierta **Standard Webhooks** propone firmas HMAC sobre el identificador, la marca de tiempo y el cuerpo, y un identificador por evento que se mantiene en los reintentos.

```mermaid
flowchart TB
    Q{"<b>¿Quién consume<br/>la API?</b>"}
    PUB["<b>REST con OpenAPI</b><br/>terceros, navegadores"]
    INT["<b>gRPC</b><br/>servicios internos"]
    VAR["<b>GraphQL</b><br/>muchos clientes con<br/>necesidades distintas"]
    EV["<b>Webhooks o eventos</b><br/>avisar de cambios"]
    Q -->|"cualquiera"| PUB
    Q -->|"tus servicios"| INT
    Q -->|"tus frontends"| VAR
    Q -->|"quien quiere enterarse"| EV
    class Q decision
    class PUB idea
    class INT,VAR componente
    class EV accion
    class PUB foco
```

```nodos
Q:
  titulo: El consumidor manda
  texto: La misma organización suele combinar estilos, por ejemplo REST hacia fuera, gRPC entre servicios y eventos para lo asíncrono.
PUB:
  concepto: rest
INT:
  concepto: grpc
VAR:
  titulo: GraphQL
  texto: El cliente elige los campos. Útil con muchos frontends; la caché HTTP y el control del coste de las consultas son más difíciles.
EV:
  titulo: Webhooks y eventos
  texto: Avisar en lugar de que pregunten. El receptor verifica la firma y tolera duplicados.
```

## Elegir

| Criterio | REST | gRPC | GraphQL |
|---|---|---|---|
| Consumidores externos y navegadores | Muy bien | Con gRPC-Web y un proxy | Bien |
| Rendimiento y tamaño de los mensajes | Bueno | Muy bueno (binario, HTTP/2) | Bueno |
| Streaming | Limitado (SSE, WebSocket) | Nativo, en los dos sentidos | Suscripciones |
| Caché HTTP | Nativa | No | Difícil |
| Herramientas para probar | curl, navegador | grpcurl, clientes generados | Consolas de GraphQL |
| Contrato | OpenAPI | `.proto`, obligatorio | Esquema, obligatorio |

## Puntos clave

- gRPC define servicios en un `.proto`, genera el código y viaja en binario sobre HTTP/2.
- Admite llamadas unarias y streaming en cualquier sentido, con códigos y plazos propios.
- En protobuf los campos se identifican por su número: no lo reutilices, márcalo como `reserved`.
- GraphQL deja al cliente elegir los campos; a cambio, la caché y el coste de las consultas son más difíciles.
- Los webhooks avisan de cambios; el receptor verifica la firma y es idempotente.
- REST hacia fuera, gRPC entre servicios internos y eventos para lo asíncrono es una combinación habitual.

## Referencias

- gRPC, [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) y [Core concepts](https://grpc.io/docs/what-is-grpc/core-concepts/).
- Protocol Buffers, [Language Guide (proto 3)](https://protobuf.dev/programming-guides/proto3/).
- GraphQL, [Learn](https://graphql.org/learn/).
- [Standard Webhooks](https://www.standardwebhooks.com/), especificación abierta de firmas, identificadores y reintentos de webhooks.
