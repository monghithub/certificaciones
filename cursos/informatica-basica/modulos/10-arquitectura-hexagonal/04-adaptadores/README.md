# Adaptadores

## Objetivos de aprendizaje

- **4.1** Escribir un adaptador de entrada que solo traduce y delega.
- **4.2** Escribir un adaptador de salida que implementa un puerto con una tecnología.
- **4.3** Mantener modelos propios en cada adaptador y convertir en el borde.
- **4.4** Traducir errores del dominio y aislar a los proveedores externos.

Los ejemplos usan Spring Boot y JPA. El código de esta lección se ha compilado y probado con Spring Boot 3.4 y Java 21; las mismas API existen en versiones posteriores.

## Adaptador de entrada: un controlador REST

Un **adaptador de entrada** recibe la petición en su tecnología, la traduce a la solicitud del puerto, llama al puerto y traduce la respuesta. **No contiene reglas de negocio.**

```java
@RestController
@RequestMapping("/reservas")
class ReservaController {
    private final ReservarSala reservarSala;          // el puerto, no la implementación

    ReservaController(ReservarSala reservarSala) {
        this.reservarSala = reservarSala;
    }

    record PeticionReserva(String sala, LocalDateTime inicio, LocalDateTime fin, int asistentes) {}
    record RespuestaReserva(String id) {}

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    RespuestaReserva reservar(@RequestBody PeticionReserva p) {
        var solicitud = new ReservarSala.Solicitud(
                p.sala(), new FranjaHoraria(p.inicio(), p.fin()), "ana", p.asistentes());
        ReservaId id = reservarSala.reservar(solicitud);
        return new RespuestaReserva(id.valor().toString());
    }

    @ExceptionHandler(ReservaRechazada.class)
    ProblemDetail rechazada(ReservaRechazada e) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, e.getMessage());
    }

    @ExceptionHandler(IllegalArgumentException.class)
    ProblemDetail invalida(IllegalArgumentException e) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.BAD_REQUEST, e.getMessage());
    }
}
```

Fíjate en tres cosas:

- **Modelos propios.** `PeticionReserva` y `RespuestaReserva` son el contrato de la API. Pueden cambiar (añadir un campo, renombrarlo para el *frontend*) sin tocar el dominio.
- **Traducción de errores.** `ReservaRechazada` se convierte en un 409 *Conflict* y una franja inválida en un 400, con un cuerpo [*problem details*](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) (RFC 9457). Solo este adaptador sabe de códigos HTTP.
- **El usuario.** En un servicio real, el usuario sale de la autenticación (por ejemplo, el *token*). El adaptador lo traduce a un dato propio (`"ana"`, o un `UsuarioId`) y la autorización («¿puede esta persona reservar?») se decide dentro, en el caso de uso o en el dominio, para que se aplique entre por donde entre la petición.

Otros adaptadores de entrada siguen el mismo esquema: un consumidor de mensajes que lee de una cola, una tarea programada, una línea de comandos o una prueba automática. Todos llaman al mismo puerto.

## Adaptador de salida: persistencia con JPA

El **adaptador de salida** implementa el puerto `Salas`. Tiene sus propias clases JPA, distintas de las del dominio:

```java
@Entity
class SalaJpa {
    @Id
    String nombre;
    int aforo;
    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
    List<ReservaJpa> reservas = new ArrayList<>();

    protected SalaJpa() {}   // JPA exige un constructor sin argumentos
}

interface SalaJpaRepository extends JpaRepository<SalaJpa, String> {}

@Component
class SalasJpa implements Salas {
    private final SalaJpaRepository repositorio;

    SalasJpa(SalaJpaRepository repositorio) {
        this.repositorio = repositorio;
    }

    @Override
    @Transactional(readOnly = true)
    public Optional<Sala> buscar(String nombre) {
        return repositorio.findById(nombre).map(SalasJpa::aDominio);
    }

    @Override
    @Transactional
    public void guardar(Sala sala) {
        repositorio.save(aJpa(sala));
    }

    private static Sala aDominio(SalaJpa s) {
        var reservas = s.reservas.stream()
                .map(r -> new Reserva(new ReservaId(r.id), s.nombre,
                        new FranjaHoraria(r.inicio, r.fin), r.usuario))
                .toList();
        return new Sala(s.nombre, s.aforo, reservas);
    }

    // aJpa(sala) hace la conversión inversa, campo a campo.
}
```

`SalaJpaRepository` es un detalle **interno** del adaptador: es de Spring Data y solo lo ve `SalasJpa`. Las clases JPA y el repositorio son de visibilidad de paquete (sin `public`), así que el resto del código no puede usarlos por error.

## Convertir en el borde

| Dónde | Modelo | Lo usa |
|---|---|---|
| API REST | `PeticionReserva`, `RespuestaReserva` | El adaptador REST |
| Aplicación | `ReservarSala.Solicitud`, `ReservaId` | Puertos y casos de uso |
| Dominio | `Sala`, `Reserva`, `FranjaHoraria` | Todo lo de dentro |
| Base de datos | `SalaJpa`, `ReservaJpa` | El adaptador JPA |

Escribir las conversiones parece repetitivo, pero cada modelo cambia por motivos distintos: la API por sus clientes, la base de datos por el rendimiento o las migraciones, y el dominio por el negocio. Sin conversiones, un cambio en uno arrastra a los demás. Las conversiones pueden escribirse a mano (como aquí) o con una biblioteca de mapeo; lo importante es que vivan en el adaptador.

## Proveedores externos: el adaptador como frontera

Cuando el puerto de salida habla con un tercero (una pasarela de pago, una API de mapas), el adaptador además **protege al dominio del modelo del proveedor**: traduce sus códigos de error, sus nombres de campos y sus tiempos de espera a lo que la aplicación entiende. Si el proveedor cambia su API, o se cambia de proveedor, solo cambia el adaptador. Toda llamada externa lleva un tiempo de espera, y las operaciones que cambian estado deben poder repetirse sin efectos duplicados (idempotencia).

## Puntos clave

- Un adaptador de entrada traduce la petición, llama al puerto y traduce la respuesta; no decide nada del negocio.
- Un adaptador de salida implementa un puerto con una tecnología y oculta sus detalles (Spring Data, SQL, clientes HTTP).
- Cada adaptador tiene sus propios modelos; las conversiones viven en el adaptador.
- Las excepciones del dominio se traducen a la tecnología del adaptador (por ejemplo, 409 en HTTP).
- La identidad del usuario se traduce en el adaptador; la autorización se decide dentro.
- Con proveedores externos, el adaptador es una frontera que aísla al dominio de su modelo, sus errores y sus cambios.

## Referencias

- Spring Framework, [Error responses](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-ann-rest-exceptions.html) (`ProblemDetail`).
- Spring Framework, [Dependency injection](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html).
- Alistair Cockburn, [Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/).

## Errores comunes

### Devolver la entidad JPA por la API

Si el controlador devuelve `SalaJpa`, cualquier cambio en la base de datos cambia la API, y pueden salir campos que no deberían (o provocar cargas perezosas en la serialización). Cada adaptador tiene su modelo.

### El controlador llama al repositorio

Un controlador que usa `SalaJpaRepository` directamente se salta el caso de uso y las reglas del dominio. Los adaptadores de entrada solo hablan con puertos de entrada.

### Inyectar la implementación en lugar del puerto

`private final ServicioReservas servicio;` en el controlador ata el adaptador a una clase concreta. Inyecta el puerto (`ReservarSala`) y deja que la raíz de composición decida la implementación.

### Atrapar las excepciones del dominio en el caso de uso para devolver códigos

Un caso de uso que devuelve `"409"` o un `ResponseEntity` ha absorbido HTTP. Las excepciones del dominio viajan hasta el adaptador, que las traduce.

### Llamadas a terceros sin tiempo de espera

Un cliente HTTP sin *timeout* puede bloquear hilos indefinidamente cuando el proveedor no responde. Configura siempre tiempos de espera en el adaptador.
