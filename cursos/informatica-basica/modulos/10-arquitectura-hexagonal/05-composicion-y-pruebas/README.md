# Composición y pruebas

## Objetivos de aprendizaje

- **5.1** Conectar adaptadores y casos de uso en una única raíz de composición.
- **5.2** Probar el dominio y los casos de uso sin infraestructura, con dobles de los puertos.
- **5.3** Elegir el tipo de doble de prueba adecuado (stub, spy, mock o fake).
- **5.4** Probar los adaptadores con su tecnología real y repartir las pruebas por capas.

## Una sola raíz de composición

Alguien tiene que crear el `ServicioReservas` y pasarle un `Salas`, un `GeneradorDeIds` y unas `Notificaciones`. Ese sitio es la **raíz de composición**: el **único** lugar del programa que conoce a la vez la aplicación y los adaptadores concretos.

Sin framework, es un `main`:

```java
SalasEnMemoria salas = new SalasEnMemoria();
ReservarSala reservar = new ServicioReservas(
        salas,
        () -> new ReservaId(UUID.randomUUID()),
        reserva -> System.out.println("Confirmada: " + reserva.sala()));
```

Con Spring Boot, es una clase de configuración con métodos `@Bean` en el paquete `arranque`:

```java
@Configuration
class Configuracion {

    @Bean
    GeneradorDeIds generadorDeIds() {
        return () -> new ReservaId(UUID.randomUUID());
    }

    @Bean
    ReservarSala reservarSala(Salas salas, GeneradorDeIds ids, Notificaciones notificaciones) {
        return new ServicioReservas(salas, ids, notificaciones);
    }
}
```

Así **`ServicioReservas` no lleva ninguna anotación de Spring**: es una clase Java normal que recibe sus dependencias por el constructor. Spring encuentra el adaptador `SalasJpa` (anotado con `@Component`) y lo pasa como `Salas`. Si en desarrollo quieres otro adaptador, cambias solo la configuración.

Anotar los casos de uso con `@Service` es una alternativa práctica y muy extendida, a cambio de que la aplicación dependa de Spring. Es una decisión de equipo; lo importante es que el dominio siga sin anotaciones.

## Probar por dentro sin infraestructura

La recompensa del patrón es que el dominio y los casos de uso **se prueban sin servidor web ni base de datos**, en milisegundos:

```java
class ServicioReservasTest {
    static final ReservaId ID = new ReservaId(UUID.fromString("00000000-0000-0000-0000-000000000001"));
    static final LocalDateTime NUEVE = LocalDateTime.of(2026, 12, 1, 9, 0);

    SalasEnMemoria salas = new SalasEnMemoria();          // fake: implementación real, en memoria
    List<Reserva> notificadas = new ArrayList<>();        // spy: registra las llamadas
    ReservarSala reservar = new ServicioReservas(salas, () -> ID, notificadas::add);

    @BeforeEach
    void sala() {
        salas.guardar(new Sala("Atlas", 8, List.of()));
    }

    @Test
    void reservaGuardaYNotifica() {
        var franja = new FranjaHoraria(NUEVE, NUEVE.plusHours(1));

        ReservaId id = reservar.reservar(new Solicitud("Atlas", franja, "ana", 5));

        assertThat(id).isEqualTo(ID);
        assertThat(salas.buscar("Atlas").orElseThrow().reservas()).hasSize(1);
        assertThat(notificadas).extracting(Reserva::usuario).containsExactly("ana");
    }

    @Test
    void noNotificaSiSeRechaza() {
        var franja = new FranjaHoraria(NUEVE, NUEVE.plusHours(1));

        assertThatThrownBy(() -> reservar.reservar(new Solicitud("Atlas", franja, "ana", 9)))
                .isInstanceOf(ReservaRechazada.class);
        assertThat(notificadas).isEmpty();
    }
}
```

El identificador fijo (`() -> ID`) hace que el resultado sea exacto y repetible. No hace falta ninguna biblioteca de *mocks*: los puertos son interfaces pequeñas y una lambda o una clase en memoria bastan.

## Tipos de dobles de prueba

Martin Fowler, siguiendo a Gerard Meszaros, distingue varios **dobles de prueba**:

| Tipo | Qué hace | Ejemplo en reservas |
|---|---|---|
| *Dummy* | Se pasa pero no se usa | Unas `Notificaciones` vacías en una prueba que no las mira |
| *Stub* | Devuelve respuestas preparadas | `() -> ID` como generador de identificadores |
| *Spy* | Un *stub* que además registra cómo se le llamó | `notificadas::add`, para comprobar qué se notificó |
| *Mock* | Se programa con las llamadas que espera y falla si no ocurren | Un mock de Mockito con `verify(...)` |
| *Fake* | Una implementación que funciona, pero con un atajo no apto para producción | `SalasEnMemoria` |

En hexagonal, los *fakes* de los puertos de salida son especialmente útiles: el mismo `SalasEnMemoria` sirve para muchas pruebas y para arrancar la aplicación en local sin base de datos.

## Probar los adaptadores con su tecnología

Los adaptadores sí se prueban **contra la tecnología real** o una equivalente:

- **Adaptador de persistencia:** contra una base de datos real (por ejemplo, en un contenedor) para comprobar el mapeo, las consultas y las restricciones.
- **Adaptador REST:** con el contexto web de Spring y el puerto sustituido por un doble, para comprobar rutas, JSON y códigos de error.
- **Prueba de extremo a extremo:** unas pocas que levanten la aplicación completa (`@SpringBootTest`) y recorran el camino entero. Para la lección anterior se usó una así: la primera reserva devuelve 201 y la repetida, 409.

```mermaid
flowchart TB
    E2E["<b>Extremo a extremo</b><br/>pocas, lentas"]
    ADP["<b>Adaptadores</b><br/>con su tecnología real"]
    NUC["<b>Dominio y casos de uso</b><br/>muchas, rápidas, sin infraestructura"]
    E2E --- ADP --- NUC
    class E2E accion
    class ADP componente
    class NUC idea
    class NUC foco
```

```nodos
E2E:
  titulo: Pruebas de extremo a extremo
  texto: Arrancan la aplicación completa. Dan confianza en que todo está conectado, pero son lentas y frágiles; bastan unas pocas.
  enlaces:
    - {texto: "Testing Spring Boot applications", url: "https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html"}
ADP:
  concepto: adaptador
  texto: Cada adaptador se prueba contra su tecnología (base de datos, HTTP) para comprobar la traducción.
NUC:
  concepto: doble-de-prueba
  texto: El grueso de las pruebas, con dobles de los puertos. Cubren las reglas de negocio sin esperar a la infraestructura.
```

Es la idea de la pirámide de pruebas aplicada al hexágono: muchas pruebas rápidas dentro, menos en los bordes y muy pocas de extremo a extremo.

## Puntos clave

- La raíz de composición es el único lugar que conecta casos de uso con adaptadores concretos.
- En Spring Boot puede ser una clase `@Configuration` con métodos `@Bean`; así los casos de uso no necesitan anotaciones.
- El dominio y los casos de uso se prueban sin infraestructura, con dobles de los puertos.
- Los dobles son *dummy*, *stub*, *spy*, *mock* y *fake*; con puertos pequeños, a menudo basta una lambda o un *fake* en memoria.
- Fijar el reloj y los identificadores hace que las pruebas sean exactas y repetibles.
- Los adaptadores se prueban con su tecnología real; unas pocas pruebas recorren la aplicación completa.

## Referencias

- Martin Fowler, [Test Double](https://martinfowler.com/bliki/TestDouble.html) y [Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html).
- Ham Vocke, [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html).
- Spring Framework, [Using the @Bean annotation](https://docs.spring.io/spring-framework/reference/core/beans/java/bean-annotation.html).
- Spring Boot, [Testing Spring Boot applications](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html).
- [JUnit 5 User Guide](https://junit.org/junit5/docs/current/user-guide/).

## Errores comunes

### Crear adaptadores dentro de los casos de uso

`new SalasJpa(...)` dentro de `ServicioReservas` vuelve a atar la aplicación a la infraestructura y hace imposible sustituirla en las pruebas. Los adaptadores se crean solo en la raíz de composición.

### Probar los casos de uso con `@SpringBootTest`

Arrancar todo Spring para probar una regla de negocio es lento y mezcla fallos de configuración con fallos de lógica. Las pruebas de dentro del hexágono no necesitan Spring.

### Mockear todo

Programar un *mock* para cada llamada (`when(salas.buscar(...)).thenReturn(...)` y `verify(...)` de cada paso) acopla la prueba a la implementación: cualquier refactorización la rompe. Prefiere *fakes* y comprobar el resultado (el estado final) en lugar de cada llamada intermedia.

### No probar los adaptadores

Que el dominio esté probado no garantiza que el mapeo a JPA sea correcto o que el JSON tenga el formato esperado. Cada adaptador necesita sus pruebas de integración.

### Leer configuración fuera de la raíz de composición

`@Value("${aforo.maximo}")` en un caso de uso hace que dependa de Spring y de la configuración. Lee los valores en la raíz de composición y pásalos por el constructor.
