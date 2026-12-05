# La regla de dependencias y los círculos

## Objetivos de aprendizaje

- **1.1** Situar Clean Architecture frente a hexagonal y cebolla, y saber qué añade.
- **1.2** Describir los cuatro círculos y qué contiene cada uno.
- **1.3** Enunciar la regla de dependencias y reconocer cuándo se viola, también con formatos de datos.
- **1.4** Explicar cómo el flujo de control sale hacia fuera mientras la dependencia apunta hacia dentro.
- **1.5** Relacionar los círculos con el nivel de las políticas.

> **Los cuatro círculos, de dentro afuera**
>
> | Círculo | Qué contiene | Idea en una línea |
> |---|---|---|
> | [Entidades](#entidades) | Reglas de negocio críticas y sus datos | Existirían aunque no hubiera software |
> | [Casos de uso](#casos-de-uso) | Reglas de la aplicación | Qué hace el sistema automatizado, paso a paso |
> | [Adaptadores de interfaz](#adaptadores-de-interfaz) | Controladores, presentadores, gateways | Convierten datos entre el dentro y el fuera |
> | [Frameworks y drivers](#frameworks-y-drivers) | Web, base de datos, servidor | Detalles: herramientas que se pueden cambiar |

## De dónde sale

En agosto de 2012, Robert C. Martin publicó en su blog el artículo «The Clean Architecture». Allí reconoce que varias arquitecturas anteriores perseguían lo mismo: la [arquitectura hexagonal](https://alistair.cockburn.us/hexagonal-architecture/) de Alistair Cockburn, la [arquitectura cebolla](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/) de Jeffrey Palermo, su propia *Screaming Architecture*, DCI (James Coplien y Trygve Reenskaug) y BCE (Ivar Jacobson). Todas separan las reglas de negocio de la interfaz y de la base de datos, y Martin las resume en un solo diagrama de círculos y una sola regla. En 2017 lo desarrolló en el libro *Clean Architecture: A Craftsman's Guide to Software Structure and Design*.

Si vienes de los temas «Arquitectura hexagonal» y «Estilos de arquitectura comparados», ya conoces la idea común: el negocio en el centro y las dependencias hacia dentro. Clean Architecture añade tres cosas que este tema desarrolla:

- **Dos círculos dentro del centro.** Separa las reglas de la **empresa** (entidades) de las reglas de la **aplicación** (casos de uso). Hexagonal no hace esa distinción.
- **Un vocabulario para el camino de vuelta.** Además del controlador que llama al caso de uso, nombra la salida: la frontera de salida, el **presentador** y el ***view model*** (lecciones 2 y 3).
- **Principios para el nivel de componentes.** Qué clases van juntas en un JAR y cómo deben depender los JAR entre sí, con métricas (lección 4).

## Los círculos

```mermaid
flowchart TB
    subgraph FD["<b>Frameworks y drivers</b>"]
        WEB["<b>Spring MVC, H2</b><br/>herramientas"]
        subgraph IA["<b>Adaptadores de interfaz</b>"]
            CTL["<b>Controlador, presentador</b><br/>gateways implementados"]
            subgraph CU["<b>Casos de uso</b>"]
                INT["<b>PrestarLibro</b><br/>reglas de la aplicación"]
                subgraph EN["<b>Entidades</b>"]
                    SOC["<b>Socio, Prestamo</b><br/>reglas críticas"]
                end
            end
        end
    end
    class WEB servicio
    class CTL componente
    class INT proceso
    class SOC idea
    class SOC foco
```

```nodos
FD:
  concepto: frameworks-y-drivers
WEB:
  titulo: Herramientas concretas
  texto: En el ejemplo del tema, Spring MVC sirve la web y H2 guarda los datos. Casi todo aquí es configuración y pegamento.
IA:
  concepto: adaptadores-de-interfaz
CTL:
  titulo: Controlador, presentador y gateways
  texto: Traducen entre lo que conviene al caso de uso (datos simples) y lo que conviene a la web o a la base de datos (JSON, filas, SQL).
  seccion: 43-arquitectura-limpia/03-fronteras-y-adaptadores
CU:
  concepto: caso-de-uso
INT:
  titulo: El caso de uso PrestarLibro
  texto: Comprueba que el socio existe, pide a la entidad que decida si puede llevarse el libro, guarda el préstamo y entrega el resultado.
  seccion: 43-arquitectura-limpia/02-entidades-y-casos-de-uso
EN:
  concepto: entidades
SOC:
  titulo: Socio y Prestamo
  texto: Reglas que la biblioteca aplicaría igual con fichas de papel, como el plazo de 21 días o la multa por retraso. Son lo más estable y lo más protegido.
  seccion: 43-arquitectura-limpia/02-entidades-y-casos-de-uso#reglas-de-la-empresa-y-reglas-de-la-aplicación
```

El ejemplo que recorre todo el tema es el **préstamo de libros de una biblioteca**: un socio pide un libro, el sistema comprueba si puede llevárselo, registra el préstamo y le dice hasta cuándo lo tiene.

### Entidades

Las **entidades** contienen las reglas de negocio críticas: las que la empresa aplicaría aunque no tuviera ordenadores. En la biblioteca, «un préstamo dura 21 días» y «cada día de retraso cuesta 20 céntimos» son reglas de entidad. Pueden ser objetos con métodos o estructuras de datos con funciones; lo que las define es que **no saben nada de ninguna aplicación concreta**. Las podría reutilizar otra aplicación de la misma empresa (el quiosco de autoservicio, la web de socios).

### Casos de uso

Los **casos de uso** contienen las reglas de la aplicación: qué hace **este** sistema automatizado y en qué orden. «Para prestar, busca al socio, pregunta a la entidad si puede llevarse el libro, comprueba que queda un ejemplar, guarda y devuelve la fecha de vencimiento» es un caso de uso. Un cambio en un caso de uso no debe afectar a las entidades, y un cambio en la web o en la base de datos no debe afectar a los casos de uso.

### Adaptadores de interfaz

Los **adaptadores de interfaz** convierten los datos entre el formato que conviene a los casos de uso y el que conviene a lo de fuera. Aquí viven los controladores, los presentadores, los *view models* y las implementaciones de los gateways (el código que sabe SQL). Ningún código de los círculos interiores sabe nada de la base de datos ni de la web.

### Frameworks y drivers

El círculo exterior son las **herramientas**: el framework web, la base de datos, el servidor de aplicaciones. Apenas se escribe código propio aquí, solo configuración y pegamento. Martin los llama **detalles**: importantes para que el sistema funcione, pero no para las reglas de negocio.

Los cuatro círculos son **un esquema, no una norma**. El artículo admite que puede hacer falta alguno más; lo que no cambia es la regla de dependencias.

## La regla de dependencias

**Las dependencias del código fuente solo pueden apuntar hacia dentro.** Nada de un círculo interior puede nombrar algo declarado en uno exterior: ni una clase, ni una función, ni una variable, ni **un formato de datos** generado por un framework de fuera.

| Código del caso de uso | ¿Cumple la regla? | Por qué |
|---|---|---|
| `import ...entidades.Socio;` | Sí | Apunta hacia dentro |
| `import ...adaptadores.web.VistaPrestamo;` | No | Nombra una clase de un círculo exterior |
| `@Service` de Spring en el interactor | No | Depende del framework, el círculo más exterior |
| Recibe un `ResultSet` de JDBC o un `JsonNode` | No | Es un formato de datos de fuera, aunque no se importe ninguna clase propia |
| `import java.time.LocalDate;` | Sí | Es un tipo de valor del lenguaje, no un círculo de la aplicación |

Las dos últimas filas merecen una aclaración, porque `ResultSet` y `LocalDate` vienen los dos con el JDK. La regla habla de **los círculos de tu sistema**: depender de los tipos de valor y las utilidades del lenguaje (fechas, colecciones, `Optional`) es inevitable y no ata el negocio a nada que vayas a cambiar. En cambio, las partes de la biblioteca estándar que son la puerta a un detalle, como JDBC (`java.sql`), sí lo atan: un `ResultSet` trae los nombres de las columnas de la base de datos.

¿Por qué tanto empeño? Porque **lo que cambia por motivos técnicos queda fuera** de lo que cambia por motivos de negocio. Si mañana la web pasa de Spring MVC a una cola de mensajes, o la base de datos de H2 a PostgreSQL, ninguna línea de los dos círculos interiores se toca, y sus pruebas siguen pasando sin arrancar nada.

## El flujo de control va hacia fuera

Aquí aparece una paradoja. Cuando llega una petición, la ejecución va **de fuera hacia dentro y vuelve a salir**: el controlador llama al caso de uso, y el caso de uso tiene que entregar el resultado a un presentador, que está **fuera**. Si el caso de uso llamara directamente al presentador, lo nombraría, y violaría la regla.

La salida es la **inversión de dependencias**, el principio que viste en «Principios SOLID». El caso de uso declara en su propio círculo una interfaz con lo que necesita (la **frontera de salida**) y el presentador, fuera, la implementa:

```java
// Círculo de casos de uso: declara sus dos fronteras
interface PrestarLibro { void ejecutar(String isbn, PresentadorPrestamo presentador); }
interface PresentadorPrestamo { void concedido(String isbn, LocalDate vence); }

final class PrestarLibroInteractor implements PrestarLibro {
    public void ejecutar(String isbn, PresentadorPrestamo presentador) {
        System.out.println("2. interactor: decide");
        presentador.concedido(isbn, LocalDate.of(2026, 12, 22));
        System.out.println("4. interactor: termina");
    }
}

// Círculo de adaptadores: depende de las interfaces de dentro
final class PresentadorTexto implements PresentadorPrestamo {
    public void concedido(String isbn, LocalDate vence) {
        System.out.println("3. presentador: " + isbn + " hasta " + vence);
    }
}
```

Con un `main` que hace de controlador (imprime `1.` y llama a `ejecutar`), la salida es:

```text
1. controlador: recibe la petición
2. interactor: decide
3. presentador: 9780000000017 hasta 2026-12-22
4. interactor: termina
```

El control pasa por el presentador (paso 3), que está fuera, pero el código del interactor **no lo nombra**: solo conoce `PresentadorPrestamo`, que es suyo.

```mermaid
flowchart LR
    CTL["<b>Controlador</b><br/>adaptador"]
    subgraph CU["<b>Círculo de casos de uso</b>"]
        FE["<b>PrestarLibro</b><br/>frontera de entrada"]
        INT["<b>Interactor</b>"]
        FS["<b>PresentadorPrestamo</b><br/>frontera de salida"]
    end
    PRE["<b>Presentador</b><br/>adaptador"]
    CTL -->|"usa"| FE
    INT -->|"implementa"| FE
    INT -->|"usa"| FS
    PRE -->|"implementa"| FS
    class CTL,PRE componente
    class FE,FS idea
    class INT proceso
    class FS foco
```

```nodos
CTL:
  concepto: controlador
CU:
  concepto: caso-de-uso
FE:
  concepto: frontera-de-entrada
INT:
  concepto: interactor
FS:
  concepto: frontera-de-salida
  texto: El caso de uso la declara y la usa; el presentador la implementa. Gracias a ella, el control sale hacia fuera sin que la dependencia salga.
PRE:
  concepto: presentador
```

Todas las flechas del diagrama son **dependencias de código** y todas entran en el círculo de casos de uso, aunque en ejecución el control salga hacia el presentador. Es la misma técnica que ya usa hexagonal con los puertos de salida; Clean Architecture la aplica también a la **respuesta**.

## Nivel: por qué las entidades están en el centro

En el libro, Martin llama **política** a cada regla que transforma entradas en salidas, y define el **nivel** de una política como su distancia a las entradas y salidas del sistema. Leer el JSON de la petición es de bajo nivel (está pegado a la entrada); calcular la multa es de alto nivel (no sabe de dónde vienen los datos ni adónde van).

La regla de dependencias, dicha de otra forma: **el código de bajo nivel depende del de alto nivel, nunca al revés**. Las políticas de más alto nivel son también las que cambian por motivos de negocio, más despacio y con más cuidado; las de bajo nivel cambian por motivos técnicos y más a menudo. Separarlas así evita que un cambio técnico obligue a tocar, recompilar y volver a probar el negocio.

| Situación | Qué hacer |
|---|---|
| Una clase interior necesita algo que vive fuera (enviar un aviso, leer un dato) | Declara una interfaz en el círculo interior y que la implemente un adaptador |
| Una clase interior recibe un tipo de un framework (`HttpServletRequest`, `ResultSet`) | Convierte en el adaptador a una estructura simple propia |
| Dudas de si una clase es entidad o caso de uso | Pregúntate si la regla existiría sin el sistema; si sí, es entidad (lección 2) |
| El sistema es un CRUD sin reglas | Puede que no compense; mira la lección 6 |

## Puntos clave

- Clean Architecture (Martin, 2012; libro de 2017) unifica hexagonal, cebolla, *Screaming Architecture*, DCI y BCE en un diagrama de círculos.
- De dentro afuera: entidades, casos de uso, adaptadores de interfaz, y frameworks y drivers. Son un esquema; puede haber más círculos.
- Regla de dependencias: el código fuente solo apunta hacia dentro, y eso incluye no usar dentro formatos de datos de fuera.
- Los tipos de valor del lenguaje (fechas, colecciones) no cuentan como círculo exterior; los frameworks y las API que dan acceso a un detalle (JDBC) sí.
- El flujo de control sale hacia el presentador gracias a una frontera de salida declarada dentro (inversión de dependencias).
- Lo que añade sobre hexagonal: separar reglas de la empresa y de la aplicación, el camino de vuelta con presentadores y los principios de componentes.
- El nivel de una política es su distancia a la entrada y la salida; lo de bajo nivel depende de lo de alto nivel.

## Referencias

- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html), 13 de agosto de 2012 (consultado el 2026-12-05).
- Robert C. Martin, [*Clean Architecture: A Craftsman's Guide to Software Structure and Design*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), Prentice Hall, 2017; capítulos 19 («Policy and Level») y 22 («The Clean Architecture») (consultado el 2026-12-05).
- Alistair Cockburn, [Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/).
- Jeffrey Palermo, [The Onion Architecture, part 1](https://jeffreypalermo.com/2008/07/the-onion-architecture-part-1/), 2008.

## Errores comunes

### Confundir el flujo de control con la dependencia

«El caso de uso llama al presentador, así que depende de él.» En ejecución lo llama, pero en el código solo nombra una interfaz suya. La regla de dependencias habla del **código fuente** (qué se importa, qué se nombra), no de quién llama a quién en tiempo de ejecución. Para comprobarla, mira los `import`, no la traza de llamadas.

### Creer que la regla solo prohíbe importar clases propias

Recibir un `ResultSet`, un `JsonNode` o un `HttpServletRequest` en un caso de uso viola la regla aunque no se importe ninguna clase del propio equipo. Son formatos de datos de un círculo exterior. El adaptador los convierte en una estructura simple antes de cruzar.

### Tomar los cuatro círculos como una lista cerrada

El artículo dice expresamente que los círculos son un esquema y que puede haber más (por ejemplo, separar servicios de dominio dentro de las entidades). Lo que no es negociable es la regla de dependencias. Tampoco es obligatorio tener cuatro paquetes con esos nombres: lo que define la arquitectura son las dependencias.

### Pensar que «dentro» significa «sin ninguna dependencia»

Las entidades y los casos de uso dependen del lenguaje y de su biblioteca estándar (`LocalDate`, `Optional`, colecciones). Eso no viola nada. Lo que se evita es depender de lo que cambia por motivos técnicos: frameworks, bases de datos, protocolos, interfaces de usuario.

### Ver Clean Architecture como algo distinto de hexagonal

No compiten. Martin la presenta como una síntesis de hexagonal, cebolla y otras. Si ya aplicas puertos y adaptadores, lo que Clean Architecture añade es la separación entre entidades y casos de uso, el camino de salida con presentadores y los principios de componentes; no tienes que tirar nada.
