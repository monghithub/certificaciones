# El dominio

## Objetivos de aprendizaje

- **2.1** Explicar qué pertenece al dominio y qué no puede contener.
- **2.2** Distinguir entidades y objetos valor.
- **2.3** Colocar las reglas de negocio en el dominio y reconocer un modelo anémico.
- **2.4** Mantener el dominio independiente del reloj, los identificadores y los frameworks.

## Qué es el dominio

El **dominio** es el centro del hexágono: el código que representa los conceptos y las reglas del negocio. En un servicio de reservas, el dominio sabe qué es una sala, qué es una franja horaria y por qué no se puede reservar una sala ocupada.

Lo que define al dominio en esta arquitectura es lo que **no** contiene:

| No contiene | Por qué | Dónde va |
|---|---|---|
| Anotaciones de persistencia (`@Entity`, `@Table`) | Atarían el modelo a JPA y a la forma de las tablas | Modelos propios del adaptador de persistencia |
| Anotaciones de serialización (`@JsonProperty`) | El formato de la API cambia por motivos distintos que el negocio | Modelos propios del adaptador de entrada |
| HTTP, SQL o colas | Son tecnologías del exterior | Adaptadores |
| Lectura del reloj del sistema o generación de UUID | Hacen el código imprevisible y difícil de probar | Puertos de salida (reloj, generador de ids) |
| Variables de entorno o configuración | El dominio no sabe dónde se ejecuta | Raíz de composición |

El dominio sí puede usar la **biblioteca estándar** del lenguaje (`java.time.LocalDateTime`, colecciones, `record`): no es una tecnología de infraestructura.

## Entidades y objetos valor

| | Entidad | Objeto valor |
|---|---|---|
| Se identifica por | Una identidad que no cambia | Sus atributos |
| ¿Cambia con el tiempo? | Sí: su estado evoluciona | No: es inmutable; si cambia, es otro valor |
| Igualdad | Dos entidades son la misma si tienen el mismo identificador | Dos valores son iguales si tienen los mismos datos |
| Ejemplo | Una sala, un pedido, un cliente | Una franja horaria, un importe con su moneda, un correo electrónico |

Un objeto valor **se valida al crearse**, así que en el resto del código nunca existe uno inválido. En Java, un `record` con constructor compacto encaja muy bien:

```java
public record FranjaHoraria(LocalDateTime inicio, LocalDateTime fin) {
    public FranjaHoraria {
        if (inicio == null || fin == null || !fin.isAfter(inicio)) {
            throw new IllegalArgumentException("La franja debe terminar después de empezar");
        }
    }

    public boolean seSolapaCon(FranjaHoraria otra) {
        return inicio.isBefore(otra.fin) && otra.inicio.isBefore(fin);
    }
}
```

La regla de solape vive en el propio valor: dos franjas se solapan si cada una empieza antes de que termine la otra. Así, una franja de 9:00 a 10:00 y otra de 10:00 a 11:00 **no** se solapan, y esa decisión está escrita una sola vez.

## Las reglas, dentro del dominio

La entidad `Sala` decide si una reserva es válida:

```java
public class Sala {
    private final String nombre;
    private final int aforo;
    private final List<Reserva> reservas = new ArrayList<>();

    public Reserva reservar(ReservaId id, FranjaHoraria franja, String usuario, int asistentes) {
        if (asistentes > aforo) {
            throw new ReservaRechazada("La sala " + nombre + " admite " + aforo + " personas");
        }
        if (reservas.stream().anyMatch(r -> r.franja().seSolapaCon(franja))) {
            throw new ReservaRechazada("La sala " + nombre + " ya está reservada en esa franja");
        }
        Reserva nueva = new Reserva(id, nombre, franja, usuario);
        reservas.add(nueva);
        return nueva;
    }
}
```

`ReservaRechazada` es una **excepción del dominio**: expresa un motivo de negocio, no un error técnico. El adaptador REST la traducirá después a un código HTTP (por ejemplo, 409), pero el dominio no sabe nada de HTTP.

### El modelo anémico

Martin Fowler llama **modelo anémico** al antipatrón contrario: clases del dominio con solo atributos, *getters* y *setters*, y toda la lógica en servicios.

```java
// Anémico: la sala no sabe nada; un servicio decide por ella.
sala.getReservas().add(new Reserva(...));   // ¿quién comprueba el aforo y los solapes?
```

Con un modelo anémico, cualquier código que tenga una `Sala` puede dejarla en un estado inválido, y las reglas se repiten (o se olvidan) en cada servicio que la toca. Fowler lo considera un antipatrón porque se paga el coste de tener un modelo de dominio sin obtener su beneficio.

## Reloj e identificadores

`Sala.reservar` recibe el identificador (`ReservaId`) en lugar de generarlo con `UUID.randomUUID()`. Del mismo modo, si una regla dependiera de «ahora» (por ejemplo, «no se puede reservar en el pasado»), el instante actual llegaría como parámetro o mediante un puerto `Reloj`, nunca con `LocalDateTime.now()` dentro del dominio.

El motivo es la **previsibilidad**: una prueba puede fijar el identificador y la hora y comprobar el resultado exacto. Con `now()` dentro del dominio, la misma prueba daría resultados distintos según el momento en que se ejecute.

## Puntos clave

- El dominio contiene los conceptos y las reglas del negocio, y nada de frameworks, persistencia, HTTP, reloj ni configuración.
- Las entidades tienen identidad y cambian; los objetos valor se definen por sus datos y son inmutables.
- Un objeto valor se valida al construirse: no existe uno inválido.
- Las reglas viven en el dominio, no en servicios que manipulan datos sueltos.
- Un modelo anémico (solo datos) es un antipatrón: reparte y duplica las reglas.
- Las excepciones del dominio expresan motivos de negocio; los adaptadores las traducen a su tecnología.
- La hora actual y los identificadores nuevos entran desde fuera, para que el dominio sea previsible y fácil de probar.

## Referencias

- Martin Fowler, [Value Object](https://martinfowler.com/bliki/ValueObject.html).
- Martin Fowler, [Anemic Domain Model](https://martinfowler.com/bliki/AnemicDomainModel.html).
- Alistair Cockburn, [Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/).

## Errores comunes

### Reutilizar la entidad JPA como entidad de dominio

Poner `@Entity` en `Sala` parece ahorrar trabajo, pero ata el dominio a JPA: obliga a tener un constructor vacío, a no usar campos `final` y a que las clases se parezcan a las tablas. Cuando la base de datos cambia, cambia el dominio. En hexagonal, el adaptador de persistencia tiene su propia clase (`SalaJpa`) y convierte entre ambas.

### Validar fuera del objeto valor

Si la validación de la franja está en el controlador, cualquier otro adaptador (una cola, un script) puede crear franjas inválidas. La validación va en el constructor del objeto valor.

### Usar `LocalDateTime.now()` en una regla del dominio

La prueba que comprueba «no se puede reservar en el pasado» fallará o pasará según la hora a la que se ejecute. El instante debe llegar como parámetro o por un puerto de reloj.

### Lanzar excepciones técnicas desde el dominio

`ResponseStatusException` o `SQLException` en el dominio filtran tecnología hacia dentro. El dominio lanza sus propias excepciones (`ReservaRechazada`) y los adaptadores las traducen.

### Exponer la lista interna

Si `Sala.reservas()` devuelve la lista interna, cualquiera puede añadir una reserva saltándose las reglas. Devuelve una copia inmutable (`List.copyOf`).
