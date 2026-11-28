# Datos y transacciones

## Objetivos de aprendizaje

- **4.1** Definir repositorios con Spring Data JPA y consultas derivadas.
- **4.2** Delimitar transacciones con `@Transactional`.
- **4.3** Explicar por qué la autoinvocación salta el proxy.

## Repositorios

Con **Spring Data JPA** basta declarar una interfaz; la implementación se genera al arrancar:

```java
public interface ProductoRepository extends JpaRepository<Producto, Long> {
    List<Producto> findByPrecioLessThanOrderByPrecioAsc(BigDecimal precio);
}
```

`JpaRepository` aporta `save`, `findById`, `findAll`, `deleteById`, `count`… y el nombre del método **se traduce a la consulta**: «buscar por precio menor que, ordenado por precio ascendente». En la prueba, con productos de 35, 20 y 2 €, `findByPrecioLessThanOrderByPrecioAsc(30)` devolvió `[boli, libro]`. Para consultas más complejas, `@Query` con JPQL o SQL. Si el nombre del método se vuelve ilegible, es la señal para pasar a `@Query`.

La entidad JPA necesita un constructor sin argumentos (puede ser `protected`) y un `@Id`; por eso es una clase normal y no un record.

## Transacciones

```java
@Transactional
public void altaDoble(String a, String b) {
    repositorio.save(new Producto(a, BigDecimal.ONE));
    if (b.isBlank()) throw new IllegalArgumentException("Nombre vacío");
    repositorio.save(new Producto(b, BigDecimal.ONE));
}
```

`@Transactional` abre una transacción al entrar al método y la confirma al salir; si sale con una excepción **no comprobada** (`RuntimeException`), la **deshace**. En la prueba, `altaDoble("ok", " ")` lanzó la excepción y en la tabla quedaron **0 filas**: el primer `save` se deshizo.

Por defecto, las excepciones **comprobadas** (`Exception` que no es `RuntimeException`) **no** deshacen la transacción; si lo necesitas, usa `@Transactional(rollbackFor = …)`. Las transacciones van en la capa de servicio, que es la que sabe qué operaciones forman una unidad.

## La trampa del proxy

Spring aplica `@Transactional` con un **proxy**: el bean que se inyecta no es tu clase, sino una subclase generada que abre la transacción y luego llama a tu método. En la prueba, `catalogo.getClass()` era:

```text
tienda.Catalogo$$SpringCGLIB$$0
```

El proxy solo intercepta las llamadas **que llegan desde fuera**. Si un método del propio bean llama a otro, la llamada va directa al objeto y **no hay transacción**:

```java
public void altaDobleDesdeDentro(String a, String b) {
    altaDoble(a, b);     // this.altaDoble: no pasa por el proxy
}
```

Con la misma entrada, `altaDobleDesdeDentro("ok", " ")` dejó **1 fila**: el primer producto se guardó y nada lo deshizo. La documentación de Spring lo advierte: en el modo proxy, la autoinvocación no produce una transacción aunque el método invocado lleve `@Transactional`, y el código puede parecer que funciona hasta que se prueba un fallo.

```mermaid
sequenceDiagram
    participant CTL as Controlador
    participant PRX as Proxy CGLIB
    participant CAT as Catalogo
    CTL->>PRX: altaDoble("ok", " ")
    Note over PRX: abre la transacción
    PRX->>CAT: altaDoble(...)
    CAT--xPRX: excepción
    Note over PRX: rollback: 0 filas
    CTL->>PRX: altaDobleDesdeDentro("ok", " ")
    PRX->>CAT: altaDobleDesdeDentro(...)
    Note over PRX: sin @Transactional: no abre transacción
    CAT->>CAT: this.altaDoble(...): no pasa por el proxy
    Note over CAT: excepción tras guardar el primero: queda 1 fila
```

```nodos
CTL:
  titulo: Quien llama
  texto: Recibe inyectado el proxy, no la clase Catalogo.
PRX:
  concepto: proxy-spring
CAT:
  concepto: autoinvocacion
```

Soluciones: anotar el método que se llama desde fuera, o mover el método transaccional a otro bean. Lo mismo vale para `@Async`, `@Cacheable` o la seguridad por métodos.

## Puntos clave

- Spring Data JPA genera repositorios a partir de interfaces; los nombres de método se traducen a consultas.
- `@Transactional` deshace la transacción ante una `RuntimeException`; las comprobadas no la deshacen por defecto.
- Las transacciones se delimitan en la capa de servicio.
- `@Transactional` funciona con un proxy: la autoinvocación lo salta y no hay transacción.
- Prueba los caminos de fallo: ahí es donde se ve si la transacción existe.

## Referencias

- Spring Data JPA, [Query methods](https://docs.spring.io/spring-data/jpa/reference/jpa/query-methods.html).
- Spring Framework, [Using @Transactional](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html).
- Spring Framework, [Rolling back a declarative transaction](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html).
