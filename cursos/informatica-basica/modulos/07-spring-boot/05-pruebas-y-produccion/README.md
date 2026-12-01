# Pruebas y producción

## Objetivos de aprendizaje

- **5.1** Elegir entre pruebas por capa y pruebas con todo el contexto.
- **5.2** Probar controladores con `MockMvcTester` y `@MockitoBean`.
- **5.3** Exponer solo los endpoints de Actuator necesarios.

## Pruebas por capa

Levantar toda la aplicación para cada prueba es lento. Spring Boot ofrece **pruebas por capa** (*test slices*) que arrancan solo lo necesario:

| Anotación | Qué arranca | Para probar |
|---|---|---|
| `@WebMvcTest(ProductoController.class)` | Spring MVC y ese controlador | Rutas, validación, códigos y JSON |
| `@DataJpaTest` | JPA, los repositorios y una base de datos de prueba; cada prueba se deshace al terminar | Consultas y mapeos |
| `@SpringBootTest` | Toda la aplicación | Integración: configuración, transacciones, flujos completos |

En Spring Boot 4 estas anotaciones están en los módulos de prueba de cada tecnología, por ejemplo `org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest` y `org.springframework.boot.data.jpa.test.autoconfigure.DataJpaTest`. Con la aplicación del tema, las 8 pruebas (3 de controlador, 1 de repositorio y 4 de integración) pasaron.

## Probar un controlador

```java
@WebMvcTest(ProductoController.class)
class ProductoControllerTest {
    @Autowired MockMvcTester mvc;
    @MockitoBean Catalogo catalogo;

    @Test
    void productoInexistenteDa404() {
        given(catalogo.buscar(99)).willThrow(new ProductoNoEncontrado(99));
        assertThat(mvc.get().uri("/productos/99")).hasStatus(HttpStatus.NOT_FOUND);
    }
}
```

- `@MockitoBean` sustituye el servicio por un doble de Mockito en el contexto de la prueba, así que solo se prueba la capa web.
- **`MockMvcTester`** lanza peticiones sin servidor real y ofrece aserciones de AssertJ, como `.bodyJson().extractingPath("$.nombre")`.

La prueba de integración con `@SpringBootTest` es la que detectó la trampa de la autoinvocación de la lección anterior: con dobles, nunca se habría visto.

## Actuator

**Actuator** añade endpoints de operación. Por web, Spring Boot solo expone `health` por defecto, y conviene ampliar con cuidado:

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,info
```

```text
GET /actuator/health  →  {"groups":["liveness","readiness"],"status":"UP"}
GET /actuator/env     →  404 (no expuesto)
```

Los grupos `liveness` y `readiness` encajan con las sondas de Kubernetes (`/actuator/health/liveness` y `/actuator/health/readiness`). Endpoints como `env`, `heapdump` o `configprops` revelan configuración y memoria: si se exponen, que sea solo en una red interna y con autenticación.

## Puntos clave

- `@WebMvcTest` y `@DataJpaTest` prueban una capa rápido; `@SpringBootTest`, la integración.
- En Spring Boot 4, las anotaciones de prueba viven en el módulo de cada tecnología.
- `@MockitoBean` sustituye beans en la prueba; `MockMvcTester` prueba controladores sin servidor.
- Los dobles no detectan problemas de proxies ni de transacciones: hace falta alguna prueba de integración.
- Expón solo los endpoints de Actuator necesarios; `health` tiene grupos para las sondas de Kubernetes.

## Referencias

- Spring Boot, [Testing Spring Boot applications](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html).
- Spring Framework, [MockMvc AssertJ integration](https://docs.spring.io/spring-framework/reference/testing/mockmvc/assertj.html).
- Spring Boot, [Actuator endpoints](https://docs.spring.io/spring-boot/reference/actuator/endpoints.html).
