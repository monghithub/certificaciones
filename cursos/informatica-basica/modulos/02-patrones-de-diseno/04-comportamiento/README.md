# Patrones de comportamiento

## Objetivos de aprendizaje

- **4.1** Usar Strategy para elegir un algoritmo en tiempo de ejecución.
- **4.2** Usar Observer para notificar cambios sin acoplar el origen a quien reacciona.
- **4.3** Usar Chain of Responsibility para pasar una petición por una cadena de manejadores y distinguirlo de Decorator.
- **4.4** Usar Command para convertir operaciones en objetos que se pueden deshacer o encolar.
- **4.5** Comparar Template Method con Strategy.
- **4.6** Recorrer colecciones con Iterator y reconocerlo en `Iterable`, el for-each y `Stream`.
- **4.7** Usar State para que un objeto cambie de comportamiento según su estado y distinguirlo de Strategy.
- **4.8** Añadir operaciones a una jerarquía estable con Visitor y compararlo con `sealed` y el `switch` de patrones de Java 21.
- **4.9** Usar Mediator para concentrar la coordinación entre objetos y distinguirlo de Observer.
- **4.10** Usar Memento para guardar y restaurar el estado de un objeto sin romper su encapsulación.
- **4.11** Representar y evaluar un lenguaje pequeño con Interpreter y decidir cuándo conviene un *parser* generado.
- **4.12** Explicar qué patrones de comportamiento se usan más hoy y por qué otros se escriben poco.

> **Patrones de comportamiento de esta lección:** cómo se reparten las responsabilidades y se comunican los objetos. Van de más a menos usados hoy; el porqué, en [De más a menos usado](#de-más-a-menos-usado).
>
> | Patrón | Problema que resuelve | Idea en una línea | Ejemplo en Java |
> |---|---|---|---|
> | [Strategy](#strategy) | Varias formas de hacer lo mismo, y se elige una según el caso | Cada algoritmo implementa una interfaz común y el cliente recibe el que toca | `Comparator` en `lista.sort(...)` |
> | [Observer](#observer) | Varias partes deben reaccionar a un cambio sin que el origen dependa de ellas | El origen guarda una lista de suscriptores y les notifica | Escuchadores de eventos |
> | [Chain of Responsibility](#chain-of-responsibility) | Una petición la atiende uno de varios objetos, o pasa por varios, y el emisor no debe saber cuál | Cada manejador la atiende, la pasa al siguiente o corta la cadena | `Filter` y `FilterChain` de los servlets |
> | [Command](#command) | Tratar una operación como un dato: deshacerla, encolarla o registrarla | Cada operación es un objeto con `ejecutar()` y, si hace falta, `deshacer()` | `Runnable` enviado a un `Executor` |
> | [Template Method](#template-method-frente-a-strategy) | Un algoritmo con un esqueleto fijo y algunos pasos que varían | Una clase base fija el orden y las subclases rellenan los pasos | `setUp` y `tearDown` alrededor de cada prueba |
> | [Iterator](#iterator) | Recorrer una colección sin saber cómo guarda los elementos | La colección entrega un objeto que guarda la posición y da el siguiente elemento | `for (var x : lista)` sobre un `Iterable` |
> | [State](#state) | El comportamiento depende del estado y el mismo `if` sobre el estado se repite en cada método | Cada estado es un objeto con su comportamiento y decide cuál es el siguiente | Un pedido pendiente, pagado o enviado |
> | [Visitor](#visitor) | Añadir operaciones a una jerarquía de tipos estable sin tocar sus clases | Cada operación es un objeto con un método por tipo; cada tipo lo llama desde `aceptar` | `FileVisitor` en `Files.walkFileTree` |
> | [Mediator](#mediator) | Muchos objetos se avisan entre sí y cada cambio arrastra a los demás | Los objetos solo avisan a un mediador, que concentra las reglas de coordinación | Formulario que habilita campos y botones |
> | [Memento](#memento) | Guardar y restaurar el estado de un objeto sin exponer sus atributos | El objeto entrega una instantánea opaca y sabe restaurarse con ella | `Savepoint` de JDBC con `rollback(savepoint)` |
> | [Interpreter](#interpreter) | Evaluar frases de un lenguaje pequeño: reglas, fórmulas, filtros | Cada regla de la gramática es una clase y cada frase, un árbol que se evalúa | `Pattern.compile` de `java.util.regex` |

## De más a menos usado

El orden de la lección es el de uso en el código actual: cuántas veces lo escribirás o te lo encontrarás en el JDK y en los frameworks. Conocer los últimos sigue sirviendo, porque dan nombre a soluciones que aparecen de vez en cuando y salen en revisiones y entrevistas.

1. **[Strategy](#strategy)**. El más frecuente: cada `Comparator`, cada política de precios o de reintentos y cada lambda que se pasa como comportamiento es una estrategia. Es también la base de inyectar dependencias por interfaz.
2. **[Observer](#observer)**. Eventos de interfaz, *listeners*, eventos de Spring, mensajería y programación reactiva se apoyan en él. Cualquier «avisa cuando cambie» lo usa.
3. **[Chain of Responsibility](#chain-of-responsibility)**. Cada petición web atraviesa una cadena: filtros de servlets, `SecurityFilterChain` de Spring Security, interceptores o el *middleware* de Express. Lo configuras a menudo y lo escribes de vez en cuando.
4. **[Command](#command)**. Colas de trabajos, `Runnable` y `Callable` enviados a un `Executor`, deshacer y rehacer, o los comandos de CQRS: tratar una operación como dato es habitual.
5. **[Template Method](#template-method-frente-a-strategy)**. Sigue en frameworks con clases base (`HttpServlet`, `AbstractList`) y en el ciclo de vida de las pruebas, pero se escribe cada vez menos porque se prefiere la composición: Strategy o una lambda.
6. **[Iterator](#iterator)**. Lo usas en cada bucle, pero viene en el lenguaje (`Iterable`, el for-each, `Stream`). Escribir uno a mano es raro: solo para una estructura propia o una secuencia perezosa.
7. **[State](#state)**. Útil en flujos con estados (pedidos, documentos, conexiones), pero con pocos estados basta un `enum` y un `switch`. El patrón compensa cuando cada estado tiene mucho comportamiento.
8. **[Visitor](#visitor)**. Propio de compiladores, analizadores y recorridos de árboles (`FileVisitor`). Desde Java 21, las interfaces `sealed` con `switch` de patrones lo sustituyen en muchos casos.
9. **[Mediator](#mediator)**. Aparece en formularios e interfaces con muchas piezas que se afectan entre sí y en orquestadores, pero se escribe poco y corre el riesgo de convertirse en un objeto dios.
10. **[Memento](#memento)**. Un nicho: deshacer en editores e instantáneas de estado. Con objetos inmutables basta con conservar la versión anterior, sin patrón.
11. **[Interpreter](#interpreter)**. El menos frecuente: solo para lenguajes pequeños (reglas, filtros, fórmulas). Si la gramática crece, conviene un *parser* generado o un lenguaje de expresiones existente.

## Strategy

**Problema:** hay varias formas de hacer lo mismo (calcular un descuento, un impuesto, una ruta) y se elige una según el caso.

**Solución:** cada algoritmo implementa una interfaz común y el cliente recibe el que toque. Es el patrón que se usó en SOLID para el principio abierto/cerrado (`Descuento`).

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Contexto {
        -estrategia Estrategia
        +ejecutar()
    }
    class Estrategia {
        <<interface>>
        +algoritmo(datos)
    }
    class EstrategiaA {
        +algoritmo(datos)
    }
    class EstrategiaB {
        +algoritmo(datos)
    }
    Cliente ..> Contexto : le pasa una estrategia
    Contexto --> Estrategia : delega
    EstrategiaA ..|> Estrategia
    EstrategiaB ..|> Estrategia
```

```nodos
Cliente:
  titulo: Cliente
  texto: Elige la estrategia en tiempo de ejecución y se la pasa al contexto.
Contexto:
  titulo: Contexto
  texto: Hace su trabajo y delega en la estrategia la parte que varía. No sabe cuál le han dado. En el ejemplo de SOLID, total(), que la recibe como parámetro en lugar de guardarla.
Estrategia:
  concepto: strategy
EstrategiaA:
  titulo: Una estrategia concreta
  texto: Un algoritmo. En el ejemplo de SOLID, Porcentaje.
EstrategiaB:
  titulo: Otra estrategia concreta
  texto: Otro algoritmo intercambiable. Añadir uno nuevo no obliga a tocar el contexto.
```

En Java y Python modernos, una estrategia de un solo método suele ser **una función**:

```java
BiFunction<BigDecimal, BigDecimal, BigDecimal> iva = (base, tipo) -> base.multiply(tipo);
iva.apply(new BigDecimal("100"), new BigDecimal("0.21"));   // 21.00
```

`Comparator` es la estrategia más usada de la biblioteca de Java: `lista.sort(Comparator.comparing(Persona::edad))`.

## Observer

**Problema:** cuando algo cambia, varias partes tienen que reaccionar (avisar, recalcular, registrar), y no quieres que el origen dependa de todas ellas.

**Solución:** el origen mantiene una lista de suscriptores y les notifica el cambio.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Sujeto {
        -suscriptores List
        +suscribir(s)
        +darDeBaja(s)
        +notificar()
    }
    class Suscriptor {
        <<interface>>
        +actualizar(dato)
    }
    class SuscriptorA {
        +actualizar(dato)
    }
    class SuscriptorB {
        +actualizar(dato)
    }
    Sujeto --> Suscriptor : notifica a todos
    SuscriptorA ..|> Suscriptor
    SuscriptorB ..|> Suscriptor
```

```nodos
Sujeto:
  concepto: observer
Suscriptor:
  titulo: Suscriptor
  texto: La interfaz que conoce el sujeto. Es lo único de los suscriptores de lo que depende. En el ejemplo, Consumer de Integer.
SuscriptorA:
  titulo: Un suscriptor concreto
  texto: Reacciona al cambio. En el ejemplo, la lambda que avisa de reponer.
SuscriptorB:
  titulo: Otro suscriptor concreto
  texto: Se pueden añadir más sin tocar el sujeto, que no sabe cuántos hay ni qué hacen.
```

Con un caso concreto:

```java
class Stock {
    private final List<Consumer<Integer>> oyentes = new ArrayList<>();
    private int unidades;

    Stock(int u) { unidades = u; }

    void suscribir(Consumer<Integer> o) { oyentes.add(o); }
    void retirar(int n) { unidades -= n; oyentes.forEach(o -> o.accept(unidades)); }
}

Stock s = new Stock(10);
s.suscribir(u -> { if (u < 5) System.out.println("Reponer: quedan " + u); });
s.retirar(3);   // quedan 7: no imprime nada
s.retirar(4);   // quedan 3: «Reponer: quedan 3»
```

El `Stock` no sabe quién escucha. Cuidado con dos riesgos: los suscriptores que nadie da de baja (fugas de memoria) y las cadenas de notificaciones difíciles de seguir. A escala de sistema, la misma idea es la **publicación-suscripción** con colas de mensajes y eventos.

```mermaid
sequenceDiagram
    participant C as Código cliente
    participant S as Stock
    participant O as Oyente de reposición
    C->>S: suscribir(oyente)
    C->>S: retirar(3)
    S->>O: accept(7)
    Note over O: 7 no es menor que 5: no hace nada
    C->>S: retirar(4)
    S->>O: accept(3)
    Note over O: imprime «Reponer: quedan 3»
```

```nodos
C:
  titulo: Código cliente
  texto: Registra los oyentes y usa el stock.
S:
  concepto: observer
O:
  titulo: Oyente
  texto: El Stock no sabe quién es. Si nadie lo da de baja, puede provocar una fuga de memoria.
```

## Chain of Responsibility

**Problema:** una petición (un gasto que aprobar, una petición HTTP que comprobar) la puede atender uno de varios objetos, o tiene que pasar por varios, y no quieres que quien la envía sepa cuál ni en qué orden.

**Solución:** los manejadores forman una cadena; cada uno decide si atiende la petición, si la pasa al siguiente o si corta ahí.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Manejador {
        <<interface>>
        +atender(peticion)
    }
    class ManejadorA {
        -siguiente Manejador
        +atender(peticion)
    }
    class ManejadorB {
        -siguiente Manejador
        +atender(peticion)
    }
    class ManejadorFinal {
        +atender(peticion)
    }
    Cliente --> Manejador : envía al primero
    ManejadorA ..|> Manejador
    ManejadorB ..|> Manejador
    ManejadorFinal ..|> Manejador
    ManejadorA --> Manejador : siguiente
    ManejadorB --> Manejador : siguiente
```

```nodos
Cliente:
  titulo: Cliente
  texto: Envía la petición al primer eslabón y no sabe cuántos hay ni quién la atenderá.
Manejador:
  concepto: chain-of-responsibility
ManejadorA:
  titulo: Un manejador
  texto: Atiende la petición o la pasa al siguiente. En el ejemplo, ExigeFactura, que corta la cadena si falta la factura.
ManejadorB:
  titulo: Otro manejador
  texto: Otra regla independiente. En el ejemplo, HastaImporte, que aprueba hasta su límite y si no, delega.
ManejadorFinal:
  titulo: Final de la cadena
  texto: Decide qué pasa si nadie ha atendido la petición. Sin él, la petición puede quedarse sin respuesta. En el ejemplo, Comite.
```

Así queda con un caso concreto, la aprobación de gastos de una empresa:

```java
record Gasto(String concepto, int importe, boolean conFactura) {}

interface Aprobador { String aprobar(Gasto g); }

// Corta la cadena si falta la factura; si no, la pasa al siguiente
record ExigeFactura(Aprobador siguiente) implements Aprobador {
    public String aprobar(Gasto g) {
        return g.conFactura() ? siguiente.aprobar(g)
                              : "Rechazado: " + g.concepto() + " no tiene factura";
    }
}

// Aprueba hasta su límite; por encima, delega
record HastaImporte(String cargo, int limite, Aprobador siguiente) implements Aprobador {
    public String aprobar(Gasto g) {
        return g.importe() <= limite ? cargo + " aprueba " + g.concepto()
                                     : siguiente.aprobar(g);
    }
}

// Último eslabón: lo que nadie ha aprobado antes
record Comite() implements Aprobador {
    public String aprobar(Gasto g) { return "El comité revisará " + g.concepto(); }
}

Aprobador cadena = new ExigeFactura(
        new HastaImporte("Jefe de equipo", 500,
        new HastaImporte("Dirección", 5_000,
        new Comite())));

cadena.aprobar(new Gasto("Teclado", 80, true));       // Jefe de equipo aprueba Teclado
cadena.aprobar(new Gasto("Portátil", 1_200, true));   // Dirección aprueba Portátil
cadena.aprobar(new Gasto("Furgoneta", 30_000, true)); // El comité revisará Furgoneta
cadena.aprobar(new Gasto("Cena", 60, false));         // Rechazado: Cena no tiene factura
```

Quien llama solo conoce `Aprobador`. Añadir una regla (un tope por empleado, una lista de proveedores vetados) es añadir un eslabón, sin tocar los demás. El precio: **el orden importa** y está en el código que monta la cadena, no en cada eslabón; si `ExigeFactura` fuera detrás de `Dirección`, la cena sin factura se aprobaría. Y si la cadena no tiene un final que responda, una petición puede atravesarla entera sin que nadie la atienda.

Úsalo cuando haya varias reglas independientes que se aplican en secuencia y quieras poder añadirlas, quitarlas o reordenarlas por configuración. No lo uses si solo hay dos o tres casos fijos: un `if` o un `switch` se lee mejor que una cadena de objetos.

Hoy lo ves sobre todo en las **cadenas de filtros**. Un filtro de servlet (`jakarta.servlet.Filter`, `javax.servlet.Filter` antes de Jakarta EE 9) recibe la petición, la respuesta y la `FilterChain`; decide si sigue llamando a `chain.doFilter(...)` o si responde él y corta:

```java
public class ExigeClave implements Filter {
    public void doFilter(ServletRequest req, ServletResponse res, FilterChain chain)
            throws IOException, ServletException {
        if (((HttpServletRequest) req).getHeader("X-Api-Key") == null) {
            ((HttpServletResponse) res).sendError(401);   // corta la cadena
            return;
        }
        chain.doFilter(req, res);                          // pasa al siguiente
    }
}
```

Spring Security se monta igual: un `FilterChainProxy` elige la `SecurityFilterChain` que corresponde a la petición y la hace pasar por sus filtros (autenticación, autorización, CSRF…); cualquiera de ellos puede responder 401 o 403 sin llegar al controlador. Otros ejemplos son los interceptores de Spring MVC (`HandlerInterceptor`, cuyo `preHandle` devuelve `false` para cortar) y la propia búsqueda de un `catch` que capture una excepción subiendo por la pila de llamadas.

**Chain of Responsibility frente a Decorator.** Los dos encadenan objetos que guardan una referencia al siguiente, y los filtros de servlet están a medio camino:

| | Chain of Responsibility | Decorator |
|---|---|---|
| Intención | Encontrar quién atiende la petición o filtrarla | Añadir comportamiento a un objeto |
| ¿Puede cortar? | Sí: un eslabón responde y no pasa la petición | No: siempre delega en el objeto envuelto |
| ¿Quién responde? | Normalmente, un solo eslabón | El objeto del fondo, con lo que añade cada capa |
| Ejemplo | `HastaImporte`, un filtro que responde 401 | `BufferedInputStream` sobre un `FileInputStream` |

Un filtro que siempre llama a `chain.doFilter` y solo añade algo (registrar la petición, comprimir la respuesta) se comporta como un decorador; uno que puede responder y cortar, como un eslabón de la cadena.

## Command

**Problema:** quieres tratar una operación como un dato: guardarla en un historial para deshacerla, encolarla para ejecutarla después o registrarla.

**Solución:** cada operación es un objeto con `ejecutar()` (y, si hace falta, `deshacer()`).

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Invocador {
        -historial
        +lanzar(c Comando)
        +deshacer()
    }
    class Comando {
        <<interface>>
        +ejecutar()
        +deshacer()
    }
    class ComandoConcreto {
        -receptor
        -parametros
        +ejecutar()
        +deshacer()
    }
    class Receptor {
        +accion()
    }
    Cliente ..> ComandoConcreto : crea
    Invocador --> Comando : ejecuta y guarda
    ComandoConcreto ..|> Comando
    ComandoConcreto --> Receptor : actúa sobre
```

```nodos
Cliente:
  titulo: Cliente
  texto: Crea el comando con su receptor y sus parámetros y se lo entrega al invocador.
Invocador:
  titulo: Invocador
  texto: Ejecuta comandos sin saber qué hacen y los guarda en el historial para deshacerlos o repetirlos.
Comando:
  concepto: command
ComandoConcreto:
  titulo: Comando concreto
  texto: Guarda todo lo necesario para ejecutar la operación y para deshacerla. En el ejemplo, la clase anónima que añade un texto.
Receptor:
  titulo: Receptor
  texto: El objeto que de verdad hace el trabajo. En el ejemplo, el StringBuilder del editor.
```

En el ejemplo, `Editor` hace a la vez de cliente y de invocador:

```java
interface Comando { void ejecutar(); void deshacer(); }

class Editor {
    final StringBuilder texto = new StringBuilder();
    final Deque<Comando> historial = new ArrayDeque<>();

    void escribir(String s) {
        Comando c = new Comando() {
            public void ejecutar() { texto.append(s); }
            public void deshacer() { texto.setLength(texto.length() - s.length()); }
        };
        c.ejecutar();
        historial.push(c);
    }

    void deshacer() { if (!historial.isEmpty()) historial.pop().deshacer(); }
}
// escribir("Hola"); escribir(" mundo"); deshacer();  →  texto = "Hola"
```

El historial es una **pila**: se deshace primero lo último que se hizo.

## Template Method frente a Strategy

**Template Method:** una clase base fija el esqueleto del algoritmo y deja **pasos** para que los rellenen las subclases.

**Estructura genérica:**

```mermaid
classDiagram
    direction TB
    class ClaseBase {
        <<abstract>>
        +final metodoPlantilla()
        #pasoComun()
        #pasoVariable()*
        #gancho()
    }
    class ClaseConcretaA {
        #pasoVariable()
    }
    class ClaseConcretaB {
        #pasoVariable()
        #gancho()
    }
    ClaseConcretaA --|> ClaseBase
    ClaseConcretaB --|> ClaseBase
```

```nodos
ClaseBase:
  concepto: template-method
ClaseConcretaA:
  titulo: Una subclase
  texto: Implementa solo el paso abstracto. En el ejemplo, InformeVentas con cuerpo().
ClaseConcretaB:
  titulo: Otra subclase
  texto: Implementa el paso abstracto y además sobrescribe un gancho, un paso con comportamiento por defecto (en el ejemplo, cabecera o pie).
```

En el diagrama, el método en cursiva es abstracto. Con un caso concreto:

```java
abstract class Informe {
    final String generar() { return cabecera() + "\n" + cuerpo() + "\n" + pie(); }
    String cabecera() { return "== Informe =="; }
    abstract String cuerpo();
    String pie() { return "-- fin --"; }
}

class InformeVentas extends Informe { String cuerpo() { return "Ventas: 42"; } }
```

`generar()` es `final`: las subclases no pueden cambiar el orden, solo los pasos.

| | Template Method | Strategy |
|---|---|---|
| Mecanismo | Herencia | Composición |
| Qué varía | Pasos de un algoritmo fijo | El algoritmo completo |
| Se elige | Al compilar (qué subclase) | En tiempo de ejecución (qué objeto se pasa) |
| Combinar variaciones | Difícil: una subclase por combinación | Fácil: se pasan varias estrategias |

Por la preferencia de la composición, Strategy suele ser más flexible; Template Method sigue siendo útil en frameworks que fijan un flujo (por ejemplo, los métodos `setUp` y `tearDown` alrededor de cada prueba).

## Iterator

**Problema:** quieres recorrer los elementos de una colección (una lista, un árbol, las páginas de una consulta) sin saber cómo los guarda por dentro, y poder tener varios recorridos abiertos a la vez.

**Solución:** la colección entrega un objeto iterador que guarda la posición del recorrido y sabe dar el siguiente elemento.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Coleccion {
        <<interface>>
        +crearIterador() Iterador
    }
    class ColeccionConcreta {
        -elementos
        +crearIterador() Iterador
    }
    class Iterador {
        <<interface>>
        +hayMas() boolean
        +siguiente() Elemento
    }
    class IteradorConcreto {
        -posicion
        +hayMas() boolean
        +siguiente() Elemento
    }
    Cliente ..> Coleccion : pide un iterador
    Cliente ..> Iterador : recorre
    ColeccionConcreta ..|> Coleccion
    IteradorConcreto ..|> Iterador
    ColeccionConcreta ..> IteradorConcreto : crea
    IteradorConcreto --> ColeccionConcreta : lee
```

```nodos
Cliente:
  titulo: Cliente
  texto: Recorre los elementos con hayMas() y siguiente() sin saber si debajo hay un array, una lista enlazada o un árbol. En el ejemplo, el bucle for-each.
Coleccion:
  titulo: Colección
  texto: Promete que se puede recorrer. En Java es Iterable, con su método iterator().
ColeccionConcreta:
  titulo: Colección concreta
  texto: Guarda los elementos a su manera y no los expone. En el ejemplo, Ruta con su array de paradas.
Iterador:
  concepto: iterator
IteradorConcreto:
  titulo: Iterador concreto
  texto: Guarda la posición del recorrido. Cada llamada a iterator() crea uno nuevo, así que dos recorridos no se estorban.
```

Así queda con un caso concreto:

```java
record Parada(String nombre, int minuto) {}

// La ruta guarda las paradas en un array, pero eso no sale de la clase
final class Ruta implements Iterable<Parada> {
    private final Parada[] paradas;

    Ruta(Parada... paradas) { this.paradas = paradas.clone(); }

    @Override
    public Iterator<Parada> iterator() {
        return new Iterator<>() {
            private int i = 0;                        // la posición vive en el iterador

            @Override public boolean hasNext() { return i < paradas.length; }

            @Override public Parada next() {
                if (!hasNext()) throw new NoSuchElementException();
                return paradas[i++];
            }
        };
    }
}

Ruta r = new Ruta(new Parada("Sol", 0), new Parada("Atocha", 6), new Parada("Delicias", 11));
for (Parada p : r) System.out.println(p.nombre());   // Sol, Atocha, Delicias
```

El bucle for-each es el patrón escrito por el compilador: sobre un `Iterable`, `for (Parada p : r)` se traduce en una llamada a `r.iterator()` y en un bucle que llama a `hasNext()` y `next()`. Por eso cualquier clase que implemente `java.lang.Iterable` se puede recorrer con for-each.

**Por qué casi no se escribe a mano.** Todas las colecciones del JDK ya son `Iterable`, así que lo habitual es devolver una (`List.copyOf(...)`) en lugar de inventar un iterador. Y cuando se quiere filtrar o transformar, se usa `Stream`, que cambia de estilo: con `Iterator` el cliente controla el bucle (iteración externa); con `Stream` el cliente pasa la operación y la biblioteca controla el bucle (**iteración interna**):

```java
List<String> conEspera = StreamSupport.stream(r.spliterator(), false)   // Iterable → Stream
        .filter(p -> p.minuto() > 0)
        .map(Parada::nombre)
        .toList();                                    // [Atocha, Delicias]
```

Sigue teniendo sentido escribirlo para una estructura propia (un árbol que se recorre en un orden concreto) o para una secuencia perezosa, como las páginas de una API que se piden solo cuando se llega a ellas. Aun así, muchas de esas secuencias caben en `Stream.iterate(semilla, condicion, siguiente)` (Java 9+) sin una clase nueva.

Cuidado al modificar una colección mientras se recorre: los iteradores de `ArrayList` y `HashMap` son *fail-fast* y lanzan `ConcurrentModificationException` si la colección cambia por otra vía que no sea el propio iterador. Para borrar durante el recorrido, `iterator.remove()` o, mejor, `lista.removeIf(...)`.

| | Iteración externa (`Iterator`) | Iteración interna (`Stream`, `forEach`) |
|---|---|---|
| Quién controla el bucle | El cliente: llama a `next()` | La biblioteca: el cliente pasa una función |
| Cortar a mitad, recorrer dos a la vez | Fácil | Con `takeWhile`, `limit` o `anyMatch` |
| Paralelizar | A mano | `parallel()`, si la operación lo admite |

## State

**Problema:** un objeto se comporta de forma distinta según su estado (un pedido pendiente se puede pagar; uno enviado, no), y cada método acaba con el mismo `if` o `switch` sobre el estado, repetido y difícil de ampliar.

**Solución:** cada estado es un objeto con su propio comportamiento; el contexto delega en el estado actual, y el estado decide cuál es el siguiente.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Contexto {
        -estado Estado
        +operacion()
    }
    class Estado {
        <<interface>>
        +operacion() Estado
    }
    class EstadoA {
        +operacion() Estado
    }
    class EstadoB {
        +operacion() Estado
    }
    Contexto --> Estado : delega en el actual
    EstadoA ..|> Estado
    EstadoB ..|> Estado
    EstadoA ..> EstadoB : pasa a
```

```nodos
Contexto:
  titulo: Contexto
  texto: El objeto que ven los clientes. Guarda el estado actual y le delega cada operación. En el ejemplo, Pedido.
Estado:
  concepto: state
EstadoA:
  titulo: Un estado concreto
  texto: Implementa las operaciones permitidas en ese estado y devuelve el estado siguiente. En el ejemplo, Pendiente, que pasa a Pagado al pagar.
EstadoB:
  titulo: Otro estado concreto
  texto: Lo que en él no está permitido lanza un error. En el ejemplo, Enviado, que ya no se puede cancelar.
```

El ciclo de vida del pedido del ejemplo es una **máquina de estados**:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Pendiente
    Pendiente --> Pagado: pagar
    Pendiente --> Cancelado: cancelar
    Pagado --> Enviado: enviar
    Pagado --> Cancelado: cancelar
    Enviado --> [*]
    Cancelado --> [*]
```

```nodos
Pendiente:
  titulo: Pendiente
  texto: Estado inicial. Admite pagar y cancelar.
Pagado:
  titulo: Pagado
  texto: Admite enviar y cancelar (con reembolso).
Enviado:
  titulo: Enviado
  texto: Estado final. Cualquier operación lanza IllegalStateException.
Cancelado:
  titulo: Cancelado
  texto: Estado final. Cualquier operación lanza IllegalStateException.
```

Así queda con un caso concreto. Cada estado es un `record` sin datos, y la interfaz sellada fija la lista cerrada de estados:

```java
sealed interface Estado permits Pendiente, Pagado, Enviado, Cancelado {
    // Por defecto, la operación no está permitida en este estado
    default Estado pagar()    { throw prohibido("pagar"); }
    default Estado enviar()   { throw prohibido("enviar"); }
    default Estado cancelar() { throw prohibido("cancelar"); }

    private IllegalStateException prohibido(String accion) {
        return new IllegalStateException(
                "No se puede " + accion + " un pedido " + getClass().getSimpleName());
    }
}

record Pendiente() implements Estado {
    public Estado pagar()    { return new Pagado(); }
    public Estado cancelar() { return new Cancelado(); }
}
record Pagado() implements Estado {
    public Estado enviar()   { return new Enviado(); }
    public Estado cancelar() { return new Cancelado(); }   // con reembolso
}
record Enviado() implements Estado {}
record Cancelado() implements Estado {}

class Pedido {
    private Estado estado = new Pendiente();

    void pagar()    { estado = estado.pagar(); }
    void enviar()   { estado = estado.enviar(); }
    void cancelar() { estado = estado.cancelar(); }
    Estado estado() { return estado; }
}

var p = new Pedido();
p.pagar();
p.enviar();
p.cancelar();   // IllegalStateException: No se puede cancelar un pedido Enviado
```

`Pedido` no tiene ni un `if`: cada método delega en el estado y guarda el que este devuelve. Añadir un estado (`Devuelto`) es añadir una clase y tocar solo los estados que llevan a él.

Úsalo cuando haya varios estados y varias operaciones cuyo comportamiento cambia con el estado, sobre todo si cada estado tiene lógica propia (un pagado que cancela tiene que reembolsar). No lo uses para dos o tres estados con transiciones triviales: un `enum` y un `switch` exhaustivo, que el compilador obliga a completar cuando se añade una constante, se leen mejor:

```java
enum EstadoPedido { PENDIENTE, PAGADO, ENVIADO, CANCELADO }

EstadoPedido pagar(EstadoPedido e) {
    return switch (e) {
        case PENDIENTE -> EstadoPedido.PAGADO;
        case PAGADO, ENVIADO, CANCELADO -> throw new IllegalStateException("No se puede pagar en " + e);
    };
}
```

Una variante habitual en Java es el `enum` con un método abstracto que cada constante implementa: cada constante es un estado con su comportamiento. Cuando el flujo es largo, persistente o configurable (pedidos, expedientes, aprobaciones), se recurre a una biblioteca de máquinas de estados, como Spring Statemachine, que guarda el estado y declara las transiciones aparte.

**State frente a Strategy.** Tienen el mismo diagrama de clases: un contexto que delega en un objeto intercambiable. Cambia quién elige ese objeto y para qué:

| | State | Strategy |
|---|---|---|
| Qué representa el objeto | En qué situación está el contexto | Una forma de hacer un cálculo |
| Quién lo cambia | Los propios estados, al hacer una transición | El cliente, desde fuera |
| ¿Se conocen entre sí? | Sí: un estado sabe a cuáles puede pasar | No: cada estrategia ignora a las demás |
| Cuántas veces cambia | Muchas, a lo largo de la vida del objeto | Normalmente una, al configurar el contexto |

## Visitor

**Problema:** tienes una jerarquía de tipos que casi no cambia (los nodos de un documento, las líneas de una factura) y te piden operaciones nuevas cada poco (exportar a HTML, contar palabras, calcular impuestos). Meter cada operación en todas las clases las llena de código que no es suyo.

**Solución:** cada operación es un objeto visitante con un método por tipo, y cada tipo tiene un método `aceptar(visitante)` que llama al método que le corresponde.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Elemento {
        <<interface>>
        +aceptar(v Visitante)
    }
    class ElementoA {
        +aceptar(v Visitante)
    }
    class ElementoB {
        +aceptar(v Visitante)
    }
    class Visitante {
        <<interface>>
        +visitar(a ElementoA)
        +visitar(b ElementoB)
    }
    class OperacionConcreta {
        +visitar(a ElementoA)
        +visitar(b ElementoB)
    }
    ElementoA ..|> Elemento
    ElementoB ..|> Elemento
    OperacionConcreta ..|> Visitante
    Elemento ..> Visitante : aceptar devuelve la llamada
```

```nodos
Elemento:
  titulo: Elemento
  texto: La interfaz común de la jerarquía. Solo añade un método, aceptar, que recibe un visitante. En el ejemplo, Nodo.
ElementoA:
  titulo: Un elemento concreto
  texto: Implementa aceptar con una sola línea, v.visitar(this). Como this tiene aquí su tipo exacto, el compilador elige la sobrecarga correcta. En el ejemplo, Titulo.
ElementoB:
  titulo: Otro elemento concreto
  texto: Repite la misma línea. Añadir un tipo nuevo obliga a añadir un método a la interfaz del visitante y a todas las operaciones.
Visitante:
  concepto: visitor
OperacionConcreta:
  titulo: Operación concreta
  texto: Una operación entera en una sola clase, con un método por tipo. Añadir otra operación no toca los elementos. En el ejemplo, ContarPalabras.
```

Así queda con un caso concreto:

```java
interface Visitante<R> {
    R visitar(Titulo t);
    R visitar(Parrafo p);
    R visitar(Imagen i);
}

interface Nodo { <R> R aceptar(Visitante<R> v); }

// this es Titulo: el compilador elige visitar(Titulo)
record Titulo(String texto) implements Nodo {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}
record Parrafo(String texto) implements Nodo {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}
record Imagen(String ruta, String alt) implements Nodo {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}

// Una operación nueva es un visitante nuevo; los nodos no cambian
class ContarPalabras implements Visitante<Integer> {
    public Integer visitar(Titulo t)  { return palabras(t.texto()); }
    public Integer visitar(Parrafo p) { return palabras(p.texto()); }
    public Integer visitar(Imagen i)  { return 0; }

    private static int palabras(String s) { return s.isBlank() ? 0 : s.trim().split("\\s+").length; }
}

List<Nodo> doc = List.of(new Titulo("Informe anual"),
        new Parrafo("Las ventas crecen en marzo"), new Imagen("ventas.png", "Gráfico"));
var contar = new ContarPalabras();
doc.stream().mapToInt(n -> n.aceptar(contar)).sum();   // 2 + 5 + 0 = 7
```

El truco es el **doble despacho**. Java elige el método por el tipo real de un solo objeto, el receptor; los argumentos solo cuentan por su tipo estático, y la sobrecarga se decide al compilar. Por eso `contar.visitar(n)` con `n` declarado como `Nodo` no compila: no existe `visitar(Nodo)`. Con `n.aceptar(contar)`, la primera llamada se resuelve por el tipo real del nodo y, dentro, `v.visitar(this)` ya conoce el tipo exacto. Dos llamadas, dos tipos decididos.

**Java 21: `sealed` y `switch` de patrones.** Las interfaces selladas (Java 17) fijan la lista cerrada de subtipos, y el `switch` con patrones de tipo y de *record* (Java 21) elige el caso por el tipo real del valor. Juntos hacen el trabajo del visitante sin `aceptar` ni interfaz `Visitante`:

```java
sealed interface Nodo permits Titulo, Parrafo, Imagen {}
record Titulo(String texto) implements Nodo {}
record Parrafo(String texto) implements Nodo {}
record Imagen(String ruta, String alt) implements Nodo {}

// La operación es una función; sin default, el compilador exige todos los casos
static String aHtml(Nodo n) {
    return switch (n) {
        case Titulo(String t)           -> "<h1>" + t + "</h1>";
        case Parrafo(String t)          -> "<p>" + t + "</p>";
        case Imagen(String r, String a) -> "<img src=\"" + r + "\" alt=\"" + a + "\">";
    };
}
```

Si mañana se añade `Tabla` a `permits`, cada `switch` sin `default` deja de compilar hasta que trate el caso nuevo: la misma garantía que daba la interfaz del visitante.

| | Visitor clásico | `sealed` + `switch` de patrones |
|---|---|---|
| Código para empezar | Interfaz `Visitante` y `aceptar` en cada clase | Solo `sealed ... permits` |
| Añadir una operación | Una clase visitante nueva | Una función con un `switch` |
| Añadir un tipo | Un método más en todos los visitantes | Un caso más en todos los `switch` (sin `default`) |
| Exhaustividad | La comprueba el compilador | La comprueba el compilador |
| Jerarquía abierta o en otro módulo | Funciona | `sealed` exige que los subtipos estén en el mismo módulo (o paquete) |

**Cuándo usarlo:** la jerarquía es estable y las operaciones crecen; o la jerarquía no se puede sellar (código de otro módulo, versión de Java anterior a la 21); o el recorrido de una estructura compleja se quiere separar de lo que se hace en cada nodo. **Cuándo no:** si se añaden tipos a menudo, cada uno obliga a tocar todos los visitantes; y si solo hay una o dos operaciones, un método en cada clase es más directo. Además, el visitante necesita acceso al estado de cada tipo, lo que puede obligar a exponerlo.

**Cómo aparece hoy:** `java.nio.file.FileVisitor`, que `Files.walkFileTree` llama con `preVisitDirectory`, `visitFile` y `postVisitDirectory` para cada entrada del árbol de directorios; `javax.lang.model.element.ElementVisitor`, en los procesadores de anotaciones; y los compiladores y analizadores de código, que recorren el árbol sintáctico con visitantes.

**Visitor frente a Iterator:** el iterador decide **en qué orden** se recorren los elementos y los trata a todos igual; el visitante decide **qué se hace con cada tipo**. Se combinan a menudo: se recorre con uno y se opera con el otro.

## Mediator

**Problema:** varios objetos dependen unos de otros (en un formulario, marcar una casilla habilita un campo, y rellenar los campos habilita el botón de enviar) y, si cada uno avisa directamente a los demás, la red de referencias cruzadas crece con cada componente nuevo.

**Solución:** los objetos no se hablan entre sí; avisan a un mediador, que concentra las reglas de coordinación y actúa sobre los demás.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Mediador {
        <<interface>>
        +cambio(origen)
    }
    class MediadorConcreto {
        -componenteA
        -componenteB
        +cambio(origen)
    }
    class ComponenteA {
        -mediador Mediador
        +accion()
    }
    class ComponenteB {
        -mediador Mediador
        +accion()
    }
    MediadorConcreto ..|> Mediador
    ComponenteA --> Mediador : avisa
    ComponenteB --> Mediador : avisa
    MediadorConcreto --> ComponenteA : coordina
    MediadorConcreto --> ComponenteB : coordina
```

```nodos
Mediador:
  concepto: mediator
MediadorConcreto:
  titulo: Mediador concreto
  texto: Conoce a todos los componentes y guarda las reglas que los relacionan. En el ejemplo, FormularioReserva.
ComponenteA:
  titulo: Un componente
  texto: Hace su trabajo y avisa al mediador de que algo ha cambiado. No conoce a los demás componentes. En el ejemplo, la Casilla.
ComponenteB:
  titulo: Otro componente
  texto: Se puede reutilizar en otro formulario con otro mediador. En el ejemplo, cada Campo de texto.
```

Así queda con un caso concreto, un formulario de reserva en el que la factura a nombre de una empresa exige el CIF:

```java
interface Mediador { void cambio(Object origen); }

class Casilla {
    private final Mediador m;
    boolean marcada;
    Casilla(Mediador m) { this.m = m; }
    void marcar(boolean v) { marcada = v; m.cambio(this); }   // avisa, no decide
}

class Campo {
    private final Mediador m;
    String valor = "";
    boolean activo = true;
    Campo(Mediador m) { this.m = m; }
    void escribir(String v) { valor = v; m.cambio(this); }
}

class Boton { boolean activo; }

// Todas las reglas entre componentes, en un solo sitio
class FormularioReserva implements Mediador {
    final Campo nombre = new Campo(this);
    final Casilla aEmpresa = new Casilla(this);
    final Campo cif = new Campo(this);
    final Boton enviar = new Boton();

    FormularioReserva() { cambio(null); }   // estado inicial

    public void cambio(Object origen) {
        cif.activo = aEmpresa.marcada;
        enviar.activo = !nombre.valor.isBlank()
                && (!aEmpresa.marcada || !cif.valor.isBlank());
    }
}

var f = new FormularioReserva();
f.nombre.escribir("Ana");      // enviar activo
f.aEmpresa.marcar(true);       // cif activo; enviar inactivo: falta el CIF
f.cif.escribir("B12345678");   // enviar activo
```

`Casilla` y `Campo` no saben nada del CIF ni del botón: se pueden reutilizar en otro formulario. Con n componentes que se avisan entre sí hay hasta n × (n − 1) relaciones; con un mediador, n. El riesgo es el contrario: el mediador lo sabe todo y puede convertirse en un objeto dios. Cuando crezca, divídelo por zonas del formulario o por casos de uso.

Úsalo cuando un grupo de objetos se coordina con reglas que cambian a menudo y quieres que esas reglas estén en un solo sitio. No lo uses si los objetos apenas se relacionan o si la comunicación va en un solo sentido: ahí basta con Observer o con una llamada directa.

Hoy aparece en los controladores de las interfaces gráficas y de los formularios, que reciben los eventos de cada control y deciden qué cambia en los demás; en las torres de control como metáfora clásica (los aviones no se hablan entre sí); y, a escala de sistema, en los orquestadores de una saga, que coordinan varios servicios que no se conocen. En .NET, la biblioteca MediatR toma el nombre del patrón: los controladores envían peticiones a un mediador que las entrega a su manejador, sin referenciarlo.

**Mediator frente a Observer.** A menudo se combinan (los componentes notifican al mediador con eventos), pero resuelven cosas distintas:

| | Mediator | Observer |
|---|---|---|
| Forma de la comunicación | Muchos con muchos, reducido a una estrella | Uno con muchos |
| ¿El centro conoce a los demás? | Sí: el mediador conoce y manda sobre cada componente | No: el sujeto solo conoce la interfaz del suscriptor |
| Dónde está la lógica | En el mediador, que decide qué hace cada uno | En cada suscriptor, que decide cómo reaccionar |
| Sentido | Ida y vuelta: los componentes avisan y el mediador actúa sobre ellos | Solo de ida: el sujeto notifica y se desentiende |

## Memento

**Problema:** quieres guardar el estado de un objeto para volver a él más tarde (deshacer, cancelar una edición, probar algo y retroceder) sin abrir sus atributos privados a quien guarda la copia.

**Solución:** el propio objeto crea una instantánea de su estado, opaca para los demás, y sabe restaurarse a partir de ella; otro objeto se limita a guardarlas.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Originador {
        -estado
        +guardar() Memento
        +restaurar(m Memento)
    }
    class Memento {
        -estado
    }
    class Cuidador {
        -historial
        +deshacer()
    }
    Originador ..> Memento : crea y lee
    Cuidador --> Memento : guarda sin mirar dentro
    Cuidador --> Originador : pide guardar y restaurar
```

```nodos
Originador:
  titulo: Originador
  texto: El objeto cuyo estado se guarda. Es el único que sabe crear un memento y leerlo. En el ejemplo, PlanDeRuta.
Memento:
  concepto: memento
Cuidador:
  titulo: Cuidador
  texto: Guarda los mementos (por ejemplo, en una pila para deshacer) y decide cuándo restaurar, pero no puede leerlos ni cambiarlos. En el ejemplo, el Deque historial.
```

Así queda con un caso concreto, un planificador de rutas. El memento es un `record` privado; fuera solo se ve una interfaz vacía:

```java
class PlanDeRuta {
    interface Instantanea {}   // lo único que ve el cuidador
    private record Copia(List<String> paradas, String vehiculo) implements Instantanea {}

    private final List<String> paradas = new ArrayList<>();
    private String vehiculo = "coche";

    void anadirParada(String p)    { paradas.add(p); }
    void cambiarVehiculo(String v) { vehiculo = v; }

    // Copia la lista: si guardara la misma referencia, los cambios posteriores la alterarían
    Instantanea guardar() { return new Copia(List.copyOf(paradas), vehiculo); }

    void restaurar(Instantanea i) {
        if (i instanceof Copia(var p, var v)) {   // patrón de record (Java 21)
            paradas.clear();
            paradas.addAll(p);
            vehiculo = v;
        }
    }

    @Override public String toString() { return vehiculo + " " + paradas; }
}

Deque<PlanDeRuta.Instantanea> historial = new ArrayDeque<>();   // el cuidador
var plan = new PlanDeRuta();
plan.anadirParada("Madrid");
historial.push(plan.guardar());
plan.anadirParada("Zaragoza");
plan.cambiarVehiculo("tren");
plan.restaurar(historial.pop());
System.out.println(plan);   // coche [Madrid]
```

La clave está en dos detalles. La instantánea tiene que ser una **copia profunda** de lo que puede cambiar: `List.copyOf` crea una lista inmutable e independiente; con `new Copia(paradas, vehiculo)` el memento compartiría la lista con el plan y, al restaurar, `paradas.clear()` vaciaría también la copia. Y el cuidador no puede mirar dentro: `Copia` es privada, así que el historial solo maneja `Instantanea`.

Úsalo cuando haga falta volver a un estado anterior completo y el objeto no quiera exponer sus atributos para que otro los copie. No lo uses si el estado es grande y cambia poco en cada paso: guardar una copia entera por operación gasta memoria, y ahí conviene Command, que guarda la operación y sabe deshacerla. Si el objeto ya es inmutable (un `record`), no hace falta el patrón: la versión anterior es el propio objeto, basta con conservar la referencia.

Hoy aparece en el deshacer de editores y formularios, en los puntos de guardado de los juegos y, con otra forma, en los puntos de guardado de una transacción: `Connection.setSavepoint()` de JDBC devuelve un `java.sql.Savepoint`, un testigo opaco al que se vuelve con `rollback(savepoint)`; el estado lo guarda la base de datos, no el objeto, pero el cliente maneja igualmente algo que no puede leer.

**Memento frente a Command para deshacer.** Command guarda **la operación** y sabe revertirla (`deshacer()` en el editor de esta lección); Memento guarda **el estado** completo de antes. Command gasta menos memoria, pero cada operación tiene que saber deshacerse; Memento funciona con cualquier cambio, a costa de copiar el estado. Se combinan a menudo: el comando guarda un memento antes de ejecutarse y lo restaura al deshacer.

## Interpreter

**Problema:** un problema que se repite se expresa con frases de un lenguaje pequeño (reglas de descuento, filtros de búsqueda, fórmulas) y quieres evaluarlas sin escribir código para cada combinación.

**Solución:** cada regla de la gramática es una clase, cada frase es un árbol de objetos de esas clases y cada nodo sabe interpretarse a partir de un contexto.

**Estructura genérica:**

```mermaid
classDiagram
    direction LR
    class Cliente
    class Contexto
    class Expresion {
        <<interface>>
        +interpretar(ctx Contexto)
    }
    class Terminal {
        -valor
        +interpretar(ctx Contexto)
    }
    class NoTerminal {
        -partes List~Expresion~
        +interpretar(ctx Contexto)
    }
    Cliente ..> Expresion : construye el árbol y lo evalúa
    Terminal ..|> Expresion
    NoTerminal ..|> Expresion
    NoTerminal o-- Expresion : contiene
    Expresion ..> Contexto : lee
```

```nodos
Cliente:
  titulo: Cliente
  texto: Construye el árbol de la frase, a mano o con un analizador, y le pide que se interprete. En el ejemplo, el código que llama a Analizador y a evaluar.
Contexto:
  titulo: Contexto
  texto: Los datos sobre los que se evalúa la frase. En el ejemplo, el Pedido.
Expresion:
  concepto: interpreter
Terminal:
  titulo: Expresión terminal
  texto: Una regla de la gramática que no contiene otras. En el ejemplo, TotalMayorQue y ClienteEs.
NoTerminal:
  titulo: Expresión no terminal
  texto: Una regla que combina otras expresiones e interpreta a partir de lo que dicen sus partes. En el ejemplo, Y y O.
```

Así queda con un caso concreto: reglas de descuento como `total > 100 y cliente = vip o cliente = empleado`, con esta gramática, donde `y` se agrupa antes que `o`:

```text
condicion ::= termino ( "o" termino )*
termino   ::= basica ( "y" basica )*
basica    ::= "total" ">" NUMERO | "cliente" "=" PALABRA
```

Primero, las clases del **árbol de sintaxis abstracta**, una por regla. Esto es el patrón:

```java
record Pedido(BigDecimal total, String cliente) {}   // el contexto

sealed interface Condicion permits TotalMayorQue, ClienteEs, Y, O {
    boolean evaluar(Pedido p);
}
record TotalMayorQue(BigDecimal limite) implements Condicion {      // terminal
    public boolean evaluar(Pedido p) { return p.total().compareTo(limite) > 0; }
}
record ClienteEs(String tipo) implements Condicion {                // terminal
    public boolean evaluar(Pedido p) { return p.cliente().equals(tipo); }
}
record Y(Condicion izq, Condicion der) implements Condicion {        // no terminal
    public boolean evaluar(Pedido p) { return izq.evaluar(p) && der.evaluar(p); }
}
record O(Condicion izq, Condicion der) implements Condicion {        // no terminal
    public boolean evaluar(Pedido p) { return izq.evaluar(p) || der.evaluar(p); }
}
```

Después, un analizador descendente recursivo que convierte el texto en el árbol, con un método por regla de la gramática. La GoF deja el análisis fuera del patrón, pero sin él nadie escribe frases:

```java
final class Analizador {
    private final String[] t;   // palabras separadas por espacios
    private int i = 0;

    Analizador(String regla) { t = regla.trim().split("\\s+"); }

    Condicion analizar() {
        Condicion c = condicion();
        if (i < t.length) throw new IllegalArgumentException("Sobra: " + t[i]);
        return c;
    }
    private Condicion condicion() {
        Condicion c = termino();
        while (i < t.length && t[i].equals("o")) { i++; c = new O(c, termino()); }
        return c;
    }
    private Condicion termino() {
        Condicion c = basica();
        while (i < t.length && t[i].equals("y")) { i++; c = new Y(c, basica()); }
        return c;
    }
    private Condicion basica() {
        String campo = siguiente(), op = siguiente(), valor = siguiente();
        return switch (campo + " " + op) {
            case "total >"   -> new TotalMayorQue(new BigDecimal(valor));
            case "cliente =" -> new ClienteEs(valor);
            default -> throw new IllegalArgumentException("No entiendo: " + campo + " " + op);
        };
    }
    private String siguiente() {
        if (i >= t.length) throw new IllegalArgumentException("Regla incompleta");
        return t[i++];
    }
}

Condicion regla = new Analizador("total > 100 y cliente = vip o cliente = empleado").analizar();
// O[Y[TotalMayorQue[100], ClienteEs[vip]], ClienteEs[empleado]]
regla.evaluar(new Pedido(new BigDecimal("80"), "empleado"));   // true
regla.evaluar(new Pedido(new BigDecimal("150"), "normal"));    // false
regla.evaluar(new Pedido(new BigDecimal("150"), "vip"));       // true
```

Las reglas pasan a ser datos: se guardan en una tabla y las escribe quien conoce el negocio, sin desplegar código. Si además del resultado hace falta imprimir el árbol, optimizarlo o validarlo, cada operación puede ser un visitante (o un `switch` sobre la interfaz sellada) en lugar de un método más en cada nodo.

**Cuándo usarlo:** la gramática es pequeña y estable, las frases cambian más que el código y la velocidad no es crítica. **Cuándo no:** si la gramática crece (paréntesis, precedencias, funciones, mensajes de error con línea y columna), una clase por regla y un analizador a mano se vuelven difíciles de mantener; entonces conviene un **generador de analizadores** como [ANTLR](https://en.wikipedia.org/wiki/ANTLR), que produce el *parser* a partir de la gramática, o, antes aún, un lenguaje de expresiones que ya exista. Tampoco si la evaluación está en un camino crítico: recorrer un árbol es más lento que ejecutar código compilado.

**Cómo aparece hoy:**

- `java.util.regex.Pattern`: `Pattern.compile` analiza la expresión regular y, en la implementación de OpenJDK, construye un árbol de nodos internos que el `Matcher` recorre para buscar coincidencias. Por eso conviene compilar el patrón una vez y reutilizarlo.
- **Spring Expression Language (SpEL)**: `new SpelExpressionParser().parseExpression("total > 100 and cliente == 'vip'")` devuelve una `Expression` cuyo árbol está hecho de nodos del paquete `org.springframework.expression.spel.ast` (como `OpAnd` u `OpGT`), y `getValue(contexto)` lo evalúa. Es lo que hay detrás de `@Value("#{...}")` y de `@PreAuthorize`. Evaluar SpEL escrito por usuarios es inyección de código; si no queda más remedio, con `SimpleEvaluationContext`, que limita lo que la expresión puede hacer.
- Los motores SQL y de plantillas, que analizan la consulta o la plantilla a un árbol antes de ejecutarla.

**Interpreter frente a Composite:** la estructura es la misma, un árbol en el que los nodos compuestos contienen otros nodos. Composite busca tratar igual la parte y el todo; Interpreter da a ese árbol el **significado** de una gramática, y cada clase es una regla.

## Puntos clave

- Strategy encapsula algoritmos intercambiables y se elige por composición; Template Method fija el esqueleto con herencia. Con una sola operación, una función basta.
- Observer desacopla el origen de un cambio de quienes reaccionan; vigila las suscripciones sin baja.
- Chain of Responsibility pasa una petición por eslabones que pueden cortarla; el orden de la cadena es parte de la lógica.
- Command convierte una operación en un objeto que se puede deshacer, encolar o registrar.
- Iterator separa el recorrido de la colección; en Java ya viene en `Iterable` y el for-each, y `Stream` lo cambia por iteración interna.
- State sustituye los condicionales sobre el estado por objetos estado que deciden la transición; con pocos estados, basta un enum y un switch.
- Visitor añade operaciones a una jerarquía estable gracias al doble despacho; en Java 21, `sealed` con `switch` de patrones logra lo mismo con menos código.
- Mediator concentra en un objeto la coordinación entre componentes que no se conocen; vigila que no se convierta en un objeto dios.
- Memento guarda una instantánea opaca para deshacer sin romper la encapsulación; la copia tiene que ser independiente del original.
- Interpreter convierte una gramática pequeña en un árbol de objetos que se evalúa; si la gramática crece, mejor un *parser* generado o un lenguaje de expresiones existente.

## Referencias

- Refactoring.Guru, [Strategy](https://refactoring.guru/design-patterns/strategy), [Observer](https://refactoring.guru/design-patterns/observer), [Command](https://refactoring.guru/design-patterns/command) y [Template Method](https://refactoring.guru/design-patterns/template-method).
- Refactoring.Guru, [Chain of Responsibility](https://refactoring.guru/design-patterns/chain-of-responsibility), [State](https://refactoring.guru/design-patterns/state), [Mediator](https://refactoring.guru/design-patterns/mediator) y [Memento](https://refactoring.guru/design-patterns/memento).
- Spring Security, [Architecture](https://docs.spring.io/spring-security/reference/servlet/architecture.html): `FilterChainProxy` y `SecurityFilterChain`.
- Oracle, [`javax.servlet.Filter`](https://docs.oracle.com/javaee/7/api/javax/servlet/Filter.html) y [`java.sql.Savepoint`](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/Savepoint.html).
- Refactoring.Guru, [Iterator](https://refactoring.guru/design-patterns/iterator) y [Visitor](https://refactoring.guru/design-patterns/visitor); Wikipedia, [Interpreter pattern](https://en.wikipedia.org/wiki/Interpreter_pattern) y [Double dispatch](https://en.wikipedia.org/wiki/Double_dispatch).
- Java SE 21, [`Iterable`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Iterable.html), [la sentencia for mejorada (JLS 14.14.2)](https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.14.2), [`FileVisitor`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/FileVisitor.html) y [`Pattern`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html).
- OpenJDK, [JEP 409: Sealed Classes](https://openjdk.org/jeps/409) y [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441).
- Spring Framework, [Spring Expression Language (SpEL)](https://docs.spring.io/spring-framework/reference/core/expressions.html).
