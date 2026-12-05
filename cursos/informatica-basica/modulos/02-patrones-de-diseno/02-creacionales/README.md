# Patrones creacionales

## Objetivos de aprendizaje

- **2.1** Usar Factory Method para que el cliente no decida qué clase concreta crear.
- **2.2** Usar Builder para construir objetos con muchos atributos opcionales y validarlos.
- **2.3** Explicar qué decide Singleton y por qué se considera un antipatrón.
- **2.4** Sustituirlo por una instancia única inyectada y, si no hay más remedio, escribirlo de forma segura.
- **2.5** Decidir dónde encaja una instancia única y en qué ámbito es única de verdad.
- **2.6** Usar Abstract Factory para crear familias de objetos que deben ir juntos y distinguirlo de Factory Method.
- **2.7** Usar Prototype para crear objetos copiando uno ya configurado, y copiar en Java sin `clone()`.
- **2.8** Explicar qué creacionales se usan más hoy y por qué otros se escriben poco.

> **Patrones creacionales de esta lección:** cómo se crean los objetos. Van de más a menos usados hoy; el porqué, en [De más a menos usado](#de-más-a-menos-usado).
>
> | Patrón | Problema que resuelve | Idea en una línea | Hoy |
> |---|---|---|---|
> | [Factory Method](#factory-method) | Qué clase concreta crear depende de un dato, y esa decisión no debe repartirse por el código | Un método decide qué crear y devuelve el tipo abstracto | Muy usado, sobre todo como método estático (`List.of`, `Path.of`) |
> | [Builder](#builder) | Un objeto con muchos atributos opcionales y reglas de validez entre ellos | Un objeto auxiliar acumula los datos y construye el resultado al final, validándolo | Útil con muchos opcionales; con pocos, basta un record o un constructor |
> | [Singleton](#singleton-una-sola-instancia-sí-acceso-global-no) | Que haya una sola instancia de algo compartido | La clase se crea a sí misma y se alcanza con `getInstance()` | Se evita el patrón; se usa una instancia única inyectada (ámbito singleton de Spring) |
> | [Abstract Factory](#abstract-factory) | Varios objetos relacionados deben crearse de la misma variante, sin mezclarlas | Una interfaz con un método de creación por producto; cada implementación crea una familia completa | En el JDK (`DocumentBuilderFactory`, `java.sql.Connection`); en aplicaciones, la familia se elige en la configuración |
> | [Prototype](#prototype) | Crear un objeto parecido a otro ya configurado sin repetir su configuración | Se copia un objeto existente y se ajusta la copia | Sin `clone()`: constructores de copia, `List.copyOf` y records con métodos `with…` |

## De más a menos usado

El orden de la lección es el de uso en el código actual: cuántas veces lo escribirás o te lo encontrarás en el JDK y en los frameworks. Conocer los últimos sigue sirviendo, porque dan nombre a soluciones que aparecen de vez en cuando y salen en revisiones y entrevistas.

1. **[Factory Method](#factory-method)**. Está en casi cualquier API: `List.of`, `Path.of`, `LocalDate.of` o `HttpClient.newHttpClient()` deciden qué clase concreta devolver. Lo escribes cada vez que un método estático o un *bean* de configuración elige la implementación.
2. **[Builder](#builder)**. Es la forma habitual de crear objetos con muchos opcionales: `HttpRequest.newBuilder()`, `StringBuilder`, `ProcessBuilder` o el `@Builder` de Lombok. Lo usas a diario y lo escribes cuando un constructor crece.
3. **[Singleton](#singleton-una-sola-instancia-sí-acceso-global-no)**. Una instancia única está en toda aplicación con Spring: es el ámbito por defecto. Lo que se evita es el patrón clásico con `getInstance()`, y entender por qué es de lo más preguntado sobre patrones.
4. **[Abstract Factory](#abstract-factory)**. Menos frecuente: solo hace falta cuando varios objetos deben ir juntos por familias (país, proveedor, tema visual). Hoy ese papel lo hace a menudo la configuración del contenedor (`@Profile`), aunque sigue en el JDK (`DocumentBuilderFactory`).
5. **[Prototype](#prototype)**. El menos escrito en Java: `clone()` se desaconseja y los records inmutables con métodos `with…` o los constructores de copia resuelven la copia sin jerarquía. Importa como idea, y en JavaScript, donde es el mecanismo del lenguaje.

## Factory Method

**Problema:** el cliente necesita un objeto, pero qué clase concreta crear depende de un dato (un formato, una configuración), y no quieres repartir esa decisión por todo el código.

**Solución:** un método decide qué crear y devuelve el tipo abstracto.

**Estructura genérica** (la del libro de la GoF):

```mermaid
classDiagram
    direction LR
    class Creador {
        <<abstract>>
        +operacion()
        +crearProducto() Producto
    }
    class CreadorConcreto {
        +crearProducto() Producto
    }
    class Producto {
        <<interface>>
    }
    class ProductoConcreto
    CreadorConcreto --|> Creador
    ProductoConcreto ..|> Producto
    Creador ..> Producto : usa
    CreadorConcreto ..> ProductoConcreto : crea
```

```nodos
Creador:
  concepto: factory-method
CreadorConcreto:
  titulo: Creador concreto
  texto: Sobrescribe crearProducto() y decide qué clase concreta se instancia. Es el único que la conoce.
Producto:
  titulo: Producto
  texto: El tipo abstracto con el que trabaja el creador y el resto del código. En el ejemplo, Exportador.
ProductoConcreto:
  titulo: Producto concreto
  texto: Una implementación de Producto. En el ejemplo, el exportador a CSV o el de JSON.
```

En el ejemplo de abajo no hay subclases: el método estático `exportadorPara` hace a la vez de creador y de creador concreto.

```java
interface Exportador { String exportar(Map<String, Integer> datos); }

static Exportador exportadorPara(String formato) {
    return switch (formato) {
        case "csv" -> d -> String.join("\n",
                d.entrySet().stream().map(e -> e.getKey() + "," + e.getValue()).toList());
        case "json" -> d -> d.toString();
        default -> throw new IllegalArgumentException("Formato desconocido: " + formato);
    };
}
```

El `switch` sigue existiendo, pero **en un solo sitio**. El resto del código pide `exportadorPara(formato)` y trabaja con `Exportador`. En el libro de la GoF, Factory Method es un método que las subclases sobrescriben; hoy se usa mucho la variante de **método de fábrica estático** que se ve aquí (`List.of`, `Optional.of` en Java son ejemplos).

## Builder

**Problema:** un objeto tiene muchos atributos, varios opcionales, y reglas de validez entre ellos. Un constructor con siete parámetros es ilegible (`new Pedido("ana", lineas, true, null, null, false, "x")`) y propenso a errores.

**Solución:** un objeto auxiliar acumula los datos paso a paso y construye el resultado al final, **validándolo**.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Builder {
        -obligatorios
        -opcionales
        +opcionA() Builder
        +opcionB() Builder
        +build() Producto
    }
    class Producto {
        <<inmutable>>
        -campos final
    }
    Cliente --> Builder : configura paso a paso
    Builder ..> Producto : valida y crea
```

```nodos
Cliente:
  titulo: Cliente
  texto: Encadena las llamadas que necesita y termina con build(). No ve el constructor de Producto.
Builder:
  concepto: builder
Producto:
  titulo: Producto
  texto: Se crea de una vez, ya validado, y por eso puede ser inmutable. En el ejemplo, Pedido.
```

Es la variante «fluida» que se usa hoy. El libro de la GoF añade un **director** que sabe en qué orden llamar a los pasos, y builders intercambiables que producen representaciones distintas.

Así se usa y así se escribe:

```java
Pedido p = Pedido.para("ana")
        .linea("libro")
        .urgente()
        .build();               // ana [libro] URGENTE

Pedido.para("luis").build();    // IllegalStateException: un pedido necesita al menos una línea
```

```java
static final class Builder {
    private final String cliente;
    private final List<String> lineas = new ArrayList<>();
    private boolean urgente;
    private String nota;

    Builder linea(String l) { lineas.add(l); return this; }
    Builder urgente() { urgente = true; return this; }
    Builder nota(String n) { nota = n; return this; }

    Pedido build() {
        if (lineas.isEmpty()) throw new IllegalStateException("Un pedido necesita al menos una línea");
        return new Pedido(this);
    }
}
```

El objeto resultante (`Pedido`) puede ser **inmutable**: todos sus campos son `final` y se rellenan en un solo paso. Con pocos atributos obligatorios, un `record` o un constructor normal es mejor que un Builder.

## Singleton: una sola instancia sí, acceso global no

**Intención:** garantizar que una clase tiene **una sola instancia** con un punto de acceso global (`Configuracion.getInstance()`).

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class ClienteA
    class ClienteB
    class Singleton {
        -instancia Singleton$
        -Singleton()
        +getInstance()$ Singleton
    }
    ClienteA ..> Singleton : getInstance()
    ClienteB ..> Singleton : getInstance()
```

```nodos
ClienteA:
  titulo: Un cliente
  texto: Llega a la instancia por un método estático, así que la dependencia no aparece en su constructor ni en su firma.
ClienteB:
  titulo: Otro cliente
  texto: Comparte la misma instancia y su estado. Lo que cambie uno lo ve el otro, también entre pruebas.
Singleton:
  concepto: singleton
```

El constructor es privado y la instancia es un atributo estático (subrayado en el diagrama).

### Tres decisiones en una sola clase

Singleton se suele resumir como «el antipatrón», pero eso esconde lo interesante. La clase toma **tres decisiones distintas** a la vez, y no todas son malas:

| Decisión | Qué dice Singleton | ¿Es el problema? |
|---|---|---|
| **Cardinalidad**: cuántas instancias hay | Una | No. Un pool de conexiones, un cliente HTTP o una caché compartida deben ser únicos, y eso es una decisión de diseño legítima |
| **Ciclo de vida**: quién la crea y cuándo | La propia clase, la primera vez que alguien la pide | Sí. La clase decide algo que depende de la aplicación que la usa, no de ella |
| **Acceso**: cómo llega a ella quien la usa | Un método estático, desde cualquier sitio | Sí. Es una variable global con otro nombre |

Lo que se critica no es que haya **una** instancia, sino que la clase se encargue de serlo y que cualquiera pueda alcanzarla sin declararlo. Lo que se propone hoy conserva la primera decisión y saca las otras dos de la clase.

### Por qué se considera un antipatrón

Todos estos problemas se han reproducido en un laboratorio con OpenJDK 25.0.5:

| Problema | Qué pasa | En el laboratorio |
|---|---|---|
| Dependencias ocultas | El constructor de `Pedidos` no dice que usa pagos, reloj o configuración; hay que leer todo su código para saberlo | Un método `vencida()` que llama a `LocalDate.now()` da un resultado distinto según el día en que se ejecute la prueba |
| Estado global compartido | Lo que cambia una parte del programa lo ve el resto, también de una prueba a la siguiente. El orden de las pruebas pasa a importar | — |
| Pruebas difíciles | No se puede pasar un doble: `getInstance()` siempre devuelve el real | Con un `Clock` inyectado, la misma comprobación da `false` el 30 de noviembre y `true` el 1 de diciembre, siempre |
| Concurrencia | La inicialización perezosa sin sincronizar crea varias instancias | Con 8 hilos a la vez, 321, 345 y 319 de 1000 rondas acabaron con más de una instancia (hasta 8) |
| No es tan único como parece | La garantía es «una por cargador de clases», y la reflexión salta el constructor privado | Dos cargadores dieron dos instancias distintas; `setAccessible(true)` creó una segunda |
| Mezcla responsabilidades | La clase hace su trabajo y además controla cuántas copias de sí misma existen | — |

La concurrencia es el riesgo más traicionero, porque no falla siempre:

```java
static Perezoso getInstance() {
    if (instancia == null) instancia = new Perezoso();   // dos hilos pueden ver null a la vez
    return instancia;
}
```

Sin ninguna pausa artificial, falló en un tercio de las rondas. Con una pausa de 1 ms en el constructor, que simula una inicialización que lee un fichero o abre una conexión, falló en las 1000.

### Lo que se propone: una instancia única gestionada desde fuera

La alternativa es **inyección de dependencias** con una **raíz de composición**. La raíz es el único lugar del programa que crea los objetos y los conecta: el `main`, o en Spring una clase `@Configuration`. Crea **una** instancia y se la **pasa** por el constructor a quien la necesita, a través de una interfaz.

```mermaid
flowchart LR
    RAIZ["<b>Raíz de composición</b><br/>@Configuration o main"]
    INST["<b>ClientePagos</b><br/>una sola instancia"]
    INT["<b>Pagos</b><br/>interfaz"]
    PED["<b>Pedidos</b><br/>Pedidos(Pagos, Clock)"]
    FAC["<b>Facturas</b><br/>Facturas(Pagos)"]
    PRU["<b>Prueba</b><br/>new Pedidos(falso, relojFijo)"]
    FAL["<b>PagosFalso</b><br/>doble de prueba"]
    RAIZ -->|crea una vez| INST
    INST -.->|implementa| INT
    RAIZ -->|inyecta la misma| PED
    RAIZ -->|inyecta la misma| FAC
    PED -->|depende de| INT
    FAC -->|depende de| INT
    PRU -->|crea| FAL
    FAL -.->|implementa| INT
    PRU -->|inyecta| PED
    class RAIZ proceso
    class INST componente
    class INT idea
    class PED,FAC servicio
    class PRU actor
    class FAL dato
    class RAIZ,INT foco
```

```nodos
RAIZ:
  concepto: raiz-de-composicion
INST:
  titulo: La instancia única
  texto: Sigue habiendo una sola, pero es una clase normal, con constructor público y sin nada estático. Que sea única lo decide la raíz, no ella.
INT:
  titulo: La interfaz
  texto: Pedidos y Facturas dependen de ella, no de ClientePagos. Es lo que permite cambiar la implementación sin tocarlos.
PED:
  titulo: Un cliente con la dependencia a la vista
  texto: Su constructor dice exactamente qué necesita. No puede usar nada que no le hayan pasado.
FAC:
  titulo: Otro cliente
  texto: Recibe la misma instancia que Pedidos. En el laboratorio, Spring creó ClientePagos una sola vez para los dos.
PRU:
  titulo: La prueba
  texto: Construye Pedidos a mano con lo que quiere. No necesita Spring ni reiniciar ningún estado global.
FAL:
  titulo: El doble
  texto: Una implementación falsa de Pagos que no cobra de verdad y registra qué se le pidió.
```

En Spring, un *bean* es único por defecto (ámbito `singleton`), pero la clase no sabe nada de eso.

#### El mismo caso, antes y después, en Spring Boot

**Antes: Singleton clásico.**

```java
public class ClientePagos {
    private static final ClientePagos INSTANCIA = new ClientePagos();
    private ClientePagos() { }                                  // nadie más puede crearlo
    public static ClientePagos getInstance() { return INSTANCIA; }

    public void cobrar(String pedido, BigDecimal importe) { /* llama a la pasarela real */ }
}

public class ServicioPedidos {
    public void confirmar(String pedido, BigDecimal importe) {
        ClientePagos.getInstance().cobrar(pedido, importe);     // dependencia escondida
    }
}
```

Desde fuera, nada dice que `ServicioPedidos` cobre. En una prueba no hay forma de evitar el cobro real, porque `getInstance()` siempre devuelve el cliente de verdad. Y cualquier clase del programa puede llamar a `ClientePagos.getInstance()`.

**Después: Spring Boot con inyección por constructor.**

```java
public interface Pagos {                                        // 1. una interfaz
    void cobrar(String pedido, BigDecimal importe);
}

@Component                                                      // 2. Spring crea UNA instancia
public class ClientePagos implements Pagos {
    public void cobrar(String pedido, BigDecimal importe) { /* pasarela real */ }
}

@Service
public class ServicioPedidos {
    private final Pagos pagos;

    public ServicioPedidos(Pagos pagos) {                       // 3. la recibe por el constructor
        this.pagos = pagos;
    }

    public void confirmar(String pedido, BigDecimal importe) {
        pagos.cobrar(pedido, importe);
    }
}

@Service
public class ServicioDevoluciones {
    private final Pagos pagos;

    public ServicioDevoluciones(Pagos pagos) {                  // recibe la MISMA instancia
        this.pagos = pagos;
    }
}
```

Al arrancar, Spring ve `@Component` en `ClientePagos` y crea **una** instancia, porque el ámbito por defecto es `singleton`. Después ve que `ServicioPedidos` y `ServicioDevoluciones` piden un `Pagos` en su constructor y les pasa **esa misma**. Con un solo constructor no hace falta `@Autowired`. `ClientePagos` es una clase normal: no tiene nada estático ni constructor privado. Que sea única lo decide Spring, no ella.

Lo que se gana es la prueba, que no necesita Spring y no cobra de verdad:

```java
class ServicioPedidosTest {

    @Test
    void confirmarCobraElImporte() {
        var pagosFalso = new PagosFalso();
        var servicio = new ServicioPedidos(pagosFalso);         // sin Spring, sin getInstance()

        servicio.confirmar("P-1", new BigDecimal("25.00"));

        assertEquals(List.of("P-1:25.00"), pagosFalso.cobros);
    }

    static class PagosFalso implements Pagos {
        final List<String> cobros = new ArrayList<>();
        public void cobrar(String pedido, BigDecimal importe) { cobros.add(pedido + ":" + importe); }
    }
}
```

Con Spring Boot 4.2.0, la aplicación del laboratorio informó al arrancar, y la prueba pasó (`Tests run: 1, Failures: 0`):

```text
ClientePagos creados: 1
Pedidos y Devoluciones comparten la instancia: true
Ámbito de ClientePagos: singleton
```

| | Singleton clásico | Spring Boot |
|---|---|---|
| ¿Cuántas instancias? | Una | Una |
| ¿Quién la crea? | La propia clase | Spring |
| ¿Cómo llega a quien la usa? | `getInstance()`, desde cualquier sitio | Por el constructor, a la vista en la firma |
| ¿Se puede sustituir en una prueba? | No | Sí: se pasa otra implementación |

Cuando la clase no es tuya y no puedes anotarla (un cliente de una biblioteca, un `Clock`), se declara con un método `@Bean` en una clase `@Configuration`. El efecto es el mismo:

```java
@Configuration
class Config {
    @Bean Clock reloj() { return Clock.systemUTC(); }
    @Bean @Scope("prototype") Carrito carrito() { return new Carrito(); }
}
```

La unicidad es ahora **configuración**: cambiar `Carrito` de una instancia única a una nueva cada vez es cambiar su ámbito, sin tocar la clase. En otro laboratorio con Spring Framework 7.1.0, dos peticiones de `Carrito` dieron dos instancias distintas, y `new ClientePagos()` seguía permitido fuera del contenedor.

| Ámbito de Spring | Instancias | Uso típico |
|---|---|---|
| `singleton` (por defecto) | Una por contenedor | Servicios sin estado, clientes de otros sistemas, pools |
| `prototype` | Una cada vez que se pide | Objetos con estado propio de quien los usa |
| `request`, `session` | Una por petición HTTP o por sesión | Datos de la petición o del usuario en aplicaciones web |

Un *bean* `singleton` lo comparten todos los hilos que atienden peticiones. Por eso tiene que **no tener estado mutable** o protegerlo: un campo `usuarioActual` en un servicio único mezcla los datos de dos peticiones simultáneas. Es el mismo error del Singleton clásico, ahora dentro del contenedor.

Sin *framework* es lo mismo, escrito a mano en el `main`. El tema **Arquitectura hexagonal** desarrolla la raíz de composición, y **Principios SOLID**, la inversión de dependencias.

### Dos cosas distintas con el mismo nombre

Hay dos «singleton», y la confusión es habitual porque Spring usa la misma palabra:

| | Patrón Singleton | Ámbito singleton |
|---|---|---|
| Otros nombres | Singleton de la GoF, Singleton clásico | *Bean* singleton (Spring), *singleton lifetime* (.NET), estilo de vida Singleton |
| Qué es | Un patrón de diseño: la clase se encarga de ser única | Una opción de configuración del contenedor: cuántas instancias crea de un componente |
| Quién garantiza la unicidad | La propia clase, con constructor privado y campo estático | El contenedor de inyección de dependencias |
| Única por | Cargador de clases | Contenedor y definición de *bean* |
| Cómo se llega a ella | `getInstance()`, desde cualquier sitio | Inyectada por el constructor |
| Valoración | Se evita salvo en los casos de la tabla de abajo | Es lo normal: el ámbito por defecto en Spring |

La documentación de Spring lo dice expresamente: su concepto de *bean* singleton **es distinto** del patrón Singleton de la GoF. El patrón fija en el código que haya una sola instancia por cargador de clases; el ámbito singleton de Spring es «por contenedor y por *bean*». La de .NET va más allá y recomienda no implementar el patrón Singleton y dejar que el contenedor gestione el ciclo de vida.

«Por *bean*» quiere decir por **definición**, no por clase. En el laboratorio, dos métodos `@Bean` que devuelven la misma clase dieron dos instancias, las dos de ámbito singleton:

```java
@Configuration
class Clientes {
    @Bean ClienteHttp europa() { return new ClienteHttp("https://eu.ejemplo"); }
    @Bean ClienteHttp america() { return new ClienteHttp("https://us.ejemplo"); }
}
```

```text
Dos beans singleton de ClienteHttp, misma instancia: false
europa pedido dos veces, misma instancia: true
```

Para hablar sin ambigüedad: **«patrón Singleton»** para el de `getInstance()`, que es el que se critica, y **«ámbito singleton»** o **«*bean* singleton»** para la instancia única que crea e inyecta el contenedor. Cuando alguien dice «evita los Singleton», se refiere al primero. Cuando dice «los servicios de Spring son singleton», se refiere al segundo, y es la solución recomendada.

### Si de verdad hace falta un Singleton clásico

A veces no hay contenedor ni `main` propio: una biblioteca, un agente de la JVM o un recurso del proceso que tiene que estar disponible antes que nada. Entonces conviene escribirlo bien:

```java
// 1. Enum: la forma que recomienda Joshua Bloch en «Effective Java»
enum Registro {
    INSTANCIA;
    void anotar(String s) { /* ... */ }
}

// 2. Holder: perezoso y seguro con hilos, sin sincronizar a mano
final class Configuracion {
    private Configuracion() { }
    private static class Holder { static final Configuracion INSTANCIA = new Configuracion(); }
    static Configuracion getInstance() { return Holder.INSTANCIA; }
}
```

| Variante | Perezosa | Segura con hilos | Resiste la reflexión |
|---|---|---|---|
| `if (instancia == null)` sin sincronizar | Sí | **No**: hasta 8 instancias en el laboratorio | No |
| Campo `static final` inicializado al cargar la clase | No: se crea al usar la clase por primera vez, la pida o no | Sí | No |
| Holder | Sí | Sí: 1 instancia con 8 hilos en todas las pruebas | No |
| Enum | No | Sí | Sí: `IllegalArgumentException: Cannot reflectively create enum objects` |
| Doble comprobación con `volatile` | Sí | Sí, solo con `volatile` | No |

El holder funciona porque la JVM garantiza que **inicializa cada clase una sola vez**, aunque varios hilos la usen a la vez, y la clase interna no se carga hasta la primera llamada a `getInstance()`. La doble comprobación (`if` fuera y dentro de un `synchronized`) solo es correcta con `volatile` en el campo; sin él, otro hilo puede ver la referencia antes de que el objeto esté construido del todo. Con el holder disponible, no hace falta.

Aun bien escrito, sigue siendo acceso global. Hay que usarlo solo donde ese acceso no hace daño.

### Dónde encaja y dónde no

La pregunta útil no es «¿Singleton sí o no?», sino **qué tiene la instancia** y **quién necesita cambiarla**:

```mermaid
flowchart TD
    P1{"<b>¿Tiene estado mutable<br/>o efectos externos?</b>"}
    C1["<b>Constante compartida</b><br/>enum, static final"]
    P2{"<b>¿Hay que cambiarla en pruebas<br/>o según el entorno?</b>"}
    C2["<b>Bean único inyectado</b><br/>ámbito singleton"]
    C3["<b>Acceso estático aceptable</b><br/>logger, Runtime"]
    P3{"<b>¿Debe ser única entre<br/>varias réplicas?</b>"}
    C4["<b>Coordinación distribuida</b><br/>elección de líder, lease, cerrojo"]
    P1 -->|no| C1
    P1 -->|sí| P2
    P2 -->|sí| P3
    P2 -->|no| C3
    P3 -->|no| C2
    P3 -->|sí| C4
    class P1,P2,P3 decision
    class C1 dato
    class C2 componente
    class C3 aviso
    class C4 servicio
    class C2 foco
```

```nodos
P1:
  titulo: Estado y efectos
  texto: Un objeto inmutable y sin efectos se puede compartir sin riesgo. Un estado global que nadie puede cambiar es solo una constante.
C1:
  titulo: Constante compartida
  texto: Comparator.naturalOrder(), List.of() vacío o un enum de estrategias sin estado. Que sean únicos solo ahorra memoria.
P2:
  titulo: ¿Hay que sustituirla?
  texto: Si una prueba necesita un doble, o producción y desarrollo usan implementaciones distintas, el acceso estático estorba.
C2:
  concepto: inyeccion-de-dependencias
C3:
  titulo: Acceso estático aceptable
  texto: Infraestructura transversal cuyo comportamiento se configura fuera del código y no cambia los resultados de negocio, como el logger.
P3:
  titulo: ¿Única en qué ámbito?
  texto: Un bean singleton es único en su contenedor. Con tres réplicas del servicio hay tres instancias.
C4:
  titulo: Coordinación distribuida
  texto: Si una tarea debe ejecutarse una sola vez en todo el sistema, la unicidad no la da ningún patrón de código. Hace falta un líder o un cerrojo compartido.
```

| Encaja | Por qué |
|---|---|
| Objetos inmutables y sin estado: `Comparator.naturalOrder()`, `Collections.emptyList()`, un enum de estrategias | No hay estado que se arrastre entre pruebas ni que se corrompa con hilos |
| Recursos que **son** únicos en el proceso: `Runtime.getRuntime()` | Representan algo que existe una vez por JVM; el JDK los expone así |
| Registro (*logging*): `private static final Logger log = LoggerFactory.getLogger(...)` | Es transversal, se configura fuera y no cambia el resultado del programa. Es la excepción más aceptada |
| Bibliotecas y agentes sin raíz de composición propia | No controlan cómo se arranca la aplicación que las usa. Mejor con enum u holder |

| No encaja | Qué hacer |
|---|---|
| Configuración de negocio leída desde cualquier sitio | Un objeto de configuración inyectado (en Spring, `@ConfigurationProperties`) |
| Repositorios, clientes de otros servicios, colas | *Beans* únicos inyectados por interfaz |
| La fecha y la hora | Inyectar un `Clock`, como en el laboratorio |
| Usuario actual, *tenant* o datos de la petición | Ámbito `request` o pasarlos como parámetro; nunca un campo de un objeto compartido |
| Cachés con estado | Un *bean* inyectado, con su política de caducidad y su seguridad con hilos |
| Algo que debe ser único entre varias instancias del servicio | Coordinación distribuida; el Singleton no llega |

### La visión de arquitecto: ¿única en qué ámbito?

«Una sola instancia» siempre es relativo a algo. El laboratorio lo muestra en dos niveles, y en producción hay más:

| Ámbito | Instancias reales | Ejemplo |
|---|---|---|
| Cargador de clases | Una por cargador | Dos cargadores dieron dos `Registro` distintos. Pasa en servidores de aplicaciones y en sistemas de plugins |
| Contenedor de Spring | Una por contexto | Dos contextos dieron dos `Pagos`. Pasa en pruebas que levantan varios contextos |
| Proceso (JVM) | Una por proceso | Lo que suele imaginarse al decir «Singleton» |
| Réplica | Una por réplica | Con 3 pods en Kubernetes, 3 instancias |
| Sistema | Una en todo el despliegue | Solo con coordinación entre réplicas |

El fallo clásico al escalar: una tarea programada que envía las facturas del día vive en un *bean* único, y funciona mientras hay una réplica. Al pasar a tres, **se envían tres veces**. El código no ha cambiado; ha cambiado el ámbito en el que «único» era cierto.

```mermaid
flowchart LR
    subgraph SIN["<b>Sin coordinación</b>"]
        R1["<b>Réplica 1</b><br/>tarea de las 02:00"]
        R2["<b>Réplica 2</b><br/>tarea de las 02:00"]
        R3["<b>Réplica 3</b><br/>tarea de las 02:00"]
    end
    subgraph CON["<b>Con un lease</b>"]
        L1["<b>Réplica 1</b><br/>tiene el lease: ejecuta"]
        L2["<b>Réplica 2</b><br/>espera"]
        L3["<b>Réplica 3</b><br/>espera"]
        LEASE["<b>Lease</b><br/>Kubernetes, etcd o una fila en la base de datos"]
    end
    ENV["<b>3 envíos</b>"]
    UNO["<b>1 envío</b>"]
    R1 --> ENV
    R2 --> ENV
    R3 --> ENV
    L1 -->|renueva| LEASE
    L2 -.->|lo intenta| LEASE
    L3 -.->|lo intenta| LEASE
    L1 --> UNO
    class R1,R2,R3 servicio
    class L1 accion
    class L2,L3 servicio
    class LEASE dato
    class ENV aviso
    class UNO accion
    class ENV,LEASE foco
```

```nodos
R1:
  titulo: Cada réplica tiene su bean
  texto: El bean es único en su contenedor, y cada réplica tiene el suyo. Las tres ejecutan la tarea.
SIN:
  titulo: Sin coordinación
  texto: Lo que pasa al escalar un servicio que confiaba en que su bean era único.
R2:
  titulo: Segunda réplica
  texto: Misma imagen, mismo código y su propio bean. No sabe que existen las otras.
R3:
  titulo: Tercera réplica
  texto: También ejecuta la tarea a la misma hora.
CON:
  titulo: Con un lease
  texto: Las réplicas compiten por un mismo lease y solo la que lo tiene ejecuta la tarea.
L3:
  titulo: Otra réplica en espera
  texto: Intenta tomar el lease periódicamente. Mientras el líder lo renueve, no lo consigue.
ENV:
  titulo: El efecto duplicado
  texto: Tres envíos de las mismas facturas. Ningún patrón de código lo evita, porque las tres réplicas no comparten memoria.
LEASE:
  titulo: El lease
  texto: Un derecho con caducidad que solo puede tener una réplica a la vez y que hay que renovar. Si su dueño cae, caduca y lo toma otra.
L1:
  titulo: El líder
  texto: Solo quien tiene el lease ejecuta la tarea. Kubernetes ofrece el objeto Lease para elegir líder entre réplicas.
L2:
  titulo: Las demás réplicas
  texto: Siguen atendiendo peticiones normales y solo esperan para la tarea. Si el líder cae, una de ellas toma el relevo.
UNO:
  titulo: Un solo envío
  texto: Aun así, la tarea debe ser idempotente; un líder que pierde el lease a mitad de la ejecución puede dejarla a medias.
```

La unicidad en todo el sistema es un problema de **sistemas distribuidos**, no de diseño de clases: elección de líder, *leases* y cerrojos con caducidad. El tema **Sistemas distribuidos** los explica con un clúster de etcd. Incluso con líder, la tarea debe ser **idempotente**, porque un líder que se queda aislado puede seguir creyendo que lo es durante unos segundos.

| Requisito | Solución |
|---|---|
| Un objeto compartido dentro de un proceso | *Bean* `singleton` inyectado |
| Una sola instancia en una biblioteca sin contenedor | Enum u holder |
| Una tarea que se ejecuta una sola vez entre réplicas | Elección de líder o cerrojo distribuido con caducidad, y tarea idempotente |
| Un dato que todas las réplicas deben ver igual | Un almacén compartido (base de datos, Redis), no memoria del proceso |

## Abstract Factory

**Problema:** el programa necesita varios objetos relacionados que solo funcionan bien juntos, como el cálculo de impuestos y la numeración de facturas de un mismo país. Si cada uno se elige por separado, nada impide mezclar el IVA español con la numeración portuguesa.

**Solución:** una interfaz con un método de creación por cada producto de la **familia**; cada implementación crea todos los productos de una misma variante.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class FabricaAbstracta {
        <<interface>>
        +crearProductoA() ProductoA
        +crearProductoB() ProductoB
    }
    class FabricaConcreta
    class ProductoA {
        <<interface>>
    }
    class ProductoB {
        <<interface>>
    }
    class ProductoA1
    class ProductoB1
    FabricaConcreta ..|> FabricaAbstracta
    ProductoA1 ..|> ProductoA
    ProductoB1 ..|> ProductoB
    Cliente --> FabricaAbstracta : usa
    Cliente ..> ProductoA : usa
    Cliente ..> ProductoB : usa
    FabricaConcreta ..> ProductoA1 : crea
    FabricaConcreta ..> ProductoB1 : crea
```

```nodos
Cliente:
  titulo: Cliente
  texto: Recibe una fábrica y le pide los productos. Solo conoce las interfaces, así que no puede mezclar variantes por error. En el ejemplo, Facturacion.
FabricaAbstracta:
  concepto: abstract-factory
FabricaConcreta:
  titulo: Fábrica concreta
  texto: Una por variante. Crea todos los productos de su familia, y solo de ella. En el ejemplo, FiscalidadEspana o FiscalidadPortugal.
ProductoA:
  titulo: Producto abstracto A
  texto: Uno de los tipos de la familia, visto desde el cliente. En el ejemplo, Impuestos.
ProductoB:
  titulo: Producto abstracto B
  texto: Otro tipo de la familia, que debe ir con un A de la misma variante. En el ejemplo, Numeracion.
ProductoA1:
  titulo: Producto concreto A1
  texto: La implementación de A para una variante. En el ejemplo, el IVA del 21 %.
ProductoB1:
  titulo: Producto concreto B1
  texto: La implementación de B para la misma variante. En el ejemplo, la serie ES-000001.
```

Así queda con un caso concreto, la fiscalidad de las facturas por país:

```java
// Productos abstractos de la familia
interface Impuestos { BigDecimal aplicar(BigDecimal base); }
interface Numeracion { String formatear(int n); }

// Fábrica abstracta: un método por producto
interface FiscalidadPais {
    Impuestos impuestos();
    Numeracion numeracion();
}

// Fábricas concretas: cada una crea una familia completa y coherente
record FiscalidadEspana() implements FiscalidadPais {
    public Impuestos impuestos() { return base -> base.multiply(new BigDecimal("1.21")); }
    public Numeracion numeracion() { return n -> "ES-%06d".formatted(n); }
}

record FiscalidadPortugal() implements FiscalidadPais {
    public Impuestos impuestos() { return base -> base.multiply(new BigDecimal("1.23")); }
    public Numeracion numeracion() { return n -> "PT-%06d".formatted(n); }
}

// El cliente solo ve interfaces: no sabe de qué país es
record Facturacion(FiscalidadPais pais) {
    String emitir(int n, BigDecimal base) {
        return pais.numeracion().formatear(n) + " " + pais.impuestos().aplicar(base);
    }
}
```

La familia se elige **una vez**, al arrancar, y se pasa al cliente:

```java
FiscalidadPais pais = switch (config.pais()) {
    case "ES" -> new FiscalidadEspana();
    case "PT" -> new FiscalidadPortugal();
    default -> throw new IllegalArgumentException("País sin fiscalidad: " + config.pais());
};
new Facturacion(pais).emitir(7, new BigDecimal("100.00"));   // ES-000007 121.0000
```

Añadir Francia es añadir una fábrica concreta con sus productos, sin tocar `Facturacion`. Añadir un producto nuevo a la familia (por ejemplo, el texto legal del pie) es más caro: cambia la interfaz `FiscalidadPais` y **todas** sus implementaciones. Es la asimetría conocida del patrón: crecer en variantes es fácil; crecer en productos, no.

**Cuándo usarlo:** cuando hay dos o más productos que varían **juntos** y mezclarlos es un error: la fiscalidad de un país, los componentes visuales de un tema claro u oscuro, los objetos de acceso a datos de un proveedor de base de datos.

**Cuándo no:** si solo hay un producto que varía, basta Factory Method. Si las variantes no tienen que ir juntas, cada pieza se puede inyectar por separado. Con una sola variante y sin otra a la vista, la interfaz es una capa que no aporta nada.

**Cómo aparece hoy:**

- En el JDK, `javax.xml.parsers.DocumentBuilderFactory.newInstance()` devuelve la fábrica de la implementación XML configurada, y `javax.xml.transform.TransformerFactory` hace lo mismo para las transformaciones. En JDBC, cada controlador da su propia `java.sql.Connection`, que crea objetos de la misma familia: `createStatement()`, `prepareStatement(...)`, `createBlob()`.
- En Swing, cada `javax.swing.LookAndFeel` aporta, con sus `UIDefaults`, los delegados de dibujo (`ComponentUI`) de todos los componentes con un mismo estilo.
- En aplicaciones con Spring, la fábrica suele ser un *bean* elegido en la configuración (con `@Profile` o, en Spring Boot, `@ConditionalOnProperty`). El `switch` de arriba lo hace el contenedor.

Las fábricas concretas suelen implementar cada método como un Factory Method, y basta una instancia de cada una, que en Spring es un *bean* del ámbito por defecto.

| | Factory Method | Abstract Factory |
|---|---|---|
| Qué crea | **Un** producto | Una **familia** de productos relacionados |
| Forma | Un método (a menudo estático, o sobrescrito por subclases) | Un objeto con varios métodos de creación |
| Cómo varía | Por herencia o por un parámetro del método | Pasando al cliente otra fábrica (composición) |
| Qué garantiza | Que el cliente no conozca la clase concreta | Eso, y además que los productos sean de la misma variante |
| Ejemplo | `exportadorPara("csv")` | `FiscalidadPais` con `impuestos()` y `numeracion()` |

## Prototype

**Problema:** hace falta un objeto muy parecido a otro que ya existe y que costó configurar, como un contrato de alquiler a partir de la plantilla del despacho. Construirlo desde cero obliga a repetir esa configuración y a conocer su clase concreta.

**Solución:** se **copia** un objeto ya configurado, el prototipo, y se ajusta la copia.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Registro {
        -prototipos Map
        +obtener(clave) Prototipo
    }
    class Prototipo {
        <<interface>>
        +copiar() Prototipo
    }
    class PrototipoConcreto {
        -campos
        +copiar() Prototipo
    }
    PrototipoConcreto ..|> Prototipo
    Registro o-- Prototipo : guarda
    Cliente --> Registro : pide por clave
    Cliente ..> Prototipo : copia y ajusta
```

```nodos
Cliente:
  titulo: Cliente
  texto: Pide un prototipo por su nombre, lo copia y cambia lo que necesita. No llama a ningún constructor de la clase concreta.
Registro:
  titulo: Registro de prototipos
  texto: Guarda objetos ya configurados con una clave. Es opcional; en el ejemplo, un Map de plantillas.
Prototipo:
  concepto: prototype
PrototipoConcreto:
  titulo: Prototipo concreto
  texto: Sabe copiarse a sí mismo, incluido lo que no es visible desde fuera. En el ejemplo, Plantilla.
```

Así queda con un caso concreto, plantillas de contratos. En Java moderno el prototipo suele ser un **record inmutable**, y la copia ajustada la dan sus métodos `with…` (aquí, `conTitulo` y `conClausula`), que devuelven un record nuevo con un campo cambiado:

```java
record Plantilla(String titulo, List<String> clausulas, boolean firmaDigital) {
    Plantilla { clausulas = List.copyOf(clausulas); }       // copia defensiva e inmutable

    Plantilla conTitulo(String t) { return new Plantilla(t, clausulas, firmaDigital); }

    Plantilla conClausula(String c) {
        var nuevas = new ArrayList<>(clausulas);
        nuevas.add(c);
        return new Plantilla(titulo, nuevas, firmaDigital);
    }
}

// Registro de prototipos: objetos ya configurados
Map<String, Plantilla> prototipos = Map.of(
        "alquiler", new Plantilla("Alquiler", List.of("Objeto", "Duración", "Fianza"), true),
        "servicios", new Plantilla("Servicios", List.of("Objeto", "Precio"), false));

Plantilla p = prototipos.get("alquiler").conTitulo("Alquiler local 3B").conClausula("Mascotas");
// p.clausulas()                         -> [Objeto, Duración, Fianza, Mascotas]
// prototipos.get("alquiler").clausulas() -> [Objeto, Duración, Fianza], intacto
```

Como el record es inmutable, la copia puede **compartir** la lista con el original sin riesgo: nadie puede cambiarla. Solo se crea una lista nueva cuando hay que modificarla.

### El problema de `clone()` en Java

Java trae el patrón de serie: `Object.clone()` y la interfaz `Cloneable`. Joshua Bloch, en *Effective Java* («Override clone judiciously»), desaconseja usarlos en código nuevo, y el motivo se ve en pocas líneas:

```java
class Formulario implements Cloneable {
    final List<String> campos = new ArrayList<>();

    @Override public Formulario clone() {
        try { return (Formulario) super.clone(); }          // copia campo a campo
        catch (CloneNotSupportedException e) { throw new AssertionError(e); }
    }
}

var original = new Formulario();
original.campos.add("nombre");
var copia = original.clone();
copia.campos.add("email");
System.out.println(original.campos);    // [nombre, email]: comparten la misma lista
```

| Problema de `clone()` | Por qué |
|---|---|
| **Copia superficial** por defecto | Copia las referencias, no los objetos a los que apuntan. Original y copia comparten la lista |
| Choca con `final` | Para hacer una **copia profunda** habría que asignar una lista nueva al campo de la copia, y un campo `final` no se puede reasignar fuera del constructor |
| `Cloneable` no declara `clone()` | Es una interfaz vacía que solo cambia el comportamiento de `Object.clone()`; sin ella, lanza `CloneNotSupportedException` |
| Crea el objeto sin pasar por un constructor | Se salta las validaciones que el constructor hace |

La alternativa que propone Bloch es un **constructor de copia** (o un método estático de copia), que es código normal, respeta `final` y decide qué se copia en profundidad:

```java
Formulario(Formulario otro) { this.campos = new ArrayList<>(otro.campos); }
```

Es lo que hacen las colecciones del JDK: `new ArrayList<>(otra)`, `new HashMap<>(otro)` o, para copias inmutables, `List.copyOf` y `Map.copyOf`. La excepción en la que `clone()` sí es cómodo son los arrays: `int[] copia = original.clone();` funciona sin conversión ni excepciones.

**Cuándo usarlo:** cuando hay un catálogo de objetos preconfigurados (plantillas, configuraciones por defecto, figuras de un editor) y se crean variantes a partir de ellos, o cuando crear el objeto desde cero es caro (lee de disco, hace cálculos) y copiarlo no.

**Cuándo no:** si el objeto se crea con un constructor sencillo, copiar no ahorra nada. Si tiene muchas referencias a objetos mutables, decidir qué se copia en profundidad y qué se comparte es fácil de hacer mal.

**Cómo aparece hoy:** rara vez como jerarquía con `copiar()`. Se ve en los records con métodos `with…`, en los constructores de copia y en las copias de colecciones. En JavaScript, la herencia por prototipos lleva la idea al lenguaje: `Object.create(proto)` crea un objeto que delega en otro. El ámbito `prototype` de Spring, en cambio, **no copia** nada: crea una instancia nueva con el constructor cada vez que se pide el *bean*; solo comparte el nombre.

| | Builder | Prototype |
|---|---|---|
| Punto de partida | Nada: se rellenan los datos uno a uno | Un objeto ya configurado |
| Cuándo encaja | Muchos opcionales y reglas de validez | Muchas variantes de pocos modelos base |
| Dónde se valida | En `build()`, al final | En el constructor del prototipo; la copia hereda un estado ya válido |
| En Java moderno | Clase `Builder` interna con interfaz fluida | Record con métodos `with…` o constructor de copia |

Se combinan bien: un Builder puede arrancar de un prototipo (`Pedido.desde(plantilla).linea("x").build()`) en lugar de desde cero.

## Puntos clave

- Factory Method concentra en un sitio la decisión de qué clase concreta crear; hoy su forma más común es el método de fábrica estático (`List.of`).
- Builder construye paso a paso objetos con muchos opcionales y valida al final; con pocos atributos obligatorios basta un record o un constructor.
- Singleton mezcla tres decisiones: cuántas instancias, quién las crea y cómo se llega a ellas. La primera es legítima; las otras dos son el problema.
- Su acceso estático oculta dependencias, comparte estado entre pruebas y no deja sustituirlo por un doble; sin sincronizar, la inicialización perezosa creó varias instancias en un tercio de las rondas con 8 hilos.
- La alternativa es una instancia única creada en la raíz de composición e inyectada por interfaz; en Spring Boot, un `@Component` o `@Service` recibido por el constructor.
- «Patrón Singleton» (la clase se hace única y se alcanza con `getInstance()`) y «ámbito singleton» (el contenedor crea una instancia por bean y la inyecta) son cosas distintas: el primero se evita y el segundo es lo recomendado.
- Si hace falta un Singleton clásico, enum u holder (la doble comprobación solo es correcta con `volatile`). Encaja en objetos inmutables, recursos únicos del proceso y el logger; no en configuración, repositorios, reloj ni datos del usuario.
- «Único» es por cargador, contenedor, proceso o réplica. Para que algo ocurra una vez en todo el sistema hace falta un líder o un cerrojo distribuido, y una tarea idempotente.
- Abstract Factory crea familias de productos que deben ir juntos, normalmente con un Factory Method por producto; cambiar de familia es pasar otra fábrica, y añadir un producto obliga a cambiar todas.
- Prototype crea objetos copiando uno ya configurado. En Java moderno se hace con records inmutables y métodos `with…` o con constructores de copia, no con `clone()`, que copia en superficie, choca con los campos `final` y se salta el constructor.

## Referencias

- Refactoring.Guru, [Factory Method](https://refactoring.guru/design-patterns/factory-method), [Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory), [Builder](https://refactoring.guru/design-patterns/builder), [Prototype](https://refactoring.guru/design-patterns/prototype) y [Singleton](https://refactoring.guru/design-patterns/singleton).
- Wikipedia, [Abstract factory pattern](https://en.wikipedia.org/wiki/Abstract_factory_pattern), [Prototype pattern](https://en.wikipedia.org/wiki/Prototype_pattern), [Anti-pattern](https://en.wikipedia.org/wiki/Anti-pattern), [Initialization-on-demand holder idiom](https://en.wikipedia.org/wiki/Initialization-on-demand_holder_idiom) y [Double-checked locking](https://en.wikipedia.org/wiki/Double-checked_locking).
- Spring Framework, [Bean Scopes](https://docs.spring.io/spring-framework/reference/core/beans/factory-scopes.html), con la diferencia entre el *bean* singleton y el patrón de la GoF.
- Microsoft, [Service lifetimes](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes) en la inyección de dependencias de .NET.
- Oracle, [The Java Language Specification, 12.4.2 Detailed Initialization Procedure](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.2) y [java.time.Clock](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Clock.html).
- Oracle, [javax.xml.parsers.DocumentBuilderFactory](https://docs.oracle.com/en/java/javase/25/docs/api/java.xml/javax/xml/parsers/DocumentBuilderFactory.html), [java.sql.Connection](https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Connection.html), [Object.clone()](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html#clone()) y [Cloneable](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Cloneable.html).
- Joshua Bloch, *Effective Java*, 3.ª ed. (Addison-Wesley, 2018), «Item 13: Override clone judiciously».
- Kubernetes, [Leases](https://kubernetes.io/docs/concepts/architecture/leases/).
