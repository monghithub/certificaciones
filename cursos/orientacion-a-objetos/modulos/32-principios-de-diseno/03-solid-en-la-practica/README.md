# SOLID en la práctica

## Objetivos de aprendizaje

- **3.2.3** Reconocer los principios SOLID en código orientado a objetos.

## Ya los has usado

Los cinco principios **SOLID** se explican a fondo, con ejemplos en Java y Python, en el tema [Principios SOLID](/c/informatica-basica/modulo/01-principios-solid/01-responsabilidad-unica) de «Informática Básica». Aquí se trata de **reconocerlos** en lo que ya has escrito en este curso:

| Principio | En una frase | Dónde lo has visto |
|---|---|---|
| **S**: responsabilidad única | Una clase cambia por un solo motivo | `Pedido`, `FacturaPdf` y `Notificador` separados en la lección de cohesión |
| **O**: abierto/cerrado | Se amplía sin modificar lo que funciona | El bucle de figuras no cambia al añadir un `Rombo` (polimorfismo) |
| **L**: sustitución de Liskov | Un subtipo se usa donde se espera el tipo base sin sorpresas | El criterio de herencia: si la subclase no sustituye a la superclase, compón |
| **I**: segregación de interfaces | Nadie depende de métodos que no usa | La agenda compuesta ofrece tres operaciones, no todas las de un mapa |
| **D**: inversión de dependencias | Lo importante no depende de los detalles | El `Avisador` depende de `Canal`, no de `Correo` ni de `Sms` |

```mermaid
flowchart LR
    subgraph S["🧱 <b>SOLID</b>"]
        S1["🎯 <b>Responsabilidad única</b>"]
        S2["🧩 <b>Abierto/cerrado</b>"]
        S3["🔁 <b>Liskov</b>"]
        S4["✂️ <b>Segregación de interfaces</b>"]
        S5["🔌 <b>Inversión de dependencias</b>"]
    end
    S --> O["🏁 <b>Objetivo común</b><br/>alta cohesión, bajo acoplamiento"]
    class S1,S2,S3,S4,S5 proceso
    class O dato
```

```nodos
S:
  concepto: solid
S1:
  titulo: Responsabilidad única
  texto: Una clase tiene un solo motivo para cambiar, el de un único actor del negocio.
S2:
  titulo: Abierto/cerrado
  texto: Se añaden comportamientos nuevos con clases nuevas, sin tocar las existentes. Se apoya en el polimorfismo.
  seccion: 23-polimorfismo/01-despacho-dinamico
S3:
  titulo: Sustitución de Liskov
  texto: Una subclase debe poder usarse donde se espera la superclase sin romper lo que esta promete. Se ve a fondo en el nivel Experto.
S4:
  titulo: Segregación de interfaces
  texto: Interfaces pequeñas y específicas, para que nadie dependa de métodos que no usa.
S5:
  concepto: inyeccion-de-dependencias
  texto: Las clases importantes dependen de abstracciones; los detalles se les pasan desde fuera.
O:
  titulo: Objetivo común
  texto: Los cinco persiguen lo mismo que la cohesión y el acoplamiento de la lección anterior.
  seccion: 32-principios-de-diseno/01-cohesion-y-acoplamiento
```

## Con criterio

Los principios son heurísticas, no leyes. Aplicados de más, producen interfaces con una sola implementación, clases de una línea y capas sin propósito. El tema de SOLID de «Informática Básica» dedica una lección a [usarlos con criterio](/c/informatica-basica/modulo/01-principios-solid/06-usar-con-criterio). Regla práctica: aplícalos cuando aparece el coste de no hacerlo (un cambio que toca muchas clases, una prueba imposible de escribir), no antes.

## Puntos clave

- SOLID reúne cinco principios con un objetivo común: alta cohesión y bajo acoplamiento.
- Responsabilidad única: un motivo para cambiar. Abierto/cerrado: ampliar sin modificar.
- Liskov: los subtipos sustituyen al tipo base sin sorpresas. Segregación: interfaces pequeñas.
- Inversión de dependencias: depender de abstracciones y recibir los detalles desde fuera.
- Son heurísticas: aplícalos cuando aparece el coste de no hacerlo.

## Referencias

- En «Informática Básica»: tema [Principios SOLID](/c/informatica-basica/modulo/01-principios-solid/01-responsabilidad-unica).
- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/).
