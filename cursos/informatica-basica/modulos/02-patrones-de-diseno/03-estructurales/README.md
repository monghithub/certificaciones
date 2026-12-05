# Patrones estructurales

## Objetivos de aprendizaje

- **3.1** Usar Adapter para integrar una interfaz incompatible.
- **3.2** Usar Decorator para añadir comportamientos combinables sin subclases.
- **3.3** Usar Facade para simplificar un subsistema y Proxy para controlar el acceso a un objeto.
- **3.4** Distinguir patrones estructurales que se parecen (Adapter, Decorator, Proxy y Facade).
- **3.5** Usar Composite para tratar igual a un objeto simple y a un árbol de objetos.
- **3.6** Usar Bridge para que una abstracción y su implementación varíen por separado.
- **3.7** Usar Flyweight para compartir el estado común de muchos objetos parecidos.
- **3.8** Distinguir Bridge de Adapter y Composite de Decorator.
- **3.9** Explicar qué estructurales se usan más hoy y por qué otros se escriben poco.

> **Patrones estructurales de esta lección:** cómo se combinan clases y objetos. Van de más a menos usados hoy; el porqué, en [De más a menos usado](#de-más-a-menos-usado).
>
> | Patrón | Problema que resuelve | Idea en una línea | Misma interfaz que lo que envuelve |
> |---|---|---|---|
> | [Adapter](#adapter) | Un componente cuya interfaz no encaja con la que espera tu código | Una clase que implementa la interfaz esperada y traduce las llamadas | No: ofrece otra |
> | [Decorator](#decorator) | Comportamientos opcionales que se quieren combinar sin una subclase por combinación | Objetos que envuelven a otro con su misma interfaz y se apilan como capas | Sí |
> | [Proxy](#proxy) | Controlar el acceso a un objeto (carga perezosa, permisos, caché, remoto) sin que el cliente lo note | Un sustituto con la misma interfaz que decide cuándo y cómo delegar | Sí |
> | [Facade](#facade) | Un subsistema con muchas clases y pasos, del que casi todos necesitan una sola operación | Una clase con la operación simple que coordina el subsistema por dentro | No: ofrece una más simple |
> | [Composite](#composite) | Una estructura en árbol en la que el cliente quiere tratar igual una pieza suelta y un grupo de piezas | Hojas y compuestos implementan la misma interfaz; el compuesto delega en sus hijos | Sí: hojas y compuestos comparten interfaz |
> | [Bridge](#bridge) | Dos dimensiones que cambian por separado (qué se hace y con qué se hace) y multiplican las subclases | Separar las dos jerarquías y unirlas con una referencia: la abstracción tiene una implementación | No aplica: separa dos jerarquías |
> | [Flyweight](#flyweight) | Miles de objetos parecidos que repiten los mismos datos y gastan demasiada memoria | Sacar el estado común a objetos inmutables compartidos y pasar el resto desde fuera | No aplica: comparte objetos |
>
> Al final, [Parecidos razonables](#parecidos-razonables) compara los que se confunden entre sí.

## De más a menos usado

El orden de la lección es el de uso en el código actual: cuántas veces lo escribirás o te lo encontrarás en el JDK y en los frameworks. Conocer los últimos sigue sirviendo, porque dan nombre a soluciones que aparecen de vez en cuando y salen en revisiones y entrevistas.

1. **[Adapter](#adapter)**. Integrar código de terceros o heredado es trabajo diario, y cada integración pide traducir una interfaz. Es también la pieza de los adaptadores de la arquitectura hexagonal.
2. **[Decorator](#decorator)**. Añadir caché, reintentos, métricas o registro alrededor de algo sin tocarlo es muy común; `java.io` y los *middleware* están hechos así.
3. **[Proxy](#proxy)**. Lo usas sin verlo: Spring envuelve los *beans* en *proxies* para `@Transactional`, `@Cacheable` o la seguridad, y JPA los usa para la carga perezosa. Conocerlo explica errores habituales, como una llamada interna que no pasa por el *proxy*.
4. **[Facade](#facade)**. Frecuente y sencillo: una capa de servicio o un SDK que ofrece una operación simple sobre un subsistema. Se escribe a menudo, casi sin nombrarlo.
5. **[Composite](#composite)**. Aparece siempre que hay árboles (interfaces gráficas, DOM, menús, expresiones, carpetas), pero no todas las aplicaciones los tienen.
6. **[Bridge](#bridge)**. Pocas veces se escribe como tal en una aplicación: hace falta que dos dimensiones varíen a la vez. Se ve más en bibliotecas y *drivers*, y a menudo surge sin nombrarlo al preferir la composición a la herencia.
7. **[Flyweight](#flyweight)**. Es una optimización de memoria para cantidades enormes de objetos parecidos. Lo aplican el JDK (`Integer.valueOf`) y los editores o motores de juegos; en una aplicación de negocio rara vez hace falta.

## Adapter

**Problema:** tienes que usar un componente cuya interfaz no encaja con la que espera tu código, y no puedes cambiarlo (es de un tercero o es antiguo).

**Solución:** una clase que implementa la interfaz que esperas y traduce las llamadas al componente.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Objetivo {
        <<interface>>
        +peticion()
    }
    class Adaptador {
        -adaptado
        +peticion()
    }
    class Adaptado {
        +peticionEspecifica()
    }
    Cliente --> Objetivo : usa
    Adaptador ..|> Objetivo
    Adaptador --> Adaptado : traduce
```

```nodos
Cliente:
  titulo: Cliente
  texto: Solo conoce la interfaz Objetivo. No sabe que detrás hay un componente con otra interfaz.
Objetivo:
  titulo: Objetivo
  texto: La interfaz que espera tu código. En el ejemplo, Termometro.
Adaptador:
  concepto: adapter
Adaptado:
  titulo: Adaptado
  texto: El componente que no puedes cambiar, con una interfaz incompatible. En el ejemplo, ApiMeteoAntigua.
```

Así queda con un caso concreto:

```java
class ApiMeteoAntigua {                 // de un tercero: Fahrenheit y como texto
    String tempF(String ciudad) { return "68.0"; }
}

interface Termometro { double celsius(String ciudad); }   // lo que espera tu código

class AdaptadorMeteo implements Termometro {
    private final ApiMeteoAntigua api;
    AdaptadorMeteo(ApiMeteoAntigua api) { this.api = api; }

    public double celsius(String ciudad) {
        return (Double.parseDouble(api.tempF(ciudad)) - 32) * 5 / 9;   // 68 °F → 20.0 °C
    }
}
```

Los adaptadores de la arquitectura hexagonal son esta misma idea aplicada a toda una frontera.

## Decorator

**Problema:** quieres añadir comportamientos opcionales (registro, caché, compresión, validación) que se pueden combinar. Una subclase por combinación no escala.

**Solución:** cada comportamiento es un objeto que **implementa la misma interfaz** y **envuelve** a otro. Se apilan como capas.

**Estructura genérica:**

```mermaid
classDiagram
    direction TB
    class Cliente
    class Componente {
        <<interface>>
        +operacion()
    }
    class ComponenteConcreto {
        +operacion()
    }
    class Decorador {
        <<abstract>>
        -envuelto Componente
        +operacion()
    }
    class DecoradorA {
        +operacion()
    }
    class DecoradorB {
        +operacion()
    }
    Cliente --> Componente : usa
    ComponenteConcreto ..|> Componente
    Decorador ..|> Componente
    Decorador o-- Componente : envuelve
    DecoradorA --|> Decorador
    DecoradorB --|> Decorador
```

```nodos
Cliente:
  titulo: Cliente
  texto: Trabaja con un Componente. Le da igual recibir el objeto original o el original envuelto en varias capas.
Componente:
  titulo: Componente
  texto: La interfaz común a todas las capas. En el ejemplo, Fuente.
ComponenteConcreto:
  titulo: Componente concreto
  texto: El objeto original que se decora. En el ejemplo, Texto.
Decorador:
  concepto: decorator
DecoradorA:
  titulo: Un decorador concreto
  texto: Llama al envuelto y añade su comportamiento antes o después. En el ejemplo, Mayusculas.
DecoradorB:
  titulo: Otro decorador concreto
  texto: Se combina con los demás en cualquier orden. En el ejemplo, Recortado.
```

La clave está en las dos flechas que salen de `Decorador`: **es** un `Componente` y **tiene** un `Componente`. Por eso un decorador puede envolver a otro decorador. Con `record` no hace falta la clase abstracta:

```java
interface Fuente { String leer(); }
record Texto(String t) implements Fuente { public String leer() { return t; } }
record Mayusculas(Fuente f) implements Fuente { public String leer() { return f.leer().toUpperCase(); } }
record Recortado(Fuente f) implements Fuente { public String leer() { return f.leer().strip(); } }

new Mayusculas(new Recortado(new Texto("  hola  "))).leer();   // "HOLA"
```

El ejemplo más conocido está en la propia biblioteca de Java: `new BufferedReader(new InputStreamReader(new FileInputStream(f)))` apila decoradores sobre un flujo de bytes.

```mermaid
flowchart LR
    CLI["<b>Quien llama</b><br/>leer()"]
    subgraph M["<b>Mayusculas</b>"]
        subgraph R["<b>Recortado</b>"]
            T["<b>Texto</b><br/>«  hola  »"]
        end
    end
    RES["<b>«HOLA»</b>"]
    CLI --> M
    M -.-> RES
    class CLI actor
    class T dato
    class RES idea
    class T foco
```

```nodos
CLI:
  titulo: Quien llama
  texto: Solo ve una Fuente. No sabe cuántas capas hay ni en qué orden.
M:
  concepto: decorator
R:
  titulo: Recortado
  texto: Implementa Fuente, envuelve a otra y le quita los espacios a lo que devuelve.
T:
  titulo: Texto
  texto: El objeto original, en el centro de las capas.
RES:
  titulo: Resultado
  texto: Cada capa añade su comportamiento al de la que envuelve. En Java, BufferedReader sobre InputStreamReader sobre FileInputStream es lo mismo.
```

## Proxy

**Problema:** quieres controlar el acceso a un objeto (cargarlo solo cuando se use, comprobar permisos, guardar resultados en caché o llamar a un objeto remoto) sin que el cliente lo note.

**Solución:** un sustituto con **la misma interfaz** que se pone delante del objeto real y decide cuándo y cómo delegar.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Sujeto {
        <<interface>>
        +peticion()
    }
    class SujetoReal {
        +peticion()
    }
    class Proxy {
        -real SujetoReal
        +peticion()
    }
    Cliente --> Sujeto : usa
    SujetoReal ..|> Sujeto
    Proxy ..|> Sujeto
    Proxy --> SujetoReal : controla y delega
```

```nodos
Cliente:
  titulo: Cliente
  texto: Usa un Sujeto y no sabe si le han dado el objeto real o el proxy.
Sujeto:
  titulo: Sujeto
  texto: La interfaz común. Que el proxy la comparta es lo que lo hace transparente.
SujetoReal:
  titulo: Sujeto real
  texto: El objeto que hace el trabajo. Puede ser caro de crear, remoto o protegido.
Proxy:
  concepto: proxy
```

La estructura es casi la de Decorator. Lo que cambia es que el *proxy* suele crear o localizar él mismo el objeto real, en lugar de recibir cualquier `Sujeto` para envolverlo. Muchos frameworks generan *proxies* automáticamente: Spring envuelve los *beans* con `@Transactional` en un *proxy* que abre y cierra la transacción, y JPA usa *proxies* para la carga perezosa de relaciones.

## Facade

**Problema:** un subsistema tiene muchas clases y pasos (validar, reservar *stock*, cobrar, enviar), y la mayoría de los clientes solo necesitan una operación de alto nivel.

**Solución:** una clase que ofrece esa operación simple y coordina el subsistema por dentro.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Fachada {
        +operacionSimple()
    }
    class SubsistemaA
    class SubsistemaB
    class SubsistemaC
    Cliente --> Fachada : usa
    Fachada --> SubsistemaA
    Fachada --> SubsistemaB
    Fachada --> SubsistemaC
    Cliente ..> SubsistemaB : si lo necesita
```

```nodos
Cliente:
  titulo: Cliente
  texto: Para el caso habitual le basta con una llamada a la fachada.
Fachada:
  concepto: facade
SubsistemaA:
  titulo: Una clase del subsistema
  texto: En el ejemplo, el inventario. No sabe que existe la fachada.
SubsistemaB:
  titulo: Otra clase del subsistema
  texto: En el ejemplo, los pagos. Un cliente con necesidades especiales la puede seguir usando directamente (flecha discontinua).
SubsistemaC:
  titulo: Otra clase del subsistema
  texto: En el ejemplo, los envíos.
```

Con un caso concreto:

```java
class TiendaFacade {
    Confirmacion comprar(Carrito carrito, Tarjeta tarjeta) {
        inventario.reservar(carrito);
        pagos.cobrar(tarjeta, carrito.total());
        envios.programar(carrito);
        return new Confirmacion(...);
    }
}
```

La fachada no impide usar el subsistema directamente cuando hace falta; solo ofrece un camino cómodo para el caso habitual. Si crece hasta saberlo todo, se convierte en un objeto dios.

## Composite

**Problema:** tus datos forman un árbol (carpetas con ficheros y carpetas, menús con opciones y submenús, cajas con productos y otras cajas) y el código cliente se llena de `if (esCaja) … else …` para recorrerlo.

**Solución:** que las **hojas** y los **compuestos** implementen la misma interfaz. El compuesto guarda una lista de hijos de ese tipo y resuelve cada operación delegando en ellos, de modo que el cliente trata igual una pieza suelta y un árbol entero.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Componente {
        <<interface>>
        +operacion()
    }
    class Hoja {
        +operacion()
    }
    class Compuesto {
        -hijos List~Componente~
        +operacion()
        +agregar(Componente)
    }
    Cliente --> Componente : usa
    Hoja ..|> Componente
    Compuesto ..|> Componente
    Compuesto o-- "*" Componente : hijos
```

```nodos
Cliente:
  titulo: Cliente
  texto: Llama a la operación sobre un Componente sin preguntar si es una hoja o un árbol.
Componente:
  titulo: Componente
  texto: La interfaz común a hojas y compuestos. En el ejemplo, Elemento con su método gramos().
Hoja:
  titulo: Hoja
  texto: Un elemento sin hijos que hace el trabajo por sí mismo. En el ejemplo, Producto.
Compuesto:
  concepto: composite
```

Así queda con un caso concreto, el peso de un envío con cajas dentro de cajas:

```java
sealed interface Elemento permits Producto, Caja { int gramos(); }

record Producto(String nombre, int gramos) implements Elemento {}        // hoja

record Caja(int carton, List<Elemento> contenido) implements Elemento {  // compuesto
    public int gramos() {
        return carton + contenido.stream().mapToInt(Elemento::gramos).sum();   // delega en los hijos
    }
}

var envio = new Caja(200, List.of(
        new Producto("libro", 900),
        new Caja(100, List.of(new Producto("taza", 300), new Producto("taza", 300)))));
envio.gramos();   // 200 + 900 + (100 + 300 + 300) = 1800
```

La recursión no está escrita en ningún sitio: aparece sola porque una `Caja` le pide `gramos()` a cada hijo, y si el hijo es otra `Caja` hace lo mismo.

Igual que en Decorator, el compuesto **es** un `Componente` y **tiene** componentes. La diferencia es que tiene **muchos** y su objetivo es agregar sus resultados, no añadir un comportamiento a uno solo.

**Cuándo usarlo:** cuando el modelo es de verdad jerárquico y las operaciones (sumar, pintar, buscar, validar) tienen sentido tanto en una hoja como en un grupo.

**Cuándo no:** si la estructura es plana o las hojas y los grupos no comparten operaciones con sentido. Forzar en la interfaz común métodos como `agregar()` que una hoja no puede cumplir obliga a lanzar excepciones; por eso, como en el ejemplo, se suele dejar `agregar()` solo en el compuesto.

**Cómo aparece hoy:** en Java AWT, `java.awt.Container` hereda de `java.awt.Component` y contiene otros `Component`: un panel con botones y otros paneles se pinta con una sola llamada. Los árboles DOM (`org.w3c.dom.Node` con sus nodos hijos) y los componentes de JSF (`UIComponent.getChildren()`) siguen la misma forma. Con interfaces selladas y `switch` con patrones, también puedes escribir operaciones nuevas fuera de las clases recorriendo el árbol con un `switch` que distingue `Producto` de `Caja`, sin añadir un método a la interfaz por cada operación.

## Bridge

**Problema:** una clase varía en dos dimensiones independientes. Por ejemplo, un aviso puede ser normal o urgente y enviarse por correo o por SMS. Con herencia necesitas una subclase por combinación (`AvisoUrgentePorSms`, `AvisoNormalPorEmail`…), y cada tipo o canal nuevo multiplica las clases.

**Solución:** separar las dos dimensiones en dos jerarquías, la **abstracción** (lo que el cliente usa) y la **implementación** (el trabajo de bajo nivel), y unirlas con una referencia: la abstracción **tiene** una implementación y le delega el trabajo.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Abstraccion {
        <<abstract>>
        -impl Implementador
        +operacion()
    }
    class AbstraccionRefinada {
        +operacion()
    }
    class Implementador {
        <<interface>>
        +operacionBasica()
    }
    class ImplementadorA {
        +operacionBasica()
    }
    class ImplementadorB {
        +operacionBasica()
    }
    Cliente --> Abstraccion : usa
    AbstraccionRefinada --|> Abstraccion
    Abstraccion o-- Implementador : puente
    ImplementadorA ..|> Implementador
    ImplementadorB ..|> Implementador
```

```nodos
Cliente:
  titulo: Cliente
  texto: Trabaja con la abstracción y elige con qué implementación montarla. No depende de los detalles de cada canal.
Abstraccion:
  concepto: bridge
AbstraccionRefinada:
  titulo: Abstracción refinada
  texto: Una variante de la abstracción que combina las operaciones básicas de otra forma. En el ejemplo, AvisoNormal y AvisoUrgente.
Implementador:
  titulo: Implementador
  texto: La interfaz de bajo nivel de la que depende la abstracción. No tiene por qué parecerse a la de la abstracción. En el ejemplo, Canal.
ImplementadorA:
  titulo: Un implementador concreto
  texto: Una forma de hacer el trabajo de bajo nivel. En el ejemplo, Email.
ImplementadorB:
  titulo: Otro implementador concreto
  texto: Se añade sin tocar ninguna abstracción. En el ejemplo, Sms.
```

Así queda con un caso concreto:

```java
interface Canal { void enviar(String destino, String texto); }      // implementación

record Email() implements Canal {
    public void enviar(String destino, String texto) { System.out.println("Email a " + destino + ": " + texto); }
}
record Sms() implements Canal {
    public void enviar(String destino, String texto) { System.out.println("SMS a " + destino + ": " + texto); }
}

abstract class Aviso {                                               // abstracción
    protected final Canal canal;                                     // el «puente»
    Aviso(Canal canal) { this.canal = canal; }
    abstract void notificar(String destino, String asunto);
}

class AvisoNormal extends Aviso {
    AvisoNormal(Canal canal) { super(canal); }
    void notificar(String destino, String asunto) { canal.enviar(destino, asunto); }
}

class AvisoUrgente extends Aviso {
    AvisoUrgente(Canal canal) { super(canal); }
    void notificar(String destino, String asunto) {
        canal.enviar(destino, "URGENTE: " + asunto);
        canal.enviar(destino, "Recordatorio: " + asunto);            // insiste
    }
}

new AvisoUrgente(new Sms()).notificar("600111222", "Servidor caído");
// SMS a 600111222: URGENTE: Servidor caído
// SMS a 600111222: Recordatorio: Servidor caído
```

Con herencia, 2 tipos de aviso por 2 canales son 4 subclases, y añadir un canal *push* obliga a escribir 2 más. Con Bridge son 2 + 2 clases, y el canal nuevo es una sola clase que sirve para todos los avisos. En general, el número de clases pasa de **multiplicarse** (M × N) a **sumarse** (M + N).

**Cuándo usarlo:** cuando ves dos ejes de variación que crecen por separado (formas y motores de dibujo, informes y formatos de exportación, mandos y dispositivos) o cuando quieres elegir o cambiar la implementación en tiempo de ejecución. Es la aplicación directa de preferir la composición a la herencia, el principio de la lección 1.

**Cuándo no:** si solo hay una dimensión que varía, una interfaz con sus implementaciones basta; separar en dos jerarquías sin necesidad añade indirección sin beneficio.

**Cómo aparece hoy:** JDBC se cita a menudo como ejemplo. Tu código usa las interfaces de `java.sql` (`Connection`, `Statement`, `ResultSet`) y cada fabricante aporta su implementación detrás de `java.sql.Driver`; puedes cambiar de PostgreSQL a Oracle sin tocar el código que consulta. En la práctica, con inyección de dependencias el «puente» es simplemente un campo de tipo interfaz que recibe la implementación por el constructor, como `canal` en el ejemplo.

## Flyweight

**Problema:** necesitas muchísimos objetos parecidos (marcadores en un mapa, caracteres en un editor, árboles en un juego) y cada uno repite los mismos datos pesados: el icono, la fuente, la textura. La memoria se agota por los duplicados, no por lo que distingue a cada objeto.

**Solución:** separar el estado de cada objeto en dos partes. El **estado intrínseco**, común e inmutable, se guarda en objetos compartidos que entrega una fábrica con caché. El **estado extrínseco**, lo que cambia de un objeto a otro, se queda fuera y se pasa al objeto compartido cuando hace falta.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class FabricaDeFlyweights {
        -cache Map
        +obtener(clave) Flyweight
    }
    class Flyweight {
        -estadoIntrinseco
        +operacion(estadoExtrinseco)
    }
    class Contexto {
        -estadoExtrinseco
        -flyweight Flyweight
    }
    Cliente --> FabricaDeFlyweights : pide
    FabricaDeFlyweights o-- Flyweight : crea y reutiliza
    Cliente --> Contexto : crea muchos
    Contexto --> Flyweight : comparte
```

```nodos
Cliente:
  titulo: Cliente
  texto: Crea miles de contextos, pero pide a la fábrica los objetos compartidos en lugar de crearlos con new.
FabricaDeFlyweights:
  titulo: Fábrica de flyweights
  texto: Guarda los objetos compartidos en un mapa por clave. Si ya existe uno para esa clave lo devuelve; si no, lo crea y lo guarda. En el ejemplo, FabricaDeTipos.
Flyweight:
  concepto: flyweight
Contexto:
  titulo: Contexto
  texto: Lo que es propio de cada objeto (su estado extrínseco) más una referencia al flyweight compartido. En el ejemplo, Marcador con su latitud y longitud.
```

Así queda con un caso concreto, una aplicación de rutas que pinta 100 000 marcadores de solo tres tipos:

```java
record TipoMarcador(String nombre, byte[] icono) {}           // estado intrínseco: compartido

final class FabricaDeTipos {
    private final Map<String, TipoMarcador> tipos = new HashMap<>();

    TipoMarcador de(String nombre) {                          // crea cada tipo una sola vez
        return tipos.computeIfAbsent(nombre, n -> new TipoMarcador(n, cargarIcono(n)));
    }
    private byte[] cargarIcono(String nombre) { /* lee el PNG de disco */ return new byte[20_000]; }
}

record Marcador(double lat, double lon, TipoMarcador tipo) {} // estado extrínseco + referencia

var fabrica = new FabricaDeTipos();
var gasolinera = new Marcador(40.41, -3.70, fabrica.de("gasolinera"));
var otra       = new Marcador(41.38,  2.17, fabrica.de("gasolinera"));
gasolinera.tipo() == otra.tipo();   // true: los dos comparten el mismo icono en memoria
```

Con 100 000 marcadores, los iconos de 20 kB se cargan tres veces en lugar de 100 000. El objeto compartido debe ser **inmutable**: si alguien lo modificara, cambiaría a la vez en todos los marcadores que lo usan. (Aquí el `byte[]` se trata como de solo lectura; un array de Java no impide que se escriba en él.)

**Cuándo usarlo:** cuando hay un número muy grande de objetos, la memoria es un problema medido y gran parte del estado se repite.

**Cuándo no:** con cientos o pocos miles de objetos el ahorro no compensa la complejidad de separar el estado en dos y gestionar una fábrica. Tampoco si casi todo el estado es distinto en cada objeto: no hay nada que compartir.

**Cómo aparece hoy:** la propia biblioteca de Java lo aplica. `Integer.valueOf(int)` devuelve objetos guardados en una caché para los valores de −128 a 127, así que `Integer.valueOf(127) == Integer.valueOf(127)` es `true`, mientras que con 128 se crean dos objetos distintos y la comparación con `==` es `false` (con la configuración por defecto de la JVM). El *autoboxing* usa `valueOf`, por eso comparar `Integer` con `==` da resultados que sorprenden: compáralos con `equals`. `Boolean.valueOf` y el *pool* de literales de `String` siguen la misma idea.

## Parecidos razonables

| Patrón | Misma interfaz que el envuelto | Para qué |
|---|---|---|
| **Adapter** | No: ofrece **otra** interfaz | Hacer encajar algo incompatible |
| **Decorator** | Sí | **Añadir** comportamiento, combinable |
| **Proxy** | Sí | **Controlar el acceso** (perezoso, permisos, remoto, caché) |
| **Facade** | No: ofrece una interfaz **más simple** a un conjunto | Simplificar un subsistema |

Decorator y Proxy tienen una estructura casi idéntica; los distingue la **intención**: el decorador añade funcionalidad que el cliente elige apilar; el *proxy* gestiona el acceso al objeto, a menudo de forma transparente.

Los tres patrones añadidos después se confunden con otros por la forma:

| Pareja | En qué se parecen | Qué los distingue |
|---|---|---|
| **Bridge** frente a **Adapter** | En los dos, una clase delega en otra que tiene una interfaz distinta | Adapter se aplica **después**, para hacer encajar algo que ya existe; Bridge se diseña **antes**, para que abstracción e implementación crezcan por separado |
| **Composite** frente a **Decorator** | En los dos, un objeto implementa la misma interfaz que lo que contiene, y la estructura es recursiva | Decorator envuelve a **un** objeto para **añadirle** comportamiento; Composite agrupa a **muchos** hijos para **agregar** sus resultados |
| **Flyweight** frente a **Singleton** | En los dos se reutilizan instancias en lugar de crear otras nuevas | Singleton garantiza **una** instancia de una clase; Flyweight comparte **una instancia por cada valor** del estado intrínseco (un tipo de marcador, un número) |

## Puntos clave

- Adapter traduce una interfaz incompatible a la que espera el cliente.
- Decorator envuelve un objeto con la misma interfaz para añadir comportamiento; los decoradores se apilan.
- Proxy se pone delante de un objeto con su misma interfaz para controlar el acceso.
- Decorator y Proxy se parecen en la forma y se distinguen por la intención.
- Facade ofrece una operación simple sobre un subsistema complejo.
- Composite hace que hojas y compuestos compartan interfaz, para tratar igual una pieza y un árbol.
- Bridge separa dos dimensiones que varían por separado en dos jerarquías unidas por composición: las clases se suman en lugar de multiplicarse.
- Flyweight comparte el estado intrínseco, inmutable, entre muchos objetos y deja fuera el extrínseco; `Integer.valueOf` lo aplica de −128 a 127.
- Bridge se diseña de antemano y Adapter se aplica a posteriori; Composite agrega muchos hijos y Decorator añade comportamiento a uno.

## Referencias

- Refactoring.Guru, [Adapter](https://refactoring.guru/design-patterns/adapter), [Decorator](https://refactoring.guru/design-patterns/decorator), [Facade](https://refactoring.guru/design-patterns/facade) y [Proxy](https://refactoring.guru/design-patterns/proxy).
- Refactoring.Guru, [Bridge](https://refactoring.guru/design-patterns/bridge), [Composite](https://refactoring.guru/design-patterns/composite) y [Flyweight](https://refactoring.guru/design-patterns/flyweight).
- Oracle, documentación de Java SE 25: [`Integer.valueOf(int)`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Integer.html#valueOf(int)), [`java.awt.Container`](https://docs.oracle.com/en/java/javase/25/docs/api/java.desktop/java/awt/Container.html) y [`java.sql.Driver`](https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Driver.html).
