# Fronteras y adaptadores

## Objetivos de aprendizaje

- **3.1** Escribir un controlador que solo convierte la entrada y delega en el caso de uso.
- **3.2** Escribir un presentador que prepara un *view model*, y explicar el patrón *Humble Object*.
- **3.3** Implementar los gateways en el círculo de adaptadores y decidir qué datos cruzan una frontera.
- **3.4** Elegir entre una frontera completa y una frontera parcial.
- **3.5** Decidir entre entregar el resultado por un presentador o devolverlo desde el caso de uso.

> **Las piezas del círculo de adaptadores**
>
> | Pieza | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [Controlador](#el-controlador) | La entrada llega en el formato de un framework | Convierte a un modelo de petición y delega |
> | [Presentador y *view model*](#el-presentador-y-el-view-model) | La salida necesita formato y el formato no es negocio | Convierte la respuesta en datos listos para mostrar |
> | [*Humble Object*](#humble-object) | Lo que toca la pantalla o la base de datos es difícil de probar | Deja esa parte mínima y la lógica en otra clase |
> | [Gateway implementado](#gateways-y-base-de-datos) | El caso de uso necesita datos sin saber SQL | Implementa la interfaz del caso de uso con la tecnología |
> | [Frontera parcial](#fronteras-parciales) | Una frontera completa cuesta demasiado hoy | Prepara la separación sin pagarla entera |

## Qué es una frontera

Una **frontera** separa partes del software que cambian por motivos distintos. Cada línea entre dos círculos es una frontera, y las dependencias de código que la cruzan van hacia dentro. Cruzarla supone siempre lo mismo: **llamar a una interfaz del lado interior y pasar datos simples**.

Martin insiste en que la frontera es una cuestión de **código fuente**, no de despliegue. Una frontera puede vivir dentro de un único JAR (un monolito), entre JAR distintos del mismo proceso, entre procesos locales o entre servicios por red. Lo que cambia es el coste de cada llamada; la regla de dependencias es la misma.

El tema «Arquitectura hexagonal» ya explica cómo escribir adaptadores de entrada y de salida. Esta lección se centra en lo que Clean Architecture añade: el **camino de vuelta** (presentador y *view model*), el patrón *Humble Object* que lo justifica y las fronteras parciales.

## El controlador

El controlador recibe la petición en el formato del framework, la convierte en un modelo de petición y llama a la frontera de entrada. Es del ejemplo del tema, probado con Spring Boot 4.2:

```java
@RestController
class PrestamoController {

    record CuerpoPrestamo(long socioId, String isbn) {}

    private final PrestarLibro prestarLibro;

    PrestamoController(PrestarLibro prestarLibro) {
        this.prestarLibro = prestarLibro;
    }

    @PostMapping("/prestamos")
    ResponseEntity<VistaPrestamo> prestar(@RequestBody CuerpoPrestamo cuerpo) {
        var presentador = new PresentadorPrestamoWeb();
        prestarLibro.ejecutar(new PeticionPrestamo(cuerpo.socioId(), cuerpo.isbn()), presentador);
        return ResponseEntity.status(presentador.estado()).body(presentador.vista());
    }
}
```

`CuerpoPrestamo` es el contrato JSON de la API y puede cambiar sin tocar `PeticionPrestamo`. El controlador no tiene ni un `if`: crea un presentador para esta petición, delega y devuelve lo que el presentador ha preparado.

## El presentador y el *view model*

El presentador implementa la frontera de salida. Recibe el modelo de respuesta y lo convierte en un ***view model***: una estructura en la que **todo está ya decidido**, con los textos escritos y las fechas formateadas.

```java
// View model: todo en texto, listo para mostrar; la vista no decide nada
public record VistaPrestamo(String mensaje, String devolverAntesDe) {}

public final class PresentadorPrestamoWeb implements PresentadorPrestamo {

    private static final DateTimeFormatter FECHA = DateTimeFormatter.ofPattern("dd/MM/yyyy");

    private int estado;
    private VistaPrestamo vista;

    @Override
    public void concedido(RespuestaPrestamo r) {
        estado = 201;
        vista = new VistaPrestamo(r.nombreSocio() + " se lleva " + r.isbn(), r.vence().format(FECHA));
    }

    @Override
    public void rechazado(Motivo motivo) {
        estado = motivo == Motivo.SOCIO_DESCONOCIDO ? 404 : 409;
        String mensaje = switch (motivo) {
            case SOCIO_DESCONOCIDO -> "No existe ese socio";
            case MULTA_PENDIENTE -> "Tiene una multa pendiente de pago";
            case LIMITE_DE_PRESTAMOS -> "Ha alcanzado el límite de préstamos";
            case EJEMPLAR_NO_DISPONIBLE -> "No quedan ejemplares disponibles";
        };
        vista = new VistaPrestamo(mensaje, null);
    }

    public int estado() {
        return estado;
    }

    public VistaPrestamo vista() {
        return vista;
    }
}
```

El presentador decide el formato de la fecha, los mensajes y el código HTTP. Todo eso **se prueba sin servidor**, como cualquier clase:

```java
@Test
void formateaLaFechaYDevuelve201() {
    presentador.concedido(new RespuestaPrestamo("Ana", "9780000000017", LocalDate.of(2026, 12, 22)));

    assertThat(presentador.estado()).isEqualTo(201);
    assertThat(presentador.vista()).isEqualTo(new VistaPrestamo("Ana se lleva 9780000000017", "22/12/2026"));
}
```

La petición real a la aplicación arrancada devuelve exactamente ese *view model* convertido a JSON:

```text
201 {"mensaje":"Ana se lleva 9780000000017","devolverAntesDe":"22/12/2026"}
409 {"mensaje":"No quedan ejemplares disponibles","devolverAntesDe":null}
404 {"mensaje":"No existe ese socio","devolverAntesDe":null}
```

Se crea un presentador nuevo en cada petición porque guarda estado (`estado` y `vista`). Si fuera un *bean* único de Spring, dos peticiones simultáneas se pisarían.

## *Humble Object*

¿Por qué separar presentador y vista? Por el patrón ***Humble Object***, que Gerard Meszaros recogió en *xUnit Test Patterns* a partir del *humble dialog* de Michael Feathers. Algunas partes del código son difíciles de probar: pintar una pantalla, escribir en un *socket*, hablar con la base de datos. El patrón las divide en dos:

- un **objeto humilde**, mínimo, que solo hace la parte difícil y no tiene lógica que probar;
- un objeto con **toda la lógica**, que se prueba con facilidad.

```mermaid
flowchart LR
    RES["<b>RespuestaPrestamo</b><br/>datos del caso de uso"]
    PRE["<b>Presentador</b><br/>decide formato, mensajes, estado"]
    VM["<b>VistaPrestamo</b><br/>view model"]
    VISTA["<b>Vista</b><br/>Jackson escribe el JSON"]
    RES --> PRE --> VM --> VISTA
    class RES,VM dato
    class PRE proceso
    class VISTA componente
    class PRE foco
```

```nodos
RES:
  concepto: modelo-de-respuesta
PRE:
  concepto: presentador
  texto: La parte que se prueba. Toda decisión de presentación (formato de fecha, texto del mensaje, código HTTP) está aquí.
VM:
  concepto: view-model
VISTA:
  concepto: humble-object
  titulo: La vista, objeto humilde
  texto: Copia el view model en la salida (aquí, Jackson lo convierte a JSON). No decide nada, así que no necesita pruebas propias; basta una prueba de extremo a extremo.
```

Martin aplica el mismo patrón a la base de datos: el interactor tiene la lógica y se prueba con gateways falsos; la implementación del gateway (el SQL) es el objeto humilde. **En cada frontera suele aparecer un objeto humilde**, y eso es lo que hace que la arquitectura sea fácil de probar.

## Gateways y base de datos

Los gateways se declaran en el círculo de casos de uso (lección 2) y se implementan en el de adaptadores. La implementación sabe SQL; el caso de uso no:

```java
@Repository
class SociosJdbc implements Socios {

    private final JdbcClient jdbc;

    SociosJdbc(JdbcClient jdbc) {
        this.jdbc = jdbc;
    }

    @Override
    public Optional<Socio> buscar(SocioId id) {
        return jdbc.sql("select id, nombre, prestamos_activos, multa_centimos from socio where id = ?")
                .param(id.valor())
                .query((fila, n) -> new Socio(new SocioId(fila.getLong("id")), fila.getString("nombre"),
                        fila.getInt("prestamos_activos"), fila.getInt("multa_centimos")))
                .optional();
    }
}
```

La fila de la base de datos se convierte en una entidad **antes** de cruzar. Un ORM como JPA también vive en este lado: Martin recuerda que un ORM no devuelve objetos con reglas de negocio, sino estructuras de datos cargadas desde la base de datos, y por eso pertenece al círculo de los adaptadores.

### Qué datos cruzan una frontera

| Dato | ¿Puede cruzar hacia dentro? | Alternativa |
|---|---|---|
| `PeticionPrestamo` (record con tipos simples) | Sí | |
| `LocalDate`, `String`, `long` | Sí | |
| El cuerpo JSON o un `HttpServletRequest` | No | Convertirlo en el controlador |
| Una fila (`ResultSet`) o una entidad JPA | No | Convertirla en el gateway |
| Un `Map<String, Object>` genérico | Técnicamente sí, pero sin tipos | Un record con nombre y campos |

## Fronteras parciales

Una frontera completa tiene interfaces a los dos lados, modelos de entrada y salida, y componentes que se compilan y despliegan por separado. Es cara. Cuando se intuye que hará falta pero hoy no compensa, Martin describe tres formas de **frontera parcial**:

| Forma | Qué se hace | Riesgo |
|---|---|---|
| Saltarse el último paso | Se separa todo como si fueran componentes independientes, pero se compilan y despliegan juntos | Con el tiempo, alguien cruza la separación y se degrada |
| Frontera en una dimensión | Una sola interfaz (patrón *Strategy*) que el cliente usa y otro implementa | Nada impide que alguien añada una dependencia de vuelta; solo la disciplina |
| Fachada | Una clase concreta ofrece todos los servicios y reparte las llamadas | Sin inversión: el cliente depende, a través de la fachada, de todo lo de detrás |

La frontera en una dimensión es la más habitual. Por ejemplo, un caso de uso que recuerda los vencimientos depende de una interfaz `Avisos`, sin modelos de vuelta ni componentes aparte:

```java
record Vencimiento(String socio, String isbn) {}

interface Avisos { void vencimientoProximo(Vencimiento v); }

final class RecordarVencimientos {
    private final Avisos avisos;
    RecordarVencimientos(Avisos avisos) { this.avisos = avisos; }
    void ejecutar(List<Vencimiento> proximos) { proximos.forEach(avisos::vencimientoProximo); }
}
```

Con una implementación que escribe en consola, imprime `Aviso a Ana: devuelve 9780000000017`. Mañana puede ser un correo, sin tocar `RecordarVencimientos`.

| Situación | Opción |
|---|---|
| La separación ya se necesita (otro equipo, otra tecnología, otro despliegue) | Frontera completa |
| Se intuye un segundo proveedor, pero hoy solo hay uno | Frontera en una dimensión |
| Se quiere ocultar un subsistema complejo y la inversión no importa | Fachada |
| No hay ninguna señal de que vaya a hacer falta | Ninguna: añadirla después es más barato que mantenerla sin uso |

## Presentador o respuesta devuelta

El presentador como frontera de salida es fiel al artículo, pero en un framework de petición y respuesta como Spring MVC es incómodo: hay que crear un presentador por petición y leerlo después. Muchos equipos usan una variante: **el caso de uso devuelve el modelo de respuesta** y el controlador se lo pasa al presentador.

```java
RespuestaPrestamo prestar(PeticionPrestamo peticion);   // en lugar de void ejecutar(..., presentador)
```

| | Presentador como frontera de salida | El caso de uso devuelve la respuesta |
|---|---|---|
| Regla de dependencias | Se cumple | También se cumple: la respuesta es del círculo de casos de uso |
| Varios resultados (concedido, rechazado) | Un método por resultado | Un tipo con variantes (`sealed interface`) o excepciones |
| Salida asíncrona o en varias fases | Natural: el caso de uso llama cuando quiere | Incómodo |
| Encaje con Spring MVC | Un presentador por petición | Directo |

Las dos respetan la regla. Elige la de salida por presentador si el resultado puede llegar en varios momentos o por varios canales, y la de respuesta devuelta si el caso de uso es una llamada que termina con una respuesta. Lo que no cambia en ninguna de las dos: **el formato lo decide un presentador fuera del caso de uso**.

## Puntos clave

- Una frontera separa lo que cambia por motivos distintos; se cruza llamando a una interfaz del lado interior con datos simples.
- La frontera es de código fuente; puede estar dentro de un JAR, entre JAR, entre procesos o entre servicios.
- El controlador convierte la entrada y delega; el presentador convierte la respuesta en un *view model* con todo decidido.
- *Humble Object*: lo difícil de probar (vista, SQL) queda mínimo; la lógica (presentador, interactor) se prueba sola.
- El presentador guarda estado, así que se crea uno por petición.
- Los gateways se implementan en los adaptadores y convierten filas en entidades antes de cruzar.
- Fronteras parciales: saltarse el último paso, una interfaz *Strategy* o una fachada; solo si hay señales de que hará falta.
- Devolver la respuesta desde el caso de uso también cumple la regla; el formato sigue fuera.

## Referencias

- Robert C. Martin, [*Clean Architecture*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), 2017; capítulos 17 («Boundaries: Drawing Lines»), 18 («Boundary Anatomy»), 23 («Presenters and Humble Objects») y 24 («Partial Boundaries») (consultado el 2026-12-05).
- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html), 2012: apartados «Crossing boundaries» y «What data crosses the boundaries».
- Martin Fowler, [Humble Object](https://martinfowler.com/bliki/HumbleObject.html), 2020 (consultado el 2026-12-05).
- Spring Framework, [JdbcClient](https://docs.spring.io/spring-framework/reference/data-access/jdbc/core.html#jdbc-JdbcClient).

## Errores comunes

### Lógica en el controlador

Comprobar en el controlador si el socio tiene multas, o decidir qué código HTTP corresponde a cada motivo, reparte las reglas entre varios sitios. El controlador convierte y delega; las reglas están dentro y el formato en el presentador.

### Un presentador compartido entre peticiones

El presentador guarda el resultado entre la llamada del caso de uso y la lectura del controlador. Si es un *bean* singleton, las peticiones concurrentes se mezclan. Crea uno por petición o usa un ámbito de petición.

### Un *view model* que todavía obliga a decidir

Si el *view model* lleva un `LocalDate` o un `boolean concedido` y la plantilla decide qué texto mostrar, la vista deja de ser humilde y la lógica vuelve a un sitio difícil de probar. En el *view model* todo va decidido: textos, fechas formateadas, colores o códigos.

### Pasar la fila o la entidad JPA hacia dentro

Que el gateway devuelva un `Map<String, Object>` con las columnas, o la clase `SocioJpa`, hace que el caso de uso conozca el esquema. El gateway convierte la fila en una entidad o en una estructura propia del caso de uso.

### Fronteras completas por si acaso

Interfaces a los dos lados, modelos de entrada y salida y módulos separados para algo que solo tiene una implementación y ninguna señal de cambio. Es caro de mantener. Empieza sin frontera o con una frontera parcial, y complétala cuando aparezca la necesidad.

### Creer que devolver la respuesta viola la regla

Que el caso de uso devuelva un `RespuestaPrestamo` en lugar de llamar a un presentador no crea ninguna dependencia hacia fuera. Es una variante legítima; lo que importa es que el formato siga fuera del caso de uso.
