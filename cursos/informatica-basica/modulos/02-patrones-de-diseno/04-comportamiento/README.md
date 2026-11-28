# Patrones de comportamiento

## Objetivos de aprendizaje

- **4.1** Usar Strategy para elegir un algoritmo en tiempo de ejecución.
- **4.2** Usar Observer para notificar cambios sin acoplar el origen a quien reacciona.
- **4.3** Usar Command para convertir operaciones en objetos que se pueden deshacer o encolar.
- **4.4** Comparar Template Method con Strategy.

> **Patrones de comportamiento de esta lección:** cómo se reparten las responsabilidades y se comunican los objetos.
>
> | Patrón | Problema que resuelve | Idea en una línea | Ejemplo en Java |
> |---|---|---|---|
> | [Strategy](#strategy) | Varias formas de hacer lo mismo, y se elige una según el caso | Cada algoritmo implementa una interfaz común y el cliente recibe el que toca | `Comparator` en `lista.sort(...)` |
> | [Observer](#observer) | Varias partes deben reaccionar a un cambio sin que el origen dependa de ellas | El origen guarda una lista de suscriptores y les notifica | Escuchadores de eventos |
> | [Command](#command) | Tratar una operación como un dato: deshacerla, encolarla o registrarla | Cada operación es un objeto con `ejecutar()` y, si hace falta, `deshacer()` | `Runnable` enviado a un `Executor` |
> | [Template Method](#template-method-frente-a-strategy) | Un algoritmo con un esqueleto fijo y algunos pasos que varían | Una clase base fija el orden y las subclases rellenan los pasos | `setUp` y `tearDown` alrededor de cada prueba |
>
> Los otros siete de la GoF (Chain of Responsibility, Interpreter, Iterator, Mediator, Memento, State y Visitor) quedan fuera de este tema.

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

## Puntos clave

- Strategy encapsula algoritmos intercambiables; con una sola operación, una función basta.
- Observer desacopla el origen de un cambio de quienes reaccionan; vigila las suscripciones sin baja.
- Command convierte una operación en un objeto que se puede deshacer, encolar o registrar.
- Template Method fija el esqueleto con herencia; Strategy cambia el algoritmo entero con composición.

## Referencias

- Refactoring.Guru, [Strategy](https://refactoring.guru/design-patterns/strategy), [Observer](https://refactoring.guru/design-patterns/observer), [Command](https://refactoring.guru/design-patterns/command) y [Template Method](https://refactoring.guru/design-patterns/template-method).
