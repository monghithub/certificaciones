# Un caso completo y cuándo no compensa

## Objetivos de aprendizaje

- **6.1** Recorrer la estructura de paquetes de un servicio Spring Boot organizado con Clean Architecture.
- **6.2** Seguir una petición de principio a fin por los círculos.
- **6.3** Probar entidades, casos de uso y presentadores sin Spring, y comprobar la regla de dependencias con ArchUnit.
- **6.4** Reconocer las críticas habituales y elegir una alternativa en cada caso.
- **6.5** Decidir cuánto de Clean Architecture aplicar según el sistema y el equipo.

## El proyecto

El servicio de préstamos que han ido mostrando las lecciones anteriores, completo. Se compiló y se probó con **Spring Boot 4.2.0, Java 21 y ArchUnit 1.5.1** (imagen `maven:3.9-eclipse-temurin-21`), con H2 como base de datos en memoria. Dependencias del `pom.xml`: `spring-boot-starter-webmvc`, `spring-boot-starter-jdbc`, `h2`, `spring-boot-starter-test` y `archunit-junit5`.

```text
src/main/java/com/ejemplo/biblioteca/
├── BibliotecaApplication.java              @SpringBootApplication
└── prestamos/                              grita el negocio
    ├── entidades/                          Socio, SocioId, Prestamo, Impedimento
    ├── casosdeuso/                         PrestarLibro, PrestarLibroInteractor,
    │                                       PeticionPrestamo, RespuestaPrestamo, Motivo,
    │                                       PresentadorPrestamo, Socios, Prestamos
    ├── adaptadores/
    │   ├── web/                            PrestamoController, PresentadorPrestamoWeb, VistaPrestamo
    │   └── persistencia/                   SociosJdbc, PrestamosJdbc
    ├── configuracion/                      ConfiguracionPrestamos (Main)
    └── consultar/                          ConsultarPrestamos (porción de solo lectura)
src/main/resources/                         schema.sql, data.sql
src/test/java/com/ejemplo/biblioteca/
├── ArquitecturaTest.java                   regla de dependencias con ArchUnit
└── prestamos/
    ├── entidades/PrestamoTest.java         sin Spring
    ├── casosdeuso/PrestarLibroInteractorTest.java   sin Spring
    └── adaptadores/web/
        ├── PresentadorPrestamoWebTest.java sin Spring
        └── PrestamoControllerTest.java     aplicación completa
```

El primer nivel es el negocio (`prestamos`) y, dentro, los círculos (lección 5). Las entidades y los casos de uso no tienen ninguna anotación ni ningún `import` de Spring.

| Paquete | Círculo | Lección donde se explica |
|---|---|---|
| `entidades` | Entidades | 2 |
| `casosdeuso` | Casos de uso | 2 |
| `adaptadores.web`, `adaptadores.persistencia` | Adaptadores de interfaz | 3 |
| `configuracion`, `BibliotecaApplication` | Main (frameworks y drivers) | 5 |
| `consultar` | Porción vertical, fuera de los círculos | 5 |

## Composición: el componente Main

Los casos de uso no llevan `@Service`. Los crea una clase de configuración, que es el único sitio que conoce a la vez el interactor y las implementaciones de sus gateways:

```java
@Configuration
class ConfiguracionPrestamos {

    @Bean
    Clock reloj() {
        return Clock.system(ZoneId.of("Europe/Madrid"));
    }

    @Bean
    PrestarLibro prestarLibro(Socios socios, Prestamos prestamos, Clock reloj) {
        return new PrestarLibroInteractor(socios, prestamos, reloj);
    }
}
```

Spring encuentra `SociosJdbc` y `PrestamosJdbc` (anotadas con `@Repository`) y las pasa como `Socios` y `Prestamos`. El controlador recibe `PrestarLibro`, la interfaz, sin saber qué clase la implementa. Es la raíz de composición del tema «Arquitectura hexagonal» con el nombre que le da Martin.

## Una petición de principio a fin

```mermaid
sequenceDiagram
    participant C as Cliente
    participant CTL as PrestamoController
    participant INT as PrestarLibroInteractor
    participant GW as SociosJdbc y PrestamosJdbc
    participant ENT as Socio y Prestamo
    participant PRE as PresentadorPrestamoWeb
    C->>CTL: POST /prestamos (JSON)
    CTL->>INT: ejecutar(PeticionPrestamo, presentador)
    INT->>GW: buscar socio
    GW-->>INT: Socio
    INT->>ENT: impedimentoParaPrestar()
    ENT-->>INT: ninguno
    INT->>GW: ¿ejemplar disponible?, guardar(Prestamo)
    INT->>PRE: concedido(RespuestaPrestamo)
    Note over PRE: formatea la fecha y elige el 201
    CTL->>PRE: estado() y vista()
    CTL-->>C: 201 con VistaPrestamo en JSON
```

```nodos
C:
  titulo: Cliente
  texto: Cualquier cliente HTTP. En la prueba de extremo a extremo, java.net.http.HttpClient.
CTL:
  concepto: controlador
INT:
  concepto: interactor
GW:
  concepto: gateway
  titulo: Gateways implementados con JDBC
  texto: Implementan Socios y Prestamos con JdbcClient. Convierten las filas en entidades antes de devolverlas.
ENT:
  concepto: entidades
PRE:
  concepto: presentador
```

Con los datos iniciales (`data.sql`: Ana sin multas, un ejemplar disponible) y el reloj fijado en el 1 de diciembre de 2026, la prueba de extremo a extremo obtuvo:

```text
201 {"mensaje":"Ana se lleva 9780000000017","devolverAntesDe":"22/12/2026"}
409 {"mensaje":"No quedan ejemplares disponibles","devolverAntesDe":null}
404 {"mensaje":"No existe ese socio","devolverAntesDe":null}
200 [{"isbn":"9780000000017","desde":"2026-12-01"}]
```

La segunda petición es la misma que la primera: el único ejemplar ya está prestado. La tercera usa un socio que no existe. La cuarta es la porción de consulta.

## Las pruebas

### El caso de uso, sin Spring

```java
// Sin Spring, sin base de datos y sin HTTP: solo Java y JUnit
class PrestarLibroInteractorTest {

    static final String ISBN = "9780000000017";
    static final Clock UNO_DE_DICIEMBRE =
            Clock.fixed(Instant.parse("2026-12-01T10:00:00Z"), ZoneId.of("Europe/Madrid"));

    Map<SocioId, Socio> socios = new HashMap<>();
    Map<String, Integer> disponibles = new HashMap<>(Map.of(ISBN, 1));
    List<Prestamo> guardados = new ArrayList<>();

    Socios sociosFalsos = id -> Optional.ofNullable(socios.get(id));
    Prestamos prestamosFalsos = new Prestamos() {
        @Override
        public boolean ejemplarDisponible(String isbn) {
            return disponibles.getOrDefault(isbn, 0) > 0;
        }

        @Override
        public void guardar(Prestamo prestamo) {
            guardados.add(prestamo);
        }
    };

    PresentadorEspia presentador = new PresentadorEspia();
    PrestarLibro prestarLibro = new PrestarLibroInteractor(sociosFalsos, prestamosFalsos, UNO_DE_DICIEMBRE);

    @Test
    void concedeElPrestamoYCalculaElVencimiento() {
        socios.put(new SocioId(1), new Socio(new SocioId(1), "Ana", 0, 0));

        prestarLibro.ejecutar(new PeticionPrestamo(1, ISBN), presentador);

        assertThat(presentador.concedido).isEqualTo(new RespuestaPrestamo("Ana", ISBN, LocalDate.of(2026, 12, 22)));
        assertThat(guardados).hasSize(1);
    }

    @Test
    void rechazaConMultaPendienteYNoGuardaNada() {
        socios.put(new SocioId(2), new Socio(new SocioId(2), "Luis", 1, 150));

        prestarLibro.ejecutar(new PeticionPrestamo(2, ISBN), presentador);

        assertThat(presentador.rechazado).isEqualTo(Motivo.MULTA_PENDIENTE);
        assertThat(guardados).isEmpty();
    }

    // PresentadorEspia implementa PresentadorPrestamo y guarda lo que recibe
}
```

Los gateways son lambdas o clases anónimas y el presentador es un espía que guarda lo que recibe. El reloj fijo hace que la fecha de vencimiento sea exacta. La clase entera tardó **0,013 s** en la ejecución de referencia; la prueba que arranca la aplicación, **1,6 s**.

### La regla de dependencias, con ArchUnit

```java
@AnalyzeClasses(packages = "com.ejemplo.biblioteca", importOptions = ImportOption.DoNotIncludeTests.class)
class ArquitecturaTest {

    // La regla de dependencias: cada círculo solo lo usan los de fuera
    @ArchTest
    static final ArchRule reglaDeDependencias = layeredArchitecture()
            .consideringOnlyDependenciesInLayers()
            .layer("Entidades").definedBy("..entidades..")
            .layer("CasosDeUso").definedBy("..casosdeuso..")
            .layer("Adaptadores").definedBy("..adaptadores..")
            .layer("Configuracion").definedBy("..configuracion..")
            .whereLayer("Configuracion").mayNotBeAccessedByAnyLayer()
            .whereLayer("Adaptadores").mayOnlyBeAccessedByLayers("Configuracion")
            .whereLayer("CasosDeUso").mayOnlyBeAccessedByLayers("Adaptadores", "Configuracion")
            .whereLayer("Entidades").mayOnlyBeAccessedByLayers("CasosDeUso", "Adaptadores", "Configuracion");

    // El centro no conoce ningún framework
    @ArchTest
    static final ArchRule centroSinFrameworks = noClasses()
            .that().resideInAnyPackage("..entidades..", "..casosdeuso..")
            .should().dependOnClassesThat().resideInAnyPackage("org.springframework..", "jakarta..", "tools.jackson..");
}
```

Para comprobar que la prueba vigila de verdad, se introdujeron dos violaciones en una copia del proyecto: `@Service` en el interactor y una referencia a `VistaPrestamo` desde el caso de uso. Las dos reglas fallaron (salida recortada):

```text
Rule 'Layered architecture considering only dependencies in layers, ...' was violated (1 times):
Static Initializer <...casosdeuso.PrestarLibroInteractor.<clinit>()> references class object
<...adaptadores.web.VistaPrestamo> in (PrestarLibroInteractor.java:46)

Rule 'no classes that reside in any package ['..entidades..', '..casosdeuso..'] should depend on classes
that reside in any package ['org.springframework..', 'jakarta..', 'tools.jackson..']' was violated (1 times):
Class <...casosdeuso.PrestarLibroInteractor> is annotated with <org.springframework.stereotype.Service>
```

`tools.jackson` es el paquete de Jackson 3, el que usa Spring Boot 4. Ejecutada en la CI, esta prueba convierte la regla de dependencias en algo que no depende de la memoria de nadie.

### Reparto de las pruebas

| Prueba | Qué comprueba | Spring | Tiempo de referencia |
|---|---|---|---|
| `PrestamoTest` | Plazo y multa (entidad) | No | 0,040 s |
| `PrestarLibroInteractorTest` | Reglas de la aplicación | No | 0,013 s |
| `PresentadorPrestamoWebTest` | Formato y códigos HTTP | No | 0,002 s |
| `ArquitecturaTest` | Regla de dependencias | No | 0,48 s |
| `PrestamoControllerTest` | Todo conectado: JSON, SQL, HTTP | Sí | 1,6 s |

Once pruebas en total. Las de dentro son muchas y rápidas; la de extremo a extremo, una sola. Los tiempos son de una sola ejecución en la máquina de pruebas y sirven para comparar entre sí, no como cifras absolutas.

## Críticas habituales y sus alternativas

Clean Architecture tiene costes, y muchas críticas son justas cuando se aplica sin preguntarse si hace falta.

| Crítica | Cuándo es justa | Alternativa |
|---|---|---|
| **Sobreingeniería**: interfaces con una sola implementación, cuatro paquetes para un CRUD | Cuando no hay reglas críticas que proteger ni tecnología que vaya a cambiar | Capas sencillas o porciones verticales; extraer fronteras cuando aparezca la necesidad |
| **Mapeos repetidos**: JSON → petición → entidad → fila, y vuelta | Cuando los modelos de cada lado son casi idénticos | Elegir la estrategia de mapeo por caso de uso (abajo) |
| **Presentador incómodo** en un framework de petición y respuesta | Casi siempre en REST síncrono | Que el caso de uso devuelva la respuesta (lección 3) |
| **Demasiadas capas para un equipo pequeño** | Un equipo de dos personas con un servicio pequeño | Organización por funcionalidad, con ArchUnit solo para lo que de verdad importa |
| **Ceremonia en las consultas** | Lecturas sin reglas pasan por interactor, gateway y presentador | Porciones directas para las consultas, círculos para los comandos |
| **Plantillas copiadas**: proyectos que empiezan con los cuatro círculos vacíos | Cuando la estructura llega antes que el problema | Empezar por el caso de uso y sus pruebas; crear círculos cuando haya algo que poner |

### Estrategias de mapeo

Tom Hombergs, en *Get Your Hands Dirty on Clean Architecture*, propone decidir el mapeo en cada frontera y para cada caso de uso, en lugar de aplicar el máximo en todas partes:

| Estrategia | Qué se hace | Encaja cuando |
|---|---|---|
| Sin mapeo | Todas las capas comparten el mismo modelo | Operaciones CRUD sencillas |
| Mapeo en los dos sentidos | Cada capa tiene su modelo y los adaptadores convierten de ida y de vuelta | Los modelos de cada lado difieren de verdad |
| Mapeo completo | Un modelo de entrada propio para cada operación | La entrada de cada caso de uso tiene validaciones distintas |
| Mapeo en un sentido | Los modelos de todas las capas implementan una interfaz común de estado | Se quiere evitar copiar en una de las direcciones |

El caso del tema usa mapeo completo en la entrada (`PeticionPrestamo` propia del caso de uso) y en los dos sentidos con la base de datos (filas ↔ entidades). La porción de consulta no mapea nada: el record sale de la consulta y va directo al JSON.

### Concesiones habituales

Muchos equipos aceptan conscientemente alguna violación de la regla para ahorrar código. Las más frecuentes, con su precio:

| Concesión | Qué se ahorra | Qué se paga |
|---|---|---|
| `@Service` en los interactores | La clase de configuración | Los casos de uso dependen de Spring |
| `@Entity` de JPA en las entidades | Una clase de persistencia y su mapeo | Las reglas críticas dependen del esquema y de JPA |
| El caso de uso devuelve la respuesta | El presentador por petición | Nada respecto a la regla; solo pierde la salida asíncrona |

La diferencia entre una concesión y un descuido es que la concesión **está escrita**: en un registro de decisión de arquitectura (ADR, del tema «Estilos de arquitectura comparados») y, si se puede, en una excepción explícita de la prueba de ArchUnit.

## Cuánto aplicar

| Situación | Recomendación |
|---|---|
| Reglas de negocio ricas, sistema que vivirá años, varios canales de entrada | Los círculos completos, con ArchUnit |
| Reglas en una parte del sistema y CRUD en el resto | Círculos en esa parte; porciones directas en el resto |
| Servicio pequeño, sin reglas, equipo pequeño | Organización por funcionalidad y capas sencillas |
| Prototipo o *script* que se va a tirar | Lo más directo; no hay nada que proteger |
| Dudas | Empieza simple, con las reglas críticas en clases sin framework; extraer fronteras después es barato si las reglas ya están separadas |

## Puntos clave

- El primer nivel grita el negocio y dentro están los círculos; entidades y casos de uso no importan nada de Spring.
- Una clase `@Configuration` hace de componente Main: crea los interactores y les pasa los gateways.
- La petición entra por el controlador, el interactor consulta a las entidades y a los gateways, y el presentador prepara la respuesta.
- Entidades, interactor y presentador se prueban sin Spring en milisegundos; una sola prueba arranca la aplicación.
- ArchUnit convierte la regla de dependencias en una prueba que falla con fichero y línea.
- Las críticas (sobreingeniería, mapeos, ceremonia) son justas cuando no hay reglas que proteger; cada una tiene su alternativa.
- El mapeo se decide por frontera y por caso de uso; no hace falta el máximo en todas partes.
- Las concesiones a la regla se documentan; si no, son descuidos.

## Referencias

- Robert C. Martin, [*Clean Architecture*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), 2017; capítulos 26 («The Main Component»), 28 («The Test Boundary») y 33 («Case Study: Video Sales») (consultado el 2026-12-05).
- ArchUnit, [User Guide: Architectures](https://www.archunit.org/userguide/html/000_Index.html#_architectures), versión 1.5.1 (consultado el 2026-12-05).
- Tom Hombergs, [*Get Your Hands Dirty on Clean Architecture*](https://leanpub.com/get-your-hands-dirty-on-clean-architecture), segunda edición, capítulo 9 («Mapping between Boundaries») (consultado el 2026-12-05).
- Jimmy Bogard, [Vertical Slice Architecture](https://www.jimmybogard.com/vertical-slice-architecture/), 2018.
- Martin Fowler, [Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html), 2015: dividir el primer nivel en módulos de dominio con capas dentro.
- Spring Boot, [Testing Spring Boot Applications](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html).

## Errores comunes

### Empezar por la plantilla

Crear los cuatro paquetes vacíos, las interfaces y los mapeadores antes de saber qué hace el sistema produce estructura sin contenido. Empieza por un caso de uso y sus pruebas; los círculos aparecen cuando hay algo que poner en ellos.

### Probar el caso de uso con `@SpringBootTest`

Si para probar `PrestarLibroInteractor` se arranca la aplicación entera, se pierde la principal ventaja de la arquitectura. El interactor recibe interfaces por el constructor: basta pasarle lambdas, *fakes* y un reloj fijo.

### Fiarse de la revisión de código para la regla de dependencias

Una anotación de Spring en el interactor o un `import` de los adaptadores en una entidad pasan desapercibidos con facilidad. Una prueba de ArchUnit en la CI los detecta con fichero y línea. Comprueba de vez en cuando que la prueba falla de verdad introduciendo una violación a propósito.

### Aplicar el mismo nivel de ceremonia a todo

Pasar una consulta sin reglas por interactor, gateway, presentador y tres mapeos cuesta mucho y no protege nada. Usa los círculos donde hay reglas y porciones directas donde no.

### Concesiones sin escribir

Anotar las entidades con JPA o los interactores con `@Service` puede ser razonable, pero si no está escrito en ningún sitio, el siguiente desarrollador no sabrá si es una decisión o un error, y la regla se irá relajando sin control. Documenta la decisión y refléjala como excepción explícita en la prueba de arquitectura.

### Tomar las críticas como motivo para no separar nada

Que Clean Architecture sea excesiva para un CRUD no significa que las reglas críticas puedan vivir en el controlador. Aunque no uses los círculos completos, mantén las reglas de negocio en clases sin framework; separar fronteras después es barato si las reglas ya están aparte.

## Práctica: montar el servicio y añadir un caso de uso

**Objetivo:** compilar y probar el servicio completo, ver fallar la prueba de arquitectura y añadir el caso de uso «devolver un libro» sin tocar las entidades. Comprobada el 2026-12-05 con Spring Boot 4.2.0, Java 21 y ArchUnit 1.5.1, con Docker y la imagen `maven:3.9-eclipse-temurin-21` (no hace falta tener Java instalado).

### 1. Los ficheros

Crea un directorio `biblioteca` con esta estructura. Las clases que ya aparecen en las lecciones se copian de allí:

| Fichero | Dónde está el código |
|---|---|
| `entidades/Socio.java`, `entidades/Prestamo.java` | Lección 2 |
| `casosdeuso/PeticionPrestamo.java`, `RespuestaPrestamo.java`, `PrestarLibroInteractor.java` | Lección 2 |
| `adaptadores/web/PrestamoController.java`, `PresentadorPrestamoWeb.java`, `VistaPrestamo.java` | Lección 3 |
| `adaptadores/persistencia/SociosJdbc.java` | Lección 3 |
| `consultar/ConsultarPrestamos.java` | Lección 5 |
| `configuracion/ConfiguracionPrestamos.java` | Esta lección |
| Prueba `ArquitecturaTest` | Esta lección |

Cada fichero empieza con su `package` (por ejemplo, `package com.ejemplo.biblioteca.prestamos.entidades;`) y los `import` que necesite. El resto de ficheros:

`pom.xml`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.2.0</version>
        <relativePath/>
    </parent>
    <groupId>com.ejemplo</groupId>
    <artifactId>biblioteca</artifactId>
    <version>0.1.0</version>
    <properties>
        <java.version>21</java.version>
    </properties>
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-webmvc</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-jdbc</artifactId>
        </dependency>
        <dependency>
            <groupId>com.h2database</groupId>
            <artifactId>h2</artifactId>
            <scope>runtime</scope>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>com.tngtech.archunit</groupId>
            <artifactId>archunit-junit5</artifactId>
            <version>1.5.1</version>
            <scope>test</scope>
        </dependency>
    </dependencies>
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
        </plugins>
    </build>
</project>
```

`src/main/java/com/ejemplo/biblioteca/BibliotecaApplication.java`:

```java
package com.ejemplo.biblioteca;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class BibliotecaApplication {
    public static void main(String[] args) {
        SpringApplication.run(BibliotecaApplication.class, args);
    }
}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/entidades/SocioId.java`:

```java
package com.ejemplo.biblioteca.prestamos.entidades;

public record SocioId(long valor) {}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/entidades/Impedimento.java`:

```java
package com.ejemplo.biblioteca.prestamos.entidades;

public enum Impedimento { MULTA_PENDIENTE, LIMITE_DE_PRESTAMOS }
```

`src/main/java/com/ejemplo/biblioteca/prestamos/casosdeuso/Motivo.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

public enum Motivo { SOCIO_DESCONOCIDO, MULTA_PENDIENTE, LIMITE_DE_PRESTAMOS, EJEMPLAR_NO_DISPONIBLE }
```

`src/main/java/com/ejemplo/biblioteca/prestamos/casosdeuso/PrestarLibro.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

// Frontera de entrada (input boundary): lo que llama el controlador
public interface PrestarLibro {
    void ejecutar(PeticionPrestamo peticion, PresentadorPrestamo presentador);
}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/casosdeuso/PresentadorPrestamo.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

// Frontera de salida (output boundary): la implementa el presentador, fuera
public interface PresentadorPrestamo {
    void concedido(RespuestaPrestamo respuesta);

    void rechazado(Motivo motivo);
}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/casosdeuso/Socios.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

import com.ejemplo.biblioteca.prestamos.entidades.Socio;
import com.ejemplo.biblioteca.prestamos.entidades.SocioId;
import java.util.Optional;

// Gateway: lo que el caso de uso necesita de los datos de socios
public interface Socios {
    Optional<Socio> buscar(SocioId id);
}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/casosdeuso/Prestamos.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

import com.ejemplo.biblioteca.prestamos.entidades.Prestamo;

// Gateway: lo que el caso de uso necesita de los datos de préstamos
public interface Prestamos {
    boolean ejemplarDisponible(String isbn);

    void guardar(Prestamo prestamo);
}
```

`src/main/java/com/ejemplo/biblioteca/prestamos/adaptadores/persistencia/PrestamosJdbc.java`:

```java
package com.ejemplo.biblioteca.prestamos.adaptadores.persistencia;

import com.ejemplo.biblioteca.prestamos.casosdeuso.Prestamos;
import com.ejemplo.biblioteca.prestamos.entidades.Prestamo;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

@Repository
class PrestamosJdbc implements Prestamos {

    private final JdbcClient jdbc;

    PrestamosJdbc(JdbcClient jdbc) {
        this.jdbc = jdbc;
    }

    @Override
    public boolean ejemplarDisponible(String isbn) {
        return jdbc.sql("select disponibles from ejemplar where isbn = ?")
                .param(isbn)
                .query(Integer.class)
                .optional()
                .map(disponibles -> disponibles > 0)
                .orElse(false);
    }

    @Override
    @Transactional
    public void guardar(Prestamo prestamo) {
        jdbc.sql("insert into prestamo (socio_id, isbn, desde) values (?, ?, ?)")
                .params(prestamo.socio().valor(), prestamo.isbn(), prestamo.desde())
                .update();
        jdbc.sql("update ejemplar set disponibles = disponibles - 1 where isbn = ?").param(prestamo.isbn()).update();
        jdbc.sql("update socio set prestamos_activos = prestamos_activos + 1 where id = ?")
                .param(prestamo.socio().valor())
                .update();
    }
}
```

`src/main/resources/schema.sql`:

```sql
create table socio (
    id bigint primary key,
    nombre varchar(100) not null,
    prestamos_activos int not null,
    multa_centimos int not null
);
create table ejemplar (
    isbn varchar(20) primary key,
    disponibles int not null
);
create table prestamo (
    id bigint auto_increment primary key,
    socio_id bigint not null references socio (id),
    isbn varchar(20) not null references ejemplar (isbn),
    desde date not null
);
```

`src/main/resources/data.sql`:

```sql
insert into socio values (1, 'Ana', 0, 0), (2, 'Luis', 1, 150), (3, 'Marta', 3, 0);
insert into ejemplar values ('9780000000017', 1), ('9780000000024', 0);
```

`src/main/resources/application.properties`:

```properties
spring.application.name=biblioteca
```

`src/test/java/com/ejemplo/biblioteca/prestamos/entidades/PrestamoTest.java`:

```java
package com.ejemplo.biblioteca.prestamos.entidades;

import static org.assertj.core.api.Assertions.assertThat;

import java.time.LocalDate;
import org.junit.jupiter.api.Test;

class PrestamoTest {

    Prestamo prestamo = new Prestamo(new SocioId(1), "9780000000017", LocalDate.of(2026, 12, 1));

    @Test
    void venceALosVeintiunDias() {
        assertThat(prestamo.vence()).isEqualTo(LocalDate.of(2026, 12, 22));
    }

    @Test
    void sinMultaSiSeDevuelveElDiaQueVence() {
        assertThat(prestamo.multaCentimos(LocalDate.of(2026, 12, 22))).isZero();
    }

    @Test
    void veinteCentimosPorDiaDeRetraso() {
        assertThat(prestamo.multaCentimos(LocalDate.of(2026, 12, 25))).isEqualTo(60);
    }
}
```

`src/test/java/com/ejemplo/biblioteca/prestamos/casosdeuso/PrestarLibroInteractorTest.java`:

```java
package com.ejemplo.biblioteca.prestamos.casosdeuso;

import static org.assertj.core.api.Assertions.assertThat;

import com.ejemplo.biblioteca.prestamos.entidades.Prestamo;
import com.ejemplo.biblioteca.prestamos.entidades.Socio;
import com.ejemplo.biblioteca.prestamos.entidades.SocioId;
import java.time.Clock;
import java.time.Instant;
import java.time.LocalDate;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import org.junit.jupiter.api.Test;

// Sin Spring, sin base de datos y sin HTTP: solo Java y JUnit
class PrestarLibroInteractorTest {

    static final String ISBN = "9780000000017";
    static final Clock UNO_DE_DICIEMBRE =
            Clock.fixed(Instant.parse("2026-12-01T10:00:00Z"), ZoneId.of("Europe/Madrid"));

    Map<SocioId, Socio> socios = new HashMap<>();
    Map<String, Integer> disponibles = new HashMap<>(Map.of(ISBN, 1));
    List<Prestamo> guardados = new ArrayList<>();

    Socios sociosFalsos = id -> Optional.ofNullable(socios.get(id));
    Prestamos prestamosFalsos = new Prestamos() {
        @Override
        public boolean ejemplarDisponible(String isbn) {
            return disponibles.getOrDefault(isbn, 0) > 0;
        }

        @Override
        public void guardar(Prestamo prestamo) {
            guardados.add(prestamo);
        }
    };

    PresentadorEspia presentador = new PresentadorEspia();
    PrestarLibro prestarLibro = new PrestarLibroInteractor(sociosFalsos, prestamosFalsos, UNO_DE_DICIEMBRE);

    @Test
    void concedeElPrestamoYCalculaElVencimiento() {
        socios.put(new SocioId(1), new Socio(new SocioId(1), "Ana", 0, 0));

        prestarLibro.ejecutar(new PeticionPrestamo(1, ISBN), presentador);

        assertThat(presentador.concedido).isEqualTo(new RespuestaPrestamo("Ana", ISBN, LocalDate.of(2026, 12, 22)));
        assertThat(guardados).hasSize(1);
    }

    @Test
    void rechazaConMultaPendienteYNoGuardaNada() {
        socios.put(new SocioId(2), new Socio(new SocioId(2), "Luis", 1, 150));

        prestarLibro.ejecutar(new PeticionPrestamo(2, ISBN), presentador);

        assertThat(presentador.rechazado).isEqualTo(Motivo.MULTA_PENDIENTE);
        assertThat(guardados).isEmpty();
    }

    @Test
    void rechazaSiElSocioNoExiste() {
        prestarLibro.ejecutar(new PeticionPrestamo(99, ISBN), presentador);

        assertThat(presentador.rechazado).isEqualTo(Motivo.SOCIO_DESCONOCIDO);
    }

    static class PresentadorEspia implements PresentadorPrestamo {
        RespuestaPrestamo concedido;
        Motivo rechazado;

        @Override
        public void concedido(RespuestaPrestamo respuesta) {
            concedido = respuesta;
        }

        @Override
        public void rechazado(Motivo motivo) {
            rechazado = motivo;
        }
    }
}
```

`src/test/java/com/ejemplo/biblioteca/prestamos/adaptadores/web/PresentadorPrestamoWebTest.java`:

```java
package com.ejemplo.biblioteca.prestamos.adaptadores.web;

import static org.assertj.core.api.Assertions.assertThat;

import com.ejemplo.biblioteca.prestamos.casosdeuso.Motivo;
import com.ejemplo.biblioteca.prestamos.casosdeuso.RespuestaPrestamo;
import java.time.LocalDate;
import org.junit.jupiter.api.Test;

// El presentador se prueba sin servidor: entra un modelo de respuesta, sale un view model
class PresentadorPrestamoWebTest {

    PresentadorPrestamoWeb presentador = new PresentadorPrestamoWeb();

    @Test
    void formateaLaFechaYDevuelve201() {
        presentador.concedido(new RespuestaPrestamo("Ana", "9780000000017", LocalDate.of(2026, 12, 22)));

        assertThat(presentador.estado()).isEqualTo(201);
        assertThat(presentador.vista()).isEqualTo(new VistaPrestamo("Ana se lleva 9780000000017", "22/12/2026"));
    }

    @Test
    void socioDesconocidoEs404() {
        presentador.rechazado(Motivo.SOCIO_DESCONOCIDO);

        assertThat(presentador.estado()).isEqualTo(404);
        assertThat(presentador.vista().mensaje()).isEqualTo("No existe ese socio");
    }
}
```

`src/test/java/com/ejemplo/biblioteca/prestamos/adaptadores/web/PrestamoControllerTest.java`:

```java
package com.ejemplo.biblioteca.prestamos.adaptadores.web;

import static org.assertj.core.api.Assertions.assertThat;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Clock;
import java.time.Instant;
import java.time.ZoneId;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Primary;

@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class PrestamoControllerTest {

    @TestConfiguration
    static class RelojFijo {
        @Bean
        @Primary
        Clock relojDePrueba() {
            return Clock.fixed(Instant.parse("2026-12-01T10:00:00Z"), ZoneId.of("Europe/Madrid"));
        }
    }

    @Value("${local.server.port}")
    int puerto;

    HttpResponse<String> prestar(String json) throws Exception {
        var peticion = HttpRequest.newBuilder(URI.create("http://localhost:" + puerto + "/prestamos"))
                .header("Content-Type", "application/json")
                .POST(HttpRequest.BodyPublishers.ofString(json))
                .build();
        return HttpClient.newHttpClient().send(peticion, HttpResponse.BodyHandlers.ofString());
    }

    @Test
    void caminoCompleto() throws Exception {
        var concedido = prestar("{\"socioId\": 1, \"isbn\": \"9780000000017\"}");
        System.out.println(concedido.statusCode() + " " + concedido.body());
        assertThat(concedido.statusCode()).isEqualTo(201);
        assertThat(concedido.body()).contains("22/12/2026");

        var agotado = prestar("{\"socioId\": 1, \"isbn\": \"9780000000017\"}");
        System.out.println(agotado.statusCode() + " " + agotado.body());
        assertThat(agotado.statusCode()).isEqualTo(409);

        var desconocido = prestar("{\"socioId\": 99, \"isbn\": \"9780000000017\"}");
        System.out.println(desconocido.statusCode() + " " + desconocido.body());
        assertThat(desconocido.statusCode()).isEqualTo(404);

        var consulta = HttpClient.newHttpClient().send(
                HttpRequest.newBuilder(URI.create("http://localhost:" + puerto + "/socios/1/prestamos")).build(),
                HttpResponse.BodyHandlers.ofString());
        System.out.println(consulta.statusCode() + " " + consulta.body());
        assertThat(consulta.body()).isEqualTo("[{\"isbn\":\"9780000000017\",\"desde\":\"2026-12-01\"}]");
    }
}
```

### 2. Compilar y probar

Desde el directorio `biblioteca`:

```bash
docker run --rm -v "$PWD":/w -v "$HOME/.m2":/root/.m2 -w /w maven:3.9-eclipse-temurin-21 mvn -B test
```

Debe terminar con `Tests run: 11, Failures: 0, Errors: 0` y `BUILD SUCCESS`. Busca en la salida las cuatro líneas que imprime `PrestamoControllerTest` (201, 409, 404 y 200).

### 3. Ver fallar la regla de dependencias

1. Añade `@org.springframework.stereotype.Service` encima de `PrestarLibroInteractor` y vuelve a ejecutar. ¿Qué regla falla y qué dice?
2. Quita la anotación. En `Socio`, añade un método `String comoTexto()` que devuelva `new com.ejemplo.biblioteca.prestamos.adaptadores.web.VistaPrestamo(nombre, null).toString()`. ¿Qué regla falla ahora?
3. Deja el código como estaba.

### 4. Añadir el caso de uso «devolver un libro»

Implementa `POST /devoluciones` con el cuerpo `{"socioId": 1, "isbn": "9780000000017"}`:

1. Copia del ejemplo resuelto de la lección 2 los tipos del caso de uso (`PeticionDevolucion`, `RespuestaDevolucion`, `DevolverLibro`, `PresentadorDevolucion`, `PrestamosActivos` y `DevolverLibroInteractor`) en el paquete `casosdeuso`.
2. Añade una columna `devuelto date` (que admita nulos) a la tabla `prestamo`.
3. Implementa `PrestamosActivos` con `JdbcClient` en `adaptadores.persistencia`. Al cerrar el préstamo, marca la fecha de devolución, devuelve el ejemplar y suma la multa al socio.
4. Escribe un presentador y un controlador en `adaptadores.web`.
5. Crea el `@Bean` del nuevo interactor en `ConfiguracionPrestamos`.
6. Añade a la prueba de extremo a extremo una devolución después del primer préstamo y comprueba que, tras devolverlo, Ana puede volver a llevárselo.

Antes de empezar, responde: ¿tendrás que tocar `Socio` o `Prestamo`?

### Solución orientativa

**Paso 3.** Con `@Service` falla `centroSinFrameworks`: «Class <...PrestarLibroInteractor> is annotated with <org.springframework.stereotype.Service>». Con `VistaPrestamo` en `Socio` falla `reglaDeDependencias`, porque la capa `Entidades` accede a `Adaptadores`, que solo puede usar `Configuracion`.

**Paso 4.** No hay que tocar las entidades: `Prestamo.multaCentimos` ya tiene la regla. El esquema añade `devuelto date` a `prestamo`. El gateway:

```java
package com.ejemplo.biblioteca.prestamos.adaptadores.persistencia;

import com.ejemplo.biblioteca.prestamos.casosdeuso.PrestamosActivos;
import com.ejemplo.biblioteca.prestamos.entidades.Prestamo;
import com.ejemplo.biblioteca.prestamos.entidades.SocioId;
import java.time.LocalDate;
import java.util.Optional;
import org.springframework.jdbc.core.simple.JdbcClient;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

@Repository
class PrestamosActivosJdbc implements PrestamosActivos {

    private final JdbcClient jdbc;

    PrestamosActivosJdbc(JdbcClient jdbc) {
        this.jdbc = jdbc;
    }

    @Override
    public Optional<Prestamo> buscar(SocioId socio, String isbn) {
        return jdbc.sql("select desde from prestamo where socio_id = ? and isbn = ? and devuelto is null")
                .params(socio.valor(), isbn)
                .query(LocalDate.class)
                .optional()
                .map(desde -> new Prestamo(socio, isbn, desde));
    }

    @Override
    @Transactional
    public void cerrar(Prestamo prestamo, LocalDate devuelto, int multaCentimos) {
        jdbc.sql("update prestamo set devuelto = ? where socio_id = ? and isbn = ? and devuelto is null")
                .params(devuelto, prestamo.socio().valor(), prestamo.isbn())
                .update();
        jdbc.sql("update ejemplar set disponibles = disponibles + 1 where isbn = ?").param(prestamo.isbn()).update();
        jdbc.sql("update socio set prestamos_activos = prestamos_activos - 1, multa_centimos = multa_centimos + ? where id = ?")
                .params(multaCentimos, prestamo.socio().valor())
                .update();
    }
}
```

En `ConfiguracionPrestamos`:

```java
@Bean
DevolverLibro devolverLibro(PrestamosActivos prestamosActivos, Clock reloj) {
    return new DevolverLibroInteractor(prestamosActivos, reloj);
}
```

El presentador sigue la forma de `PresentadorPrestamoWeb`: 200 y «Devuelto … Multa: 0,00 €» si había préstamo, 404 si no. Con el reloj de la prueba fijado en el mismo día del préstamo, la multa es cero. En la ejecución de referencia, la prueba ampliada obtuvo:

```text
200 {"mensaje":"Devuelto 9780000000017. Multa: 0,00 €"}
201 {"mensaje":"Ana se lleva 9780000000017","devolverAntesDe":"22/12/2026"}
```

Las once pruebas, incluida `ArquitecturaTest`, siguieron pasando: el caso de uso nuevo respeta la regla de dependencias sin cambiar la prueba.
