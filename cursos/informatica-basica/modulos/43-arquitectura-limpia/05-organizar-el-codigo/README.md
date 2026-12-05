# Organizar el código

## Objetivos de aprendizaje

- **5.1** Explicar la idea de *Screaming Architecture* y reconocer una estructura que solo grita el framework.
- **5.2** Comparar la organización por capas, por funcionalidad, por puertos y adaptadores y por componente.
- **5.3** Hacer que el compilador o las pruebas impidan saltarse las fronteras.
- **5.4** Explicar las porciones verticales y decidir cuándo encajan mejor que los círculos.
- **5.5** Tratar la base de datos, la web, los frameworks y el `main` como detalles que se enchufan al núcleo.

> **Cuatro formas de organizar los paquetes, y una alternativa**
>
> | Organización | Qué problema resuelve | Idea en una línea |
> |---|---|---|
> | [Por capas](#por-capas) | Empezar con una estructura conocida | Un paquete por papel técnico |
> | [Por funcionalidad](#por-funcionalidad) | Que la estructura muestre el negocio | Un paquete por concepto de negocio |
> | [Puertos y adaptadores](#puertos-y-adaptadores) | Separar el núcleo de la tecnología | Dentro y fuera, con dependencias hacia dentro |
> | [Por componente](#por-componente) | Que el compilador haga cumplir las fronteras | Una interfaz pública y todo lo demás oculto |
> | [Porciones verticales](#porciones-verticales) | Que cada petición evolucione por separado | Una porción por petición, con su propio diseño |

## Una arquitectura que grita

En 2011, antes del artículo de los círculos, Martin publicó «Screaming Architecture». Su argumento: igual que los planos de una casa o de una biblioteca dicen a primera vista qué edificio son, la estructura de primer nivel de un proyecto debería decir **de qué trata el sistema**, no con qué está hecho.

```text
Grita el framework                  Grita el negocio
src/main/java/.../                  src/main/java/.../
├── controllers/                    ├── prestamos/
├── services/                       ├── socios/
├── repositories/                   ├── catalogo/
└── entities/                       └── multas/
```

A la izquierda, cualquier aplicación de Spring tiene esa forma: no se sabe si es una biblioteca o una tienda. A la derecha, se ve de qué trata antes de abrir un fichero. Martin añade que los frameworks son **herramientas**, no formas de vida: se usan, pero sin dejar que dicten la estructura, y la arquitectura debe permitir probar los casos de uso sin ellos.

## Cuatro formas de organizar los paquetes

El capítulo 34 del libro, «The Missing Chapter», lo firma Simon Brown, que publicó una versión del mismo material en su web. Compara cuatro formas de organizar los paquetes; aquí se aplican a la biblioteca.

### Por capas

```text
web/         PrestamoController
servicio/    ServicioPrestamos
datos/       PrestamosRepositorio
```

Es la forma más conocida y la más sencilla para empezar. Pero no grita el negocio y, como todas las clases son `public`, nada impide que el controlador use el repositorio directamente y se salte el servicio. El tema «Estilos de arquitectura comparados» explica esta organización y sus problemas.

### Por funcionalidad

```text
prestamos/   PrestamoController, ServicioPrestamos, PrestamosRepositorio
socios/      SocioController, ServicioSocios, SociosRepositorio
```

Las clases de un mismo concepto de negocio están juntas: grita el negocio y un cambio en los préstamos toca un solo paquete (CCP, lección 4). Dentro de cada funcionalidad, sin embargo, las capas siguen mezcladas y sin fronteras comprobables.

### Puertos y adaptadores

```text
prestamos/
├── dominio/          Prestamo, Socio, Prestamos (interfaz)
└── infraestructura/  PrestamoController, PrestamosJdbc
```

Separa el dentro del fuera, con las dependencias hacia dentro. Es la organización del tema «Arquitectura hexagonal» y, con un círculo más (casos de uso), la de este tema. Brown recomienda nombrar el dominio con el lenguaje del negocio (`Prestamos`, no `PrestamosRepositorio`).

### Por componente

```text
prestamos/
├── Prestamos.java              public: lo único visible
├── ServicioPrestamos.java      sin public
└── PrestamosEnMemoria.java     sin public
web/
└── Controlador.java            solo puede usar Prestamos
```

Es la propuesta de Brown: agrupar en un paquete toda la responsabilidad de un componente de grano grueso, lógica y persistencia incluidas, con **una sola interfaz pública**. El resto de las clases no llevan `public`, así que son visibles solo dentro del paquete:

```java
// Lo único público del componente
public interface Prestamos {
    LocalDate prestar(long socioId, String isbn);

    static Prestamos crear() {
        return new ServicioPrestamos(new PrestamosEnMemoria());
    }
}

// Sin «public»: solo visible dentro del paquete
class ServicioPrestamos implements Prestamos { /* ... */ }
```

Si alguien intenta el atajo desde la web, **no compila**. Es la salida real de `javac` (Java 21) con una clase `Atajo` en el paquete `web`:

```text
src/biblioteca/web/Atajo.java:3: error: PrestamosEnMemoria is not public in biblioteca.prestamos; cannot be accessed from outside package
import biblioteca.prestamos.PrestamosEnMemoria;
                           ^
```

La idea de fondo de Brown es que **la organización no basta si todo es `public`**: con todas las clases públicas, las cuatro organizaciones son solo carpetas distintas y cualquier clase puede usar cualquier otra. Las fronteras se cumplen cuando algo las hace cumplir.

### Comparación

| Organización | Grita el negocio | Frontera que se comprueba sola | Coste |
|---|---|---|---|
| Por capas | No | Ninguna | Bajo |
| Por funcionalidad | Sí | Ninguna | Bajo |
| Puertos y adaptadores | Sí, si el primer nivel es por funcionalidad | Con pruebas de arquitectura (ArchUnit) | Medio |
| Por componente | Sí | El compilador, con la visibilidad de paquete | Medio; los paquetes crecen |

## Hacer cumplir las fronteras

Hay tres mecanismos, de más a menos automático:

| Mecanismo | Qué comprueba | Limitación |
|---|---|---|
| Visibilidad de paquete (sin `public`) | Que nadie de fuera use una clase oculta | Solo funciona dentro de un paquete; los subpaquetes ya son «fuera» |
| Módulos (JAR separados de Maven o Gradle, o módulos de Java) | Que un JAR no use lo que no declara como dependencia | Más configuración y más tiempo de compilación |
| Pruebas de arquitectura (ArchUnit) | Cualquier regla sobre paquetes, anotaciones o ciclos | Falla en las pruebas, no al compilar |

El caso de la lección 6 usa ArchUnit, porque los cuatro círculos son subpaquetes y la visibilidad de paquete no los protege. El tema «Estilos de arquitectura comparados» muestra además Spring Modulith para comprobar módulos de negocio.

## Porciones verticales

En 2018, Jimmy Bogard propuso la ***Vertical Slice Architecture*** como respuesta a las arquitecturas por capas, cebolla y limpia. Su crítica: obligan a que cada petición pase por las mismas capas y abstracciones (controlador, servicio, repositorio, interfaces, *mocks*), aunque la mayoría de las peticiones no lo necesiten. Su propuesta:

- organizar el código **por petición**: cada porción contiene todo lo que necesita, de la entrada a los datos;
- **poco acoplamiento entre porciones y mucho dentro de cada una**, porque lo que cambia junto es una petición;
- que **cada porción elija su diseño**: una consulta puede ir directa a SQL, y un comando con reglas complejas puede usar un modelo de dominio rico.

El propio Bogard avisa de que exige un equipo que sepa reconocer cuándo una porción ha crecido y refactorizarla.

El caso del tema mezcla las dos ideas. Prestar un libro tiene reglas y pasa por los círculos; consultar los préstamos de un socio no tiene ninguna regla, así que es una porción de solo lectura sin interactor ni gateway:

```java
// Una porción vertical de solo lectura: sin reglas de negocio, sin interactor ni gateway
@RestController
class ConsultarPrestamos {

    record PrestamoActivo(String isbn, LocalDate desde) {}

    private final JdbcClient jdbc;

    ConsultarPrestamos(JdbcClient jdbc) {
        this.jdbc = jdbc;
    }

    @GetMapping("/socios/{id}/prestamos")
    List<PrestamoActivo> consultar(@PathVariable long id) {
        return jdbc.sql("select isbn, desde from prestamo where socio_id = ? order by desde")
                .param(id)
                .query(PrestamoActivo.class)
                .list();
    }
}
```

Tras prestar un libro a Ana, `GET /socios/1/prestamos` devuelve `[{"isbn":"9780000000017","desde":"2026-12-01"}]`.

| Situación | Opción |
|---|---|
| Muchas peticiones comparten reglas críticas ricas | Círculos de Clean Architecture con un núcleo de entidades común |
| Peticiones muy distintas, la mayoría de lectura o CRUD | Porciones verticales |
| Un sistema con las dos cosas | Círculos para los comandos con reglas, porciones directas para las consultas |
| El equipo aún no domina la refactorización | Una estructura común más guiada; las porciones libres pueden degenerar en código duplicado |

## Los detalles se enchufan al núcleo

En la parte VI del libro, Martin dedica un capítulo a cada detalle:

- **La base de datos es un detalle.** El modelo de datos importa, pero la tecnología que lo guarda (relacional, documentos, ficheros) es un mecanismo para mover datos entre el disco y la memoria. Las reglas de negocio no deberían saber cuál es.
- **La web es un detalle.** Es un mecanismo de entrada y salida, como lo fue la consola o lo será otra interfaz. Las reglas no deberían cambiar si cambia.
- **Los frameworks son detalles.** El autor de un framework no conoce tu negocio; te pide que heredes de sus clases y anotes tu código, y ese acoplamiento va en un solo sentido. Úsalos en los círculos exteriores, sin dejar que entren en el núcleo.

```mermaid
flowchart LR
    WEB["<b>Web</b><br/>Spring MVC"]
    BD["<b>Base de datos</b><br/>JDBC y H2"]
    MAIN["<b>Main</b><br/>configuración"]
    subgraph NUC["<b>Núcleo</b>"]
        CU["<b>Casos de uso</b>"]
        EN["<b>Entidades</b>"]
    end
    WEB -->|"usa"| CU
    BD -->|"implementa gateways"| CU
    MAIN -->|"crea y conecta"| CU
    CU --> EN
    class WEB,BD,MAIN componente
    class CU proceso
    class EN idea
    class CU foco
```

```nodos
WEB:
  titulo: La web como plugin
  texto: El controlador y el presentador se enchufan al caso de uso a través de sus fronteras. Cambiar Spring MVC por otro mecanismo no toca el núcleo.
BD:
  titulo: La base de datos como plugin
  texto: Las clases JDBC implementan los gateways que declara el caso de uso. Se pueden sustituir por otras en memoria en las pruebas.
MAIN:
  concepto: componente-main
NUC:
  concepto: arquitectura-de-plugins
  titulo: El núcleo
  texto: No conoce a ninguno de sus plugins. Todas las flechas entran.
CU:
  concepto: caso-de-uso
EN:
  concepto: entidades
```

Incluso el **componente `Main`** es un plugin: es el más sucio y de más bajo nivel, el que crea los adaptadores, los conecta con los casos de uso y entrega el control. Se podría tener un `Main` para desarrollo y otro para producción. En Spring Boot, ese papel lo hacen la clase con `@SpringBootApplication` y las clases `@Configuration`, como la raíz de composición que explica el tema «Arquitectura hexagonal».

Tratar los detalles como plugins permite **retrasar las decisiones** sobre ellos: se puede escribir y probar el caso de uso con gateways en memoria antes de elegir la base de datos.

## Puntos clave

- La estructura de primer nivel debe gritar el negocio (préstamos, socios), no el framework (controllers, services).
- Por capas es sencillo pero no grita; por funcionalidad grita pero no protege; puertos y adaptadores separa dentro y fuera; por componente deja una sola interfaz pública.
- Si todo es `public`, cualquier organización es solo un conjunto de carpetas: las fronteras hay que hacerlas cumplir.
- Visibilidad de paquete (el compilador), módulos (el sistema de construcción) o ArchUnit (las pruebas).
- Las porciones verticales organizan por petición y dejan que cada una elija su diseño; encajan con peticiones muy distintas y poca lógica compartida.
- Se pueden mezclar: círculos para los comandos con reglas, porciones directas para las consultas.
- La base de datos, la web, los frameworks y el `main` son detalles que se enchufan al núcleo.

## Referencias

- Robert C. Martin, [Screaming Architecture](https://blog.cleancoder.com/uncle-bob/2011/09/30/Screaming-Architecture.html), 30 de septiembre de 2011 (consultado el 2026-12-05).
- Robert C. Martin, [*Clean Architecture*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), 2017; capítulos 21 («Screaming Architecture»), 26 («The Main Component»), 30 a 32 (la base de datos, la web y los frameworks como detalles) y 34 («The Missing Chapter», de Simon Brown) (consultado el 2026-12-05).
- Simon Brown, [Modular monolith and «package by component»](https://simonbrown.je/modular-monolith/): las cuatro organizaciones y la visibilidad de paquete; indica que una versión se publicó como «The missing chapter» en *Clean Architecture* (consultado el 2026-12-05).
- Jimmy Bogard, [Vertical Slice Architecture](https://www.jimmybogard.com/vertical-slice-architecture/), 19 de abril de 2018 (consultado el 2026-12-05).
- ArchUnit, [User Guide](https://www.archunit.org/userguide/html/000_Index.html).

## Errores comunes

### Paquetes con los nombres de los círculos en el primer nivel

`entidades/`, `casosdeuso/`, `adaptadores/` y `frameworks/` en la raíz del proyecto es una organización por capas con otros nombres: grita la arquitectura, no el negocio. Pon primero el concepto de negocio (`prestamos/`) y, dentro, los círculos.

### Creer que la estructura de carpetas ya es la arquitectura

Si todas las clases son `public`, el controlador puede usar el gateway JDBC aunque esté en otra carpeta, y nadie se entera hasta la revisión de código. Las fronteras se cumplen con visibilidad de paquete, módulos o pruebas de arquitectura.

### Esperar que la visibilidad de paquete proteja los subpaquetes

En Java, `prestamos.casosdeuso` y `prestamos.adaptadores` son paquetes distintos sin relación especial: una clase sin `public` en uno no es visible desde el otro. Si los círculos son subpaquetes, las clases que cruzan de uno a otro tienen que ser públicas, y la regla de dependencias necesita otra protección (ArchUnit, módulos).

### Usar porciones verticales para copiar y pegar

«Cada porción es independiente» no significa duplicar en cada una la regla de la multa. Las reglas críticas compartidas siguen en un único sitio; lo que cada porción decide es cómo organiza su propio camino de la entrada a los datos.

### Dejar que el framework dicte la forma del núcleo

Heredar de clases del framework o anotar las entidades para que el framework las encuentre es cómodo al principio y difícil de deshacer después. Los frameworks se usan en los círculos exteriores; el núcleo se escribe en Java normal.

### Elegir la base de datos antes de tener un caso de uso

Tratar la base de datos como un detalle permite escribir y probar los casos de uso con gateways en memoria y decidir la tecnología cuando se conozca mejor el problema. Empezar por el esquema suele llevar a casos de uso que reflejan tablas en lugar de operaciones de negocio.
