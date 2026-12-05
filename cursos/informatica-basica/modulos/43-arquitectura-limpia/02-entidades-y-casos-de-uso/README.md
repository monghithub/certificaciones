# Entidades y casos de uso

## Objetivos de aprendizaje

- **2.1** Distinguir las reglas de negocio críticas de las reglas de la aplicación.
- **2.2** Escribir entidades que no dependen de ninguna aplicación concreta.
- **2.3** Escribir un interactor que implementa la frontera de entrada, usa gateways y entrega el resultado por la frontera de salida.
- **2.4** Diseñar modelos de petición y de respuesta sin entidades ni formato de pantalla.

## Reglas de la empresa y reglas de la aplicación

Martin llama **reglas de negocio** a las que hacen ganar o ahorrar dinero a la empresa, y distingue dos clases:

- **Reglas de negocio críticas.** Existirían aunque no hubiera ordenadores. La biblioteca prestaba libros a 21 días y cobraba multas por retraso cuando todo eran fichas de cartón. Junto con los datos que necesitan (la fecha del préstamo, el número de préstamos activos) forman las **entidades**.
- **Reglas de la aplicación.** Solo existen porque el proceso está automatizado: qué datos se piden, qué se comprueba antes y qué después, qué se responde si algo falla. Forman los **casos de uso**.

| Regla | Dónde va | Por qué |
|---|---|---|
| Un préstamo vence a los 21 días | Entidad `Prestamo` | La biblioteca la aplicaba en papel |
| Cada día de retraso cuesta 20 céntimos | Entidad `Prestamo` | Ídem |
| Un socio con multa pendiente no se lleva libros, y nadie tiene más de 3 a la vez | Entidad `Socio` | Política de la biblioteca, sea cual sea el sistema |
| Si el número de socio no existe, se responde «socio desconocido» | Caso de uso | Solo tiene sentido porque alguien teclea un número en un sistema |
| Primero se comprueba el socio y después el ejemplar | Caso de uso | Es el guion de este sistema; el quiosco de autoservicio podría seguir otro |
| La fecha se muestra como 22/12/2026 | Presentador (lección 3) | No es una regla de negocio, es formato |

La prueba práctica es la de las fichas de papel: **si la regla existía antes del software, es de una entidad**. Si existe por cómo funciona este sistema, es de un caso de uso.

Por qué separarlas: cambian por motivos distintos y a ritmos distintos. Las reglas críticas cambian cuando cambia la biblioteca (sube la multa); las de la aplicación, cuando cambia el sistema (se añade un quiosco, se pide confirmación). Una entidad puede servir a varias aplicaciones de la misma empresa: la web de socios, el mostrador y el quiosco aplican la misma multa.

## Entidades

Una entidad es código Java normal, sin anotaciones ni dependencias de fuera:

```java
public record Socio(SocioId id, String nombre, int prestamosActivos, int multaPendienteCentimos) {

    public static final int MAXIMO_PRESTAMOS = 3;

    // Regla crítica: existiría igual con fichas de papel y sin ordenador
    public Optional<Impedimento> impedimentoParaPrestar() {
        if (multaPendienteCentimos > 0) {
            return Optional.of(Impedimento.MULTA_PENDIENTE);
        }
        if (prestamosActivos >= MAXIMO_PRESTAMOS) {
            return Optional.of(Impedimento.LIMITE_DE_PRESTAMOS);
        }
        return Optional.empty();
    }
}

public record Prestamo(SocioId socio, String isbn, LocalDate desde) {

    public static final int DIAS_DE_PRESTAMO = 21;
    public static final int MULTA_DIARIA_CENTIMOS = 20;

    public LocalDate vence() {
        return desde.plusDays(DIAS_DE_PRESTAMO);
    }

    public int multaCentimos(LocalDate devuelto) {
        long diasDeRetraso = ChronoUnit.DAYS.between(vence(), devuelto);
        return diasDeRetraso <= 0 ? 0 : Math.toIntExact(diasDeRetraso * MULTA_DIARIA_CENTIMOS);
    }
}
```

Fíjate en lo que **no** hay: ni `@Entity` de JPA, ni `@JsonProperty`, ni el reloj del sistema. `multaCentimos` recibe la fecha de devolución como parámetro, así que es una función pura y se prueba con dos fechas. La multa va en céntimos enteros para evitar los errores de redondeo de `double`.

Una entidad de Clean Architecture **no es** una entidad de JPA. Coinciden en el nombre, pero una entidad JPA es un objeto que se guarda en una tabla, y una entidad de Martin es una regla de negocio crítica, se guarde donde se guarde. El tema «Domain-Driven Design» usa «entidad» en un tercer sentido (objeto con identidad); las entidades de Martin pueden ser entidades, objetos valor o servicios de dominio de DDD.

## Casos de uso

Un caso de uso de Clean Architecture describe **una operación del sistema automatizado**: qué entrada recibe, qué pasos sigue y qué salida produce. Decide **cuándo y cómo** se invocan las reglas críticas, pero no las reimplementa. La clase que lo implementa se llama ***interactor***:

```java
public final class PrestarLibroInteractor implements PrestarLibro {

    private final Socios socios;
    private final Prestamos prestamos;
    private final Clock reloj;

    public PrestarLibroInteractor(Socios socios, Prestamos prestamos, Clock reloj) {
        this.socios = socios;
        this.prestamos = prestamos;
        this.reloj = reloj;
    }

    @Override
    public void ejecutar(PeticionPrestamo peticion, PresentadorPrestamo presentador) {
        Optional<Socio> encontrado = socios.buscar(new SocioId(peticion.socioId()));
        if (encontrado.isEmpty()) {
            presentador.rechazado(Motivo.SOCIO_DESCONOCIDO);
            return;
        }
        Socio socio = encontrado.get();
        Optional<Impedimento> impedimento = socio.impedimentoParaPrestar();
        if (impedimento.isPresent()) {
            presentador.rechazado(traducir(impedimento.get()));
            return;
        }
        if (!prestamos.ejemplarDisponible(peticion.isbn())) {
            presentador.rechazado(Motivo.EJEMPLAR_NO_DISPONIBLE);
            return;
        }
        Prestamo prestamo = new Prestamo(socio.id(), peticion.isbn(), LocalDate.now(reloj));
        prestamos.guardar(prestamo);
        presentador.concedido(new RespuestaPrestamo(socio.nombre(), prestamo.isbn(), prestamo.vence()));
    }

    private static Motivo traducir(Impedimento impedimento) {
        return switch (impedimento) {
            case MULTA_PENDIENTE -> Motivo.MULTA_PENDIENTE;
            case LIMITE_DE_PRESTAMOS -> Motivo.LIMITE_DE_PRESTAMOS;
        };
    }
}
```

Las piezas que ve el interactor, todas declaradas en su círculo o más adentro:

| Pieza | Qué es | Equivalente en hexagonal |
|---|---|---|
| `PrestarLibro` | Frontera de entrada: lo que llama el controlador | Puerto de entrada |
| `PresentadorPrestamo` | Frontera de salida: a quién entrega el resultado | No tiene nombre propio; a veces, puerto de salida |
| `Socios`, `Prestamos` | Gateways: lo que necesita de los datos | Puertos de salida |
| `PeticionPrestamo`, `RespuestaPrestamo` | Modelos de petición y de respuesta | Comandos o tipos propios del puerto |
| `Clock` | El reloj, inyectado para que las pruebas fijen la fecha | Igual |

El interactor sí tiene `if`: son las reglas de la aplicación (el orden de las comprobaciones, qué responder en cada caso). Lo que no tiene es ninguna regla crítica: no sabe cuántos libros puede llevarse un socio ni cuánto cuesta un día de retraso. Es la misma idea que el tema «Arquitectura hexagonal» resume como «el caso de uso orquesta, el dominio decide», con un matiz: en Clean Architecture **el caso de uso también tiene reglas**, las de la aplicación.

El `switch` de `traducir` convierte un `Impedimento` de la entidad en un `Motivo` del caso de uso. Así el presentador recibe el vocabulario del caso de uso y no tiene que conocer la entidad.

```mermaid
flowchart LR
    PET["<b>PeticionPrestamo</b><br/>socioId, isbn"]
    INT["<b>PrestarLibroInteractor</b><br/>reglas de la aplicación"]
    SOC["<b>Socio</b><br/>¿puede llevárselo?"]
    PRE["<b>Prestamo</b><br/>¿cuándo vence?"]
    GW["<b>Socios, Prestamos</b><br/>gateways"]
    RES["<b>RespuestaPrestamo</b><br/>nombre, isbn, vence"]
    PET --> INT
    INT -->|"pregunta"| SOC
    INT -->|"crea"| PRE
    INT -->|"lee y guarda"| GW
    INT --> RES
    class PET,RES dato
    class INT proceso
    class SOC,PRE idea
    class GW componente
    class INT foco
```

```nodos
PET:
  concepto: modelo-de-peticion
INT:
  concepto: interactor
SOC:
  titulo: Entidad Socio
  texto: Decide si el socio puede llevarse un libro (multa pendiente, límite de tres). Es una regla crítica.
PRE:
  titulo: Entidad Prestamo
  texto: Sabe cuándo vence y cuánta multa corresponde. El interactor la crea con la fecha del reloj inyectado.
GW:
  concepto: gateway
RES:
  concepto: modelo-de-respuesta
```

## Modelos de petición y de respuesta

Los datos que entran y salen del caso de uso son **estructuras simples**, sin comportamiento:

```java
// Modelo de petición: datos simples, sin JSON ni entidades
public record PeticionPrestamo(long socioId, String isbn) {}

// Modelo de respuesta: datos simples, sin formato de pantalla
public record RespuestaPrestamo(String nombreSocio, String isbn, LocalDate vence) {}
```

Dos reglas:

- **Sin tipos de fuera.** La petición no es el cuerpo JSON ni lleva anotaciones de Jackson. El controlador convierte su JSON en una `PeticionPrestamo`; un consumidor de mensajes convertiría su mensaje en otra.
- **Sin entidades.** Es tentador devolver el `Prestamo` entero: tiene todos los datos. Martin lo desaconseja porque la entidad y la respuesta cambian por motivos distintos. Si la pantalla necesita un campo nuevo, no debe obligar a tocar la entidad; si la entidad gana un campo interno, no debe aparecer en la respuesta. Además, quien reciba la entidad podría llamar a sus métodos y saltarse el caso de uso.

La respuesta lleva la fecha como `LocalDate`, no como texto. Dar formato («22/12/2026») es trabajo del presentador, que es quien sabe para quién es.

| Situación | Opción |
|---|---|
| La regla existía antes del sistema | Método de una entidad |
| La regla depende de cómo funciona este sistema | Interactor |
| El caso de uso necesita datos guardados | Gateway declarado en el círculo de casos de uso |
| El caso de uso necesita la fecha o un identificador nuevo | Inyecta `Clock` o un generador; no llames a `LocalDate.now()` sin reloj |
| La respuesta necesita datos de varias entidades | Copia en el modelo de respuesta solo los campos necesarios |
| Un CRUD sin reglas críticas | Puede bastar un servicio sin separar entidades (lección 6) |

## Puntos clave

- Reglas críticas (existirían sin software) en las entidades; reglas de la aplicación (existen por la automatización) en los casos de uso.
- Prueba rápida: ¿la aplicaba la empresa en papel? Entonces es de una entidad.
- Las entidades son Java puro: sin anotaciones de frameworks, sin reloj del sistema, fáciles de probar.
- Una entidad de Martin no es una entidad JPA ni necesariamente una entidad de DDD.
- El interactor implementa la frontera de entrada, usa gateways y entrega el resultado por la frontera de salida.
- El interactor tiene reglas propias (orden, respuestas a cada caso), pero no reimplementa las críticas.
- Modelos de petición y de respuesta: estructuras simples, sin entidades y sin formato de pantalla.

## Referencias

- Robert C. Martin, [*Clean Architecture*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), 2017; capítulo 20 («Business Rules») (consultado el 2026-12-05).
- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html), 2012: apartados sobre entidades, casos de uso y datos que cruzan las fronteras.
- Oracle, [`java.time.Clock`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/Clock.html), Java SE 21.

## Ejemplo resuelto: devolver un libro

Un segundo caso de uso, de principio a fin, con las mismas piezas que `PrestarLibro`. Se ejecutó como un único fichero con `java Devolver.java` en Java 21 (imagen `eclipse-temurin:21-jdk`).

### 1. Clasificar las reglas

| Regla | Dónde |
|---|---|
| La multa son 20 céntimos por día después del vencimiento | Entidad `Prestamo` (ya existe: `multaCentimos`) |
| Si no consta el préstamo, se avisa y no se cobra nada | Caso de uso |
| La multa se calcula con la fecha de hoy | Caso de uso, con el reloj inyectado |
| La multa se muestra como «1,40 €» | Presentador |

No hace falta ninguna regla crítica nueva: la entidad ya sabe calcular la multa. Este caso de uso solo decide cuándo se aplica.

### 2. Fronteras y modelos

```java
// casosdeuso
public record PeticionDevolucion(long socioId, String isbn) {}

public record RespuestaDevolucion(String isbn, LocalDate vencia, int multaCentimos) {}

public interface DevolverLibro {
    void ejecutar(PeticionDevolucion peticion, PresentadorDevolucion presentador);
}

public interface PresentadorDevolucion {
    void devuelto(RespuestaDevolucion respuesta);

    void sinPrestamo(String isbn);
}

public interface PrestamosActivos {
    Optional<Prestamo> buscar(SocioId socio, String isbn);

    void cerrar(Prestamo prestamo, LocalDate devuelto, int multaCentimos);
}
```

La respuesta lleva la multa en céntimos (un `int`) y la fecha como `LocalDate`: datos, no texto.

### 3. El interactor

```java
public final class DevolverLibroInteractor implements DevolverLibro {
    private final PrestamosActivos prestamos;
    private final Clock reloj;

    public DevolverLibroInteractor(PrestamosActivos prestamos, Clock reloj) {
        this.prestamos = prestamos;
        this.reloj = reloj;
    }

    @Override
    public void ejecutar(PeticionDevolucion peticion, PresentadorDevolucion presentador) {
        Optional<Prestamo> activo = prestamos.buscar(new SocioId(peticion.socioId()), peticion.isbn());
        if (activo.isEmpty()) {
            presentador.sinPrestamo(peticion.isbn());
            return;
        }
        Prestamo prestamo = activo.get();
        LocalDate hoy = LocalDate.now(reloj);
        int multa = prestamo.multaCentimos(hoy);          // la entidad decide
        prestamos.cerrar(prestamo, hoy, multa);
        presentador.devuelto(new RespuestaDevolucion(prestamo.isbn(), prestamo.vence(), multa));
    }
}
```

### 4. Un presentador y un gateway mínimos

Para ejecutarlo sin base de datos ni web, basta un presentador de consola y un gateway en memoria:

```java
final class PresentadorConsola implements PresentadorDevolucion {
    @Override
    public void devuelto(RespuestaDevolucion r) {
        String euros = String.format(Locale.of("es", "ES"), "%.2f €", r.multaCentimos() / 100.0);
        System.out.println("Devuelto " + r.isbn() + ". Vencía el " + r.vencia() + ". Multa: " + euros);
    }

    @Override
    public void sinPrestamo(String isbn) {
        System.out.println("No consta ningún préstamo de " + isbn);
    }
}
```

`PrestamosEnMemoria` guarda los préstamos activos en un `HashMap` y `cerrar` los elimina.

### 5. Ejecución

El préstamo empezó el 1 de diciembre de 2026, así que vencía el 22. El reloj se fija en el 29 de diciembre y se devuelve el libro dos veces:

```java
Clock veintinueve = Clock.fixed(Instant.parse("2026-12-29T10:00:00Z"), ZoneId.of("Europe/Madrid"));
DevolverLibro devolver = new DevolverLibroInteractor(prestamos, veintinueve);
devolver.ejecutar(new PeticionDevolucion(1, "9780000000017"), presentador);
devolver.ejecutar(new PeticionDevolucion(1, "9780000000017"), presentador);
```

```text
Devuelto 9780000000017. Vencía el 2026-12-22. Multa: 1,40 €
No consta ningún préstamo de 9780000000017
```

Del 22 al 29 hay 7 días de retraso, y 7 × 20 = 140 céntimos. La segunda devolución no encuentra el préstamo, porque la primera lo cerró.

### Qué se ha conseguido

- La regla de la multa está en un solo sitio (la entidad) y la usan los dos casos de uso.
- El interactor se ejecuta sin Spring, sin base de datos y con una fecha fija; la prueba es exacta y repetible.
- Cambiar «1,40 €» por «140 céntimos» o por un JSON solo toca el presentador.

## Errores comunes

### Usar la entidad JPA como entidad de Clean Architecture

Poner `@Entity`, `@Table` y `@Column` en `Socio` ata las reglas críticas a JPA: un cambio de esquema obliga a tocar la entidad, y las pruebas de la regla necesitan el classpath de JPA. Si se acepta como concesión (lección 6), que sea una decisión consciente y anotada, no un descuido por el parecido del nombre.

### Devolver la entidad como respuesta

`RespuestaPrestamo prestar(...)` que en realidad devuelve un `Prestamo` hace que la API dependa de la forma interna de la entidad, y deja a los adaptadores llamar a sus métodos saltándose el caso de uso. Copia en un modelo de respuesta solo lo que se necesita.

### Reglas críticas dentro del interactor

`if (socio.prestamosActivos() >= 3)` en el interactor duplica una regla de la biblioteca. El día que otro caso de uso (renovar un préstamo) no la repita, se la saltará. Pregunta a la entidad (`impedimentoParaPrestar()`).

### Pensar que el interactor no puede tener ningún `if`

El otro extremo. El caso de uso de Clean Architecture **sí** tiene reglas: las de la aplicación (qué se comprueba primero, qué se responde si el socio no existe). Lo que no tiene son las reglas críticas.

### Formato de pantalla en el modelo de respuesta

Un `String vence = "22/12/2026"` en la respuesta mete en el caso de uso una decisión de la vista. Si mañana la respuesta va a una aplicación móvil que quiere ISO 8601, habría que cambiar el caso de uso. La fecha viaja como `LocalDate` y el presentador le da formato.

### Llamar a `LocalDate.now()` dentro de la entidad o del interactor

La regla queda atada al reloj de la máquina y las pruebas dependen del día en que se ejecutan. Pasa la fecha como parámetro a la entidad e inyecta un `Clock` en el interactor.
