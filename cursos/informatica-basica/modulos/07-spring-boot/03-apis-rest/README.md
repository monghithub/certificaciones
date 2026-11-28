# APIs REST

## Objetivos de aprendizaje

- **3.1** Escribir un controlador REST con DTO en forma de record.
- **3.2** Validar los cuerpos de las peticiones.
- **3.3** Devolver errores en formato Problem Details (RFC 9457).

## Controlador

```java
@RestController
@RequestMapping("/productos")
public class ProductoController {
    private final Catalogo catalogo;

    public ProductoController(Catalogo catalogo) { this.catalogo = catalogo; }

    public record NuevoProducto(@NotBlank String nombre, @NotNull @DecimalMin("0.01") BigDecimal precio) {}
    public record ProductoDto(Long id, String nombre, BigDecimal precio) {}

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ProductoDto crear(@Valid @RequestBody NuevoProducto nuevo) { ... }

    @GetMapping("/{id}")
    public ProductoDto buscar(@PathVariable long id) { ... }
}
```

- El controlador **solo traduce HTTP**: recibe, valida y delega en el servicio (`Catalogo`). La lógica de negocio no va aquí.
- Entrada y salida son **DTO** en forma de record, distintos de la entidad JPA: el contrato de la API no cambia si cambia la tabla, y no se exponen campos internos.

Con la aplicación arrancada:

```text
POST /productos {"nombre":"libro","precio":20}  →  201 {"id":1,"nombre":"libro","precio":20}
GET  /productos/1                                →  200 {"id":1,"nombre":"libro","precio":20.00}
```

## Validación

`@Valid` aplica las anotaciones de **Bean Validation** del record (`@NotBlank`, `@DecimalMin`…) antes de entrar al método. Si fallan, Spring responde **400** sin ejecutar el código del controlador.

## Errores con Problem Details

El **RFC 9457** define un formato JSON estándar para los errores de una API, con el tipo de contenido `application/problem+json` y campos como `title`, `status`, `detail` e `instance`. Con `spring.mvc.problemdetails.enabled=true`, Spring MVC lo usa para sus propios errores, y los nuestros se devuelven con `ProblemDetail`:

```java
@ExceptionHandler(ProductoNoEncontrado.class)
public ProblemDetail noEncontrado(ProductoNoEncontrado e) {
    return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, e.getMessage());
}
```

Respuestas reales de la prueba:

```text
400  application/problem+json  {"detail":"Invalid request content.","instance":"/productos","status":400,"title":"Bad Request"}
404  application/problem+json  {"detail":"No existe el producto 99","instance":"/productos/99","status":404,"title":"Not Found"}
```

El servicio lanza una excepción de dominio (`ProductoNoEncontrado`) que no sabe nada de HTTP; el controlador la traduce a 404. Si el manejador debe servir a varios controladores, se lleva a una clase con `@RestControllerAdvice`. Nunca devuelvas la traza de la excepción al cliente: da pistas a un atacante y no ayuda al usuario.

## Puntos clave

- El controlador traduce HTTP y delega; la lógica va en el servicio.
- DTO en forma de record, separados de la entidad.
- `@Valid` rechaza con 400 los cuerpos inválidos antes de ejecutar el método.
- Problem Details (RFC 9457) es el formato estándar de error; Spring lo genera con `ProblemDetail`.
- Las excepciones de dominio se traducen a códigos HTTP en el borde, sin trazas para el cliente.

## Referencias

- Spring Boot, [Servlet web applications](https://docs.spring.io/spring-boot/reference/web/servlet.html).
- Spring Framework, [Error responses](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html).
- IETF, [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457).
- Spring Boot, [Validation](https://docs.spring.io/spring-boot/reference/io/validation.html).
