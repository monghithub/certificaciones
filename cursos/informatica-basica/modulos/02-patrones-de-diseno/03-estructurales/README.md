# Patrones estructurales

## Objetivos de aprendizaje

- **3.1** Usar Adapter para integrar una interfaz incompatible.
- **3.2** Usar Decorator para añadir comportamientos combinables sin subclases.
- **3.3** Usar Facade para simplificar un subsistema y Proxy para controlar el acceso a un objeto.
- **3.4** Distinguir patrones estructurales que se parecen (Adapter, Decorator, Proxy y Facade).

> **Patrones estructurales de esta lección:** cómo se combinan clases y objetos.
>
> | Patrón | Problema que resuelve | Idea en una línea | Misma interfaz que lo que envuelve |
> |---|---|---|---|
> | [Adapter](#adapter) | Un componente cuya interfaz no encaja con la que espera tu código | Una clase que implementa la interfaz esperada y traduce las llamadas | No: ofrece otra |
> | [Decorator](#decorator) | Comportamientos opcionales que se quieren combinar sin una subclase por combinación | Objetos que envuelven a otro con su misma interfaz y se apilan como capas | Sí |
> | [Facade](#facade) | Un subsistema con muchas clases y pasos, del que casi todos necesitan una sola operación | Una clase con la operación simple que coordina el subsistema por dentro | No: ofrece una más simple |
> | [Proxy](#proxy) | Controlar el acceso a un objeto (carga perezosa, permisos, caché, remoto) sin que el cliente lo note | Un sustituto con la misma interfaz que decide cuándo y cómo delegar | Sí |
>
> Al final, [Parecidos razonables](#parecidos-razonables) compara los cuatro. Bridge, Composite y Flyweight quedan fuera de este tema.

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

## Parecidos razonables

| Patrón | Misma interfaz que el envuelto | Para qué |
|---|---|---|
| **Adapter** | No: ofrece **otra** interfaz | Hacer encajar algo incompatible |
| **Decorator** | Sí | **Añadir** comportamiento, combinable |
| **Proxy** | Sí | **Controlar el acceso** (perezoso, permisos, remoto, caché) |
| **Facade** | No: ofrece una interfaz **más simple** a un conjunto | Simplificar un subsistema |

Decorator y Proxy tienen una estructura casi idéntica; los distingue la **intención**: el decorador añade funcionalidad que el cliente elige apilar; el *proxy* gestiona el acceso al objeto, a menudo de forma transparente.

## Puntos clave

- Adapter traduce una interfaz incompatible a la que espera el cliente.
- Decorator envuelve un objeto con la misma interfaz para añadir comportamiento; los decoradores se apilan.
- Facade ofrece una operación simple sobre un subsistema complejo.
- Proxy se pone delante de un objeto con su misma interfaz para controlar el acceso.
- Decorator y Proxy se parecen en la forma y se distinguen por la intención.

## Referencias

- Refactoring.Guru, [Adapter](https://refactoring.guru/design-patterns/adapter), [Decorator](https://refactoring.guru/design-patterns/decorator), [Facade](https://refactoring.guru/design-patterns/facade) y [Proxy](https://refactoring.guru/design-patterns/proxy).
