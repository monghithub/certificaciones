# Principios de componentes

## Objetivos de aprendizaje

- **4.1** Explicar qué es un componente y por qué sus fronteras importan tanto como las de las clases.
- **4.2** Aplicar los principios de cohesión (REP, CCP y CRP) y explicar la tensión entre ellos.
- **4.3** Detectar y romper ciclos entre componentes (ADP).
- **4.4** Calcular la inestabilidad I, la abstracción A y la distancia D, y aplicar SDP y SAP.
- **4.5** Interpretar las métricas con criterio, sin tomarlas como una nota.

> **Los seis principios de componentes**
>
> | Principio | Pregunta que responde | Idea en una línea |
> |---|---|---|
> | [REP](#rep-reutilizar-es-publicar) | ¿Qué se puede reutilizar? | Lo que se publica con versión |
> | [CCP](#ccp-cierre-común) | ¿Qué clases van juntas? | Las que cambian por el mismo motivo |
> | [CRP](#crp-reutilización-común) | ¿Qué clases van separadas? | Las que no se usan juntas |
> | [ADP](#adp-sin-ciclos) | ¿Cómo dependen los componentes? | Sin ciclos |
> | [SDP](#sdp-hacia-lo-estable) | ¿En qué dirección? | Hacia lo más estable |
> | [SAP](#sap-estable-y-abstracto) | ¿Cuánto de abstracto? | Tanto como estable |

## Qué es un componente

En el libro, un **componente** es una **unidad de despliegue**: lo más pequeño que se puede publicar como parte de un sistema. En Java es un fichero JAR (un módulo de Maven o de Gradle). Las lecciones anteriores trataban de clases y círculos; esta trata de cómo repartir esas clases en JAR y cómo deben depender los JAR entre sí.

¿Por qué importa? Porque los componentes son la unidad que **se versiona, se publica y se recompila**. Si el JAR de entidades depende del JAR web, cualquier cambio en la web obliga a publicar de nuevo las entidades y a volver a probar todo lo que depende de ellas. La regla de dependencias de la lección 1 también se aplica a los JAR.

Estos principios son anteriores a Clean Architecture: Martin los publicó en artículos de los años noventa y en *Agile Software Development: Principles, Patterns, and Practices* (2002), y el libro de 2017 los recoge en los capítulos 12 a 14.

## Cohesión: qué clases van juntas

### REP: reutilizar es publicar

El principio de equivalencia entre reutilización y publicación (*Reuse/Release Equivalence Principle*) dice que **lo que se reutiliza es lo que se publica**. Nadie reutiliza de verdad un trozo de código copiado: se reutiliza un componente con número de versión y notas de cambios, para decidir cuándo actualizar. Por eso las clases de un componente deben formar un **conjunto con sentido para publicarse junto**.

### CCP: cierre común

El principio de cierre común (*Common Closure Principle*) es la responsabilidad única aplicada a componentes: **agrupa las clases que cambian por el mismo motivo y al mismo tiempo**; separa las que cambian por motivos distintos. Si cada cambio de negocio toca un solo componente, solo ese se publica y se vuelve a probar.

### CRP: reutilización común

El principio de reutilización común (*Common Reuse Principle*) es la segregación de interfaces aplicada a componentes: **no obligues a quien usa un componente a depender de clases que no necesita**. Si un componente mezcla el cálculo de multas con un generador de informes en PDF, quien solo quiere las multas recibe una nueva versión cada vez que cambia el PDF.

### La tensión entre los tres

Los tres tiran en direcciones distintas. REP y CCP tienden a hacer componentes **más grandes** (más cosas juntas); CRP, **más pequeños**. Lo que pierdes al descuidar cada uno:

| Si descuidas | Ocurre |
|---|---|
| REP | Cuesta reutilizar: no hay un conjunto con sentido que publicar |
| CCP | Un solo cambio de negocio obliga a tocar y publicar muchos componentes |
| CRP | Se publican versiones nuevas por cambios que a muchos usuarios no les afectan |

No hay un punto fijo correcto. Martin observa que al principio de un proyecto pesa más que el desarrollo sea cómodo (CCP) y se sacrifica la reutilización; cuando otros proyectos empiezan a usar sus componentes, el equilibrio se desplaza hacia REP y CRP. **La partición en componentes cambia con la vida del proyecto.**

## Acoplamiento: cómo dependen los componentes

### ADP: sin ciclos

El principio de dependencias acíclicas (*Acyclic Dependencies Principle*): **el grafo de dependencias entre componentes no debe tener ciclos**. Con un ciclo, los componentes implicados se convierten en uno solo a efectos prácticos: no se pueden publicar, probar ni compilar por separado, y un cambio en cualquiera obliga a volver a probar todos.

Hay dos formas de romper un ciclo:

1. **Inversión de dependencias.** Se declara una interfaz en el componente que la necesita y el otro la implementa. La flecha que cerraba el ciclo cambia de sentido.
2. **Un componente nuevo.** Se saca a un tercer componente lo que los dos necesitan, y ambos dependen de él.

El ejemplo resuelto de esta lección rompe un ciclo real entre `prestamos` y `avisos` y lo comprueba con ArchUnit.

### SDP: hacia lo estable

Un componente es **estable** cuando cuesta cambiarlo, y cuesta porque muchos dependen de él. Martin lo mide con dos recuentos de clases:

- ***Fan-in***: clases de fuera que dependen de alguna clase de dentro (dependencias entrantes).
- ***Fan-out***: clases de dentro que dependen de alguna clase de fuera (dependencias salientes).

```text
I = Fan-out / (Fan-in + Fan-out)        I entre 0 (máximamente estable) y 1 (máximamente inestable)
```

El principio de dependencias estables (*Stable Dependencies Principle*): **depende en la dirección de la estabilidad**, es decir, cada componente debe depender de componentes con una I **menor** que la suya. Si un componente estable depende de uno inestable, lo que debía cambiar con facilidad queda frenado por quienes dependen del estable.

### SAP: estable y abstracto

Si lo estable no se puede cambiar fácilmente, ¿cómo evoluciona? Extendiéndolo, como pide el principio abierto/cerrado. Por eso el principio de abstracciones estables (*Stable Abstractions Principle*) pide que **un componente sea tan abstracto como estable**. Se mide con:

```text
A = Na / Nc            Na: interfaces y clases abstractas; Nc: total de clases del componente
D = |A + I − 1|        distancia a la secuencia principal, entre 0 y 1
```

En un gráfico con A en vertical e I en horizontal, la **secuencia principal** es la recta que une (I = 0, A = 1) con (I = 1, A = 0). Un componente sobre ella (D = 0) es tan abstracto como estable. Lejos de ella hay dos zonas que evitar:

- **Zona de dolor** (cerca de I = 0, A = 0): concreto y estable. Muchos dependen de él y no se puede extender sin cambiarlo. Un esquema de base de datos que todo el mundo usa es el ejemplo típico.
- **Zona de inutilidad** (cerca de I = 1, A = 1): abstracto y sin nadie que dependa de él. Interfaces que se quedaron sin uso.

## Cálculo resuelto con el ejemplo del tema

El caso de la lección 6 tiene cinco componentes (aquí, paquetes que podrían ser JAR), sin contar la porción de consulta de la lección 5, que no depende de ningún otro paquete del sistema ni tiene a nadie que dependa de ella. Se contaron sus clases y dependencias, y un programa de Java de un solo fichero (`Metricas.java`, en la práctica) dio el mismo resultado que el cálculo a mano:

| Componente | Nc | Na | Fan-in | Fan-out | I | A | D |
|---|---|---|---|---|---|---|---|
| entidades | 4 | 0 | 5 | 0 | 0 | 0 | 1 |
| casosdeuso | 8 | 4 | 5 | 3 | 3/8 = 0,375 | 4/8 = 0,5 | 0,125 |
| web | 3 | 0 | 0 | 2 | 1 | 0 | 0 |
| persistencia | 2 | 0 | 0 | 2 | 1 | 0 | 0 |
| configuracion | 1 | 0 | 0 | 1 | 1 | 0 | 0 |

Paso a paso para `casosdeuso`:

1. **Clases.** `PrestarLibro`, `PresentadorPrestamo`, `Socios` y `Prestamos` son interfaces (Na = 4). Con `PeticionPrestamo`, `RespuestaPrestamo`, `Motivo` y `PrestarLibroInteractor`, Nc = 8. A = 4/8 = 0,5.
2. ***Fan-out*.** Clases de dentro que usan algo de fuera: `Socios` (usa `Socio`), `Prestamos` (usa `Prestamo`) y el interactor. Son 3.
3. ***Fan-in*.** Clases de fuera que usan algo de dentro: el controlador, el presentador web, `SociosJdbc`, `PrestamosJdbc` y la configuración. Son 5.
4. **I** = 3 / (5 + 3) = 0,375. **D** = |0,5 + 0,375 − 1| = 0,125: muy cerca de la secuencia principal.

```mermaid
flowchart LR
    WEB["<b>web</b><br/>I = 1"]
    PER["<b>persistencia</b><br/>I = 1"]
    CFG["<b>configuracion</b><br/>I = 1"]
    CU["<b>casosdeuso</b><br/>I = 0,375, A = 0,5"]
    ENT["<b>entidades</b><br/>I = 0, A = 0"]
    WEB --> CU
    PER --> CU
    PER --> ENT
    CFG --> CU
    CU --> ENT
    class WEB,PER,CFG componente
    class CU proceso
    class ENT idea
    class CU,ENT foco
```

```nodos
WEB:
  titulo: web (I = 1)
  texto: Nadie depende de ella (Spring la encuentra por escaneo) y ella depende de casosdeuso. Máximamente inestable, como corresponde a un detalle que debe poder cambiar con facilidad.
PER:
  titulo: persistencia (I = 1)
  texto: Implementa los gateways de casosdeuso y crea entidades. Inestable y concreta, sobre la secuencia principal.
CFG:
  concepto: componente-main
  texto: El componente más sucio. Crea el interactor y lo conecta; nadie depende de él.
CU:
  titulo: casosdeuso (I = 0,375, A = 0,5)
  texto: Medio estable y medio abstracto, D = 0,125. La mitad de sus clases son interfaces (fronteras y gateways), que es lo que permite a los de fuera depender de él sin frenarlo.
ENT:
  titulo: entidades (I = 0, A = 0)
  texto: Todos dependen de ellas y ellas de nadie, y son concretas. D = 1, en la zona de dolor, pero es aceptable si cambian poco. Ver la interpretación más abajo.
  seccion: 43-arquitectura-limpia/04-principios-de-componentes#interpretar-las-métricas-con-criterio
```

**SDP se cumple:** todas las flechas van hacia una I menor (de 1 a 0,375 y a 0; de 0,375 a 0).

## Interpretar las métricas con criterio

El cálculo deja a `entidades` en D = 1, la zona de dolor. ¿Está mal el diseño? No necesariamente. La zona de dolor duele cuando el componente es **volátil**, es decir, cuando cambia a menudo: entonces cada cambio arrastra a todos los que dependen de él. Martin pone como ejemplo de lo contrario una biblioteca concreta muy usada que casi nunca cambia, como la clase `String`: vive en la zona de dolor sin hacer daño.

Las entidades de la biblioteca cambian cuando cambian sus reglas (el plazo, la multa), que es poco frecuente, y cuando cambian **deben** afectar a los casos de uso. Hacerlas abstractas (interfaces de `Socio` y `Prestamo`) añadiría indirección sin beneficio. La métrica sirve para **hacer la pregunta**, no para responderla.

| Resultado | Pregunta que conviene hacerse | Opción si la respuesta es «sí» |
|---|---|---|
| D alto, cerca de (0, 0) | ¿Cambia a menudo? | Extraer interfaces o partirlo, para que quienes dependen de él no cambien con él |
| D alto, cerca de (1, 1) | ¿Alguien usa estas abstracciones? | Borrar las interfaces sin uso o hacerlas concretas |
| Una flecha va hacia una I mayor (viola SDP) | ¿El componente estable debe cambiar al ritmo del inestable? | Invertir la dependencia con una interfaz en el estable |
| Un ciclo | ¿Se pueden publicar por separado? | Romperlo con inversión de dependencias o con un componente nuevo |

## Puntos clave

- Un componente es una unidad de despliegue (un JAR); sus fronteras deciden qué se publica y se recompila junto.
- Cohesión: REP (lo reutilizado es lo publicado), CCP (juntas las que cambian juntas), CRP (separadas las que no se usan juntas). Tiran en sentidos opuestos y el equilibrio cambia con la vida del proyecto.
- ADP: sin ciclos entre componentes; se rompen con inversión de dependencias o con un componente nuevo.
- I = Fan-out / (Fan-in + Fan-out). SDP: depender hacia una I menor.
- A = Na / Nc. SAP: tan abstracto como estable. D = |A + I − 1| mide la distancia a la secuencia principal.
- Zona de dolor: concreto y estable; zona de inutilidad: abstracto y sin usuarios.
- En el ejemplo, casosdeuso queda en D = 0,125 y entidades en D = 1, aceptable porque cambian poco.
- Las métricas plantean preguntas; la volatilidad decide si hay un problema.

## Referencias

- Robert C. Martin, [*Clean Architecture*](https://www.informit.com/store/clean-architecture-a-craftsman-s-guide-to-software-structure-9780134494166), 2017; capítulos 12 («Components»), 13 («Component Cohesion») y 14 («Component Coupling») (consultado el 2026-12-05).
- Wikipedia, [Software package metrics](https://en.wikipedia.org/wiki/Software_package_metrics): definiciones de Ca, Ce, I, A y D, atribuidas a *Agile Software Development: Principles, Patterns, and Practices* (2002) (consultado el 2026-12-05).
- ArchUnit, [User Guide: Slices](https://www.archunit.org/userguide/html/000_Index.html#_slices) (consultado el 2026-12-05).

## Ejemplo resuelto: romper un ciclo entre prestamos y avisos

Un proyecto con dos paquetes que pretenden ser componentes: `prestamos` y `avisos`. Se comprobó con ArchUnit 1.5.1 y JUnit 6 en Java 21 (imagen `maven:3.9-eclipse-temurin-21`).

### 1. El punto de partida

`Prestamo` sabe recordarse a sí mismo usando el `Avisador`, y el `Avisador` necesita el `Prestamo` para escribir el mensaje:

```java
package com.ejemplo.biblioteca.prestamos;

import com.ejemplo.biblioteca.avisos.Avisador;

public record Prestamo(String socio, String isbn, LocalDate vence) {
    public void recordar(Avisador avisador) {
        avisador.enviar(this);
    }
}
```

```java
package com.ejemplo.biblioteca.avisos;

import com.ejemplo.biblioteca.prestamos.Prestamo;

public class Avisador {
    public void enviar(Prestamo prestamo) {
        System.out.println("Aviso a " + prestamo.socio() + ": devuelve " + prestamo.isbn());
    }
}
```

`prestamos` depende de `avisos` y `avisos` depende de `prestamos`: un ciclo. Ninguno de los dos puede publicarse ni probarse sin el otro.

### 2. Detectarlo con una prueba

ArchUnit trata cada paquete directo bajo `com.ejemplo.biblioteca` como una porción (*slice*) y comprueba que no haya ciclos entre ellas:

```java
@AnalyzeClasses(packages = "com.ejemplo.biblioteca")
class CiclosTest {

    @ArchTest
    static final ArchRule sinCiclos = slices().matching("com.ejemplo.biblioteca.(*)..").should().beFreeOfCycles();
}
```

La prueba falla y dice exactamente qué línea cierra el ciclo (salida recortada):

```text
Architecture Violation [Priority: MEDIUM] - Rule 'slices matching 'com.ejemplo.biblioteca.(*)..' should be free of cycles' was violated (1 times):
Cycle detected: Slice avisos ->
                Slice prestamos ->
                Slice avisos
  1. Dependencies of Slice avisos
    - Method <...avisos.Avisador.enviar(...prestamos.Prestamo)> has parameter of type <...prestamos.Prestamo> in (Avisador.java:0)
  2. Dependencies of Slice prestamos
    - Method <...prestamos.Prestamo.recordar(...avisos.Avisador)> has parameter of type <...avisos.Avisador> in (Prestamo.java:0)
```

### 3. Romperlo con inversión de dependencias

¿Qué flecha hay que invertir? La que va del componente **más estable** al **más inestable**. Los préstamos son el negocio; los avisos son un detalle que cambiará (consola hoy, correo mañana). Así que `prestamos` no debe depender de `avisos`: declara lo que necesita y `avisos` lo implementa.

```java
package com.ejemplo.biblioteca.prestamos;

// La interfaz pertenece a quien la necesita: prestamos
public interface Avisos {
    void enviar(Prestamo prestamo);
}
```

```java
public record Prestamo(String socio, String isbn, LocalDate vence) {
    public void recordar(Avisos avisos) {
        avisos.enviar(this);
    }
}
```

```java
package com.ejemplo.biblioteca.avisos;

import com.ejemplo.biblioteca.prestamos.Avisos;
import com.ejemplo.biblioteca.prestamos.Prestamo;

public class Avisador implements Avisos {
    @Override
    public void enviar(Prestamo prestamo) {
        System.out.println("Aviso a " + prestamo.socio() + ": devuelve " + prestamo.isbn());
    }
}
```

La misma prueba pasa: `Tests run: 1, Failures: 0`.

```mermaid
flowchart LR
    subgraph ANTES["<b>Antes: ciclo</b>"]
        P1["<b>prestamos</b>"]
        A1["<b>avisos</b>"]
    end
    subgraph DESPUES["<b>Después: sin ciclo</b>"]
        P2["<b>prestamos</b><br/>declara Avisos"]
        A2["<b>avisos</b><br/>implementa Avisos"]
    end
    P1 --> A1
    A1 --> P1
    A2 --> P2
    class P1,A1 aviso
    class P2 idea
    class A2 componente
    class P2 foco
```

```nodos
ANTES:
  concepto: adp
  titulo: Antes, con ciclo
  texto: Los dos paquetes dependen el uno del otro, así que en la práctica son un único componente.
P1:
  titulo: prestamos con ciclo
  texto: Importa Avisador para poder recordar un préstamo.
A1:
  titulo: avisos con ciclo
  texto: Importa Prestamo para escribir el mensaje.
DESPUES:
  concepto: inversion-de-dependencias
  titulo: Después, sin ciclo
  texto: La interfaz Avisos pasa a prestamos y la flecha que cerraba el ciclo cambia de sentido.
P2:
  titulo: prestamos declara Avisos
  texto: No conoce ninguna implementación. Es el componente estable y no depende de nada que cambie más que él.
A2:
  titulo: avisos implementa Avisos
  texto: Depende de prestamos, que es más estable. Cambiar de consola a correo no obliga a tocar prestamos.
```

### 4. La alternativa: un componente nuevo

Si los dos dependieran de algo común (por ejemplo, un tipo `DatosDeContacto` que usan ambos), otra salida es moverlo a un tercer componente del que dependan los dos. Se elige cuando la pieza común no pertenece claramente a ninguno de ellos; la inversión, cuando uno de los dos es claramente el de más alto nivel.

### 5. Las métricas antes y después

Contando las tres clases de producción (`Prestamo`, `Avisos` y `Avisador`):

| | prestamos (I) | avisos (I) |
|---|---|---|
| Antes | 1 / (1 + 1) = 0,5 | 1 / (1 + 1) = 0,5 |
| Después | 0 / (1 + 0) = 0 | 1 / (0 + 1) = 1 |

Antes, los dos eran igual de estables y dependían el uno del otro. Después, `avisos` depende de un componente más estable que él, como pide SDP.

La distancia D de `prestamos` no cambia: antes era |0 + 0,5 − 1| = 0,5 (concreto y a medias estable) y después |0,5 + 0 − 1| = 0,5 (estable y a medias abstracto, porque una de sus dos clases es la interfaz `Avisos`). La de `avisos` pasa de 0,5 a |0 + 1 − 1| = 0. La mejora importante no está en el número, sino en que **ya no hay ciclo** y la estabilidad está donde debe.

## Errores comunes

### Tomar D como una nota que hay que bajar a cero

Una D alta es una señal para preguntar si el componente es volátil, no un fallo. Convertir clases en interfaces solo para mejorar el número añade indirección sin beneficio. Las entidades estables y concretas pueden vivir en la zona de dolor si cambian poco.

### Contar flechas en lugar de clases

*Fan-in* y *Fan-out* cuentan **clases**: cuántas clases de fuera dependen de alguna de dentro, y cuántas de dentro dependen de alguna de fuera. Si el controlador usa tres tipos del caso de uso, suma 1 al *Fan-in* de `casosdeuso`, no 3.

### Invertir la fórmula de I

I = Fan-out / (Fan-in + Fan-out). Con la fórmula al revés, los componentes de los que todo el mundo depende salen «inestables» y SDP se aplica en el sentido contrario.

### Romper un ciclo invirtiendo la flecha equivocada

Para romper un ciclo con inversión de dependencias, la interfaz va en el componente de **más alto nivel** (el más estable), y el de bajo nivel la implementa. Si la interfaz se pone en el componente de detalle, el negocio pasa a depender de él.

### Confundir paquete con componente

En Java, un paquete no es una unidad de despliegue: varios paquetes en un mismo JAR se publican juntos. Los principios de componentes hablan de JAR (módulos de Maven o Gradle), aunque las mismas ideas sirven para organizar paquetes dentro de un JAR, como en el ejemplo del tema.

### Fijar la partición de componentes para siempre

La tensión entre REP, CCP y CRP se resuelve de forma distinta según la vida del proyecto. Una partición pensada para desarrollar deprisa (CCP) puede no servir cuando otros equipos empiezan a reutilizar los componentes (REP, CRP). Revísala cuando cambie quién usa el código.

## Práctica: calcular las métricas con un programa

**Objetivo:** calcular *Fan-in*, *Fan-out*, I, A y D de los componentes del ejemplo, y ver cómo cambian al añadir una dependencia. Comprobada el 2026-12-05 con Java 21 (imagen `eclipse-temurin:21-jdk`).

### 1. El programa

Guarda esto como `Metricas.java`. Describe cada clase (nombre, componente y si es abstracta) y las dependencias entre clases. Basta con una arista por clase de origen y componente de destino, porque las métricas cuentan clases, no flechas.

```java
import java.util.*;

public class Metricas {

    record Clase(String nombre, String componente, boolean abstracta) {}
    record Dependencia(String origen, String destino) {}

    public static void main(String[] args) {
        List<Clase> clases = List.of(
                new Clase("Socio", "entidades", false),
                new Clase("SocioId", "entidades", false),
                new Clase("Impedimento", "entidades", false),
                new Clase("Prestamo", "entidades", false),
                new Clase("PrestarLibro", "casosdeuso", true),
                new Clase("PresentadorPrestamo", "casosdeuso", true),
                new Clase("Socios", "casosdeuso", true),
                new Clase("Prestamos", "casosdeuso", true),
                new Clase("PeticionPrestamo", "casosdeuso", false),
                new Clase("RespuestaPrestamo", "casosdeuso", false),
                new Clase("Motivo", "casosdeuso", false),
                new Clase("PrestarLibroInteractor", "casosdeuso", false),
                new Clase("PrestamoController", "web", false),
                new Clase("PresentadorPrestamoWeb", "web", false),
                new Clase("VistaPrestamo", "web", false),
                new Clase("SociosJdbc", "persistencia", false),
                new Clase("PrestamosJdbc", "persistencia", false),
                new Clase("ConfiguracionPrestamos", "configuracion", false));
        List<Dependencia> deps = List.of(
                new Dependencia("Socios", "Socio"),
                new Dependencia("Prestamos", "Prestamo"),
                new Dependencia("PrestarLibroInteractor", "Socio"),
                new Dependencia("PrestarLibroInteractor", "Prestamo"),
                new Dependencia("PrestamoController", "PrestarLibro"),
                new Dependencia("PresentadorPrestamoWeb", "PresentadorPrestamo"),
                new Dependencia("SociosJdbc", "Socios"),
                new Dependencia("SociosJdbc", "Socio"),
                new Dependencia("PrestamosJdbc", "Prestamos"),
                new Dependencia("PrestamosJdbc", "Prestamo"),
                new Dependencia("ConfiguracionPrestamos", "PrestarLibroInteractor"));

        Map<String, String> componenteDe = new HashMap<>();
        clases.forEach(c -> componenteDe.put(c.nombre(), c.componente()));

        for (String comp : List.of("entidades", "casosdeuso", "web", "persistencia", "configuracion")) {
            // Fan-in: clases de fuera que dependen de alguna clase de dentro
            Set<String> entrantes = new TreeSet<>();
            // Fan-out: clases de dentro que dependen de alguna clase de fuera
            Set<String> salientes = new TreeSet<>();
            for (Dependencia d : deps) {
                boolean origenDentro = componenteDe.get(d.origen()).equals(comp);
                boolean destinoDentro = componenteDe.get(d.destino()).equals(comp);
                if (!origenDentro && destinoDentro) entrantes.add(d.origen());
                if (origenDentro && !destinoDentro) salientes.add(d.origen());
            }
            long nc = clases.stream().filter(c -> c.componente().equals(comp)).count();
            long na = clases.stream().filter(c -> c.componente().equals(comp) && c.abstracta()).count();
            double i = (double) salientes.size() / (entrantes.size() + salientes.size());
            double a = (double) na / nc;
            double dist = Math.abs(a + i - 1);
            System.out.printf(Locale.ROOT, "%-14s in=%d out=%d I=%.2f A=%.2f D=%.2f%n",
                    comp, entrantes.size(), salientes.size(), i, a, dist);
        }
    }
}
```

### 2. Ejecutarlo

```bash
docker run --rm -v "$PWD":/w -w /w eclipse-temurin:21-jdk java Metricas.java
```

```text
entidades      in=5 out=0 I=0.00 A=0.00 D=1.00
casosdeuso     in=5 out=3 I=0.38 A=0.50 D=0.13
web            in=0 out=2 I=1.00 A=0.00 D=0.00
persistencia   in=0 out=2 I=1.00 A=0.00 D=0.00
configuracion  in=0 out=1 I=1.00 A=0.00 D=0.00
```

Los valores de `casosdeuso` salen redondeados a dos decimales: 0,375 se imprime como 0.38 y 0,125 como 0.13.

### 3. Qué hacer

1. Comprueba a mano la fila de `casosdeuso` con la tabla de la lección.
2. Supón que alguien hace que `Prestamo` use `VistaPrestamo` para «saber mostrarse». Añade `new Dependencia("Prestamo", "VistaPrestamo")` y vuelve a ejecutar. ¿Qué pasa con `entidades` y con `web`? ¿Qué principio se viola?
3. Convierte `Socio` en una interfaz (marca `abstracta` a `true`) y vuelve a ejecutarlo sin el cambio anterior. ¿Mejora D? ¿Compensa?

### Solución orientativa

1. Fan-in 5 (controlador, presentador web, los dos JDBC y la configuración), Fan-out 3 (`Socios`, `Prestamos` y el interactor), I = 3/8 = 0,375; A = 4/8 = 0,5; D = 0,125.
2. `entidades` pasa a `in=5 out=1`, I = 1/6 ≈ 0,17, y `web` a `in=1`, I = 2/3 ≈ 0,67. La entidad, que era el componente más estable, ahora depende de uno mucho más inestable: viola SDP y la regla de dependencias. Además aparece un ciclo de componentes (`web` → `casosdeuso` → `entidades` → `web`), que viola ADP.
3. `entidades` queda con A = 1/4 = 0,25 y D = 0,75: el número mejora, pero solo porque hay una interfaz más. Si `Socio` tiene una sola implementación y cambia poco, la interfaz añade indirección sin beneficio. La métrica plantea la pregunta; la volatilidad decide.
