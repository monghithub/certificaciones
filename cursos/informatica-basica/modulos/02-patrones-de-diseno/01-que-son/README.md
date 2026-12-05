# Qué son los patrones de diseño

## Objetivos de aprendizaje

- **1.1** Explicar qué es un patrón de diseño y qué partes lo describen.
- **1.2** Situar el catálogo de la «banda de los cuatro» y sus tres categorías.
- **1.3** Aplicar los dos principios generales del libro: programar contra interfaces y preferir la composición.

## Qué es un patrón

Un **patrón de diseño** es una solución probada a un problema de diseño que se repite. No es código para copiar: es una **plantilla** que se adapta a cada caso. Cada patrón se describe con cuatro elementos:

| Elemento | Qué aporta |
|---|---|
| **Nombre** | Un vocabulario común: decir «aquí va un Decorator» resume un párrafo de explicación |
| **Problema** | Cuándo aplicarlo y en qué contexto |
| **Solución** | Los elementos, sus relaciones y responsabilidades, sin fijar una implementación concreta |
| **Consecuencias** | Lo que se gana y lo que se paga: flexibilidad, complejidad, rendimiento |

El valor más subestimado es el **nombre**. En una revisión de código, «esto es un Strategy» comunica la intención al instante.

## El catálogo de la GoF

En 1994, Erich Gamma, Richard Helm, Ralph Johnson y John Vlissides publicaron *Design Patterns: Elements of Reusable Object-Oriented Software*. Por ser cuatro autores se les conoce como la **banda de los cuatro** (*Gang of Four*, GoF). El libro recoge **23 patrones** en tres categorías:

| Categoría | Trata de | Patrones |
|---|---|---|
| **Creacionales** (5) | Cómo se crean los objetos | Abstract Factory, Builder, Factory Method, Prototype, Singleton |
| **Estructurales** (7) | Cómo se combinan clases y objetos | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy |
| **De comportamiento** (11) | Cómo se reparten responsabilidades y se comunican los objetos | Chain of Responsibility, Command, Interpreter, Iterator, Mediator, Memento, Observer, State, Strategy, Template Method, Visitor |

Este tema recorre los 23, cada uno con su problema, su estructura genérica, un ejemplo en Java y cuándo conviene usarlo: los creacionales en la lección 2, los estructurales en la 3 y los de comportamiento en la 4. No todos pesan lo mismo hoy: Strategy, Observer, Builder o Decorator se escriben a menudo; otros están tan integrados en los lenguajes y las bibliotecas que apenas se escriben a mano (Iterator está en el `for` de Java y Python), y algunos, como Interpreter o Flyweight, resuelven problemas que aparecen poco. Por eso, dentro de cada lección van de más a menos usados, con una sección que explica el porqué, y la lección 5 trata de cuándo no usar un patrón.

## Los dos principios del libro

El primer capítulo del libro propone dos principios que atraviesan todo el catálogo:

1. **«Programa contra una interfaz, no contra una implementación».** El cliente depende de un tipo abstracto (`Descuento`, `Fuente`), así que se le puede pasar cualquier implementación sin cambiarlo. Es la misma idea que la inversión de dependencias de SOLID.
2. **«Prefiere la composición de objetos a la herencia de clases».** La herencia fija el comportamiento al compilar y acopla la subclase a los detalles de la base. La composición permite combinar piezas y cambiarlas en tiempo de ejecución.

```mermaid
flowchart LR
    subgraph HER["<b>Herencia</b>"]
        B["<b>Informe</b>"] --> S1["<b>InformePdf</b>"]
        B --> S2["<b>InformePdfComprimido</b>"]
    end
    subgraph COM["<b>Composición</b>"]
        I["<b>Informe</b>"] -->|"usa"| F["<b>Formato</b>"]
        F -.-> P["<b>Pdf</b>"]
        F -.-> Z["<b>Comprimido</b>"]
    end
    class B,I componente
    class S1,S2,P,Z dato
    class F idea
    class F foco
```

```nodos
HER:
  titulo: Herencia
  texto: Cada combinación de comportamientos necesita una subclase. Con tres formatos y dos opciones de compresión ya son seis clases.
B:
  titulo: Clase base
  texto: Las subclases dependen de sus detalles internos.
S1:
  titulo: Subclase
  texto: Fija el comportamiento al compilar.
S2:
  titulo: Subclase combinada
  texto: Aparece una por cada combinación; es la explosión de subclases.
COM:
  concepto: composicion-sobre-herencia
I:
  titulo: Objeto que compone
  texto: Recibe sus colaboradores y los usa a través de una interfaz.
F:
  titulo: Interfaz del colaborador
  texto: Es el punto donde se enchufan las variantes, como en Strategy o Decorator.
P:
  titulo: Variante
  texto: Una implementación de la interfaz.
Z:
  concepto: decorator
  texto: Una variante que envuelve a otra y añade comportamiento; se combinan apilándolas.
```

## Puntos clave

- Un patrón es una solución probada a un problema que se repite: nombre, problema, solución y consecuencias.
- El nombre del patrón es un vocabulario común que acelera la comunicación.
- La GoF publicó en 1994 un catálogo de 23 patrones: 5 creacionales, 7 estructurales y 11 de comportamiento.
- «Programa contra una interfaz» y «prefiere la composición a la herencia» son los dos principios del libro.
- Algunos patrones ya vienen integrados en los lenguajes, como Iterator.

## Referencias

- Wikipedia, [Design Patterns](https://en.wikipedia.org/wiki/Design_Patterns).
- Wikipedia, [Composition over inheritance](https://en.wikipedia.org/wiki/Composition_over_inheritance).
- Refactoring.Guru, [catálogo de patrones](https://refactoring.guru/design-patterns).
