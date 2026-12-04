# Cohesión y acoplamiento

## Objetivos de aprendizaje

- **3.2.1** Valorar la cohesión y el acoplamiento de un diseño.

## Dos medidas que van juntas

| | Qué mide | Lo que se busca | Señal de problema |
|---|---|---|---|
| **Cohesión** | Cuánto trabaja junto lo que hay **dentro** de una clase | Alta: los métodos usan los mismos atributos y cambian por el mismo motivo | Grupos de métodos que no se tocan entre sí; nombres con «y» o «Gestor» |
| **Acoplamiento** | Cuánto depende una clase de los **detalles** de otras | Bajo: conoce pocas clases y solo su contrato | Un cambio en una clase obliga a tocar muchas otras |

Las dos se mueven juntas: si una clase hace demasiadas cosas (baja cohesión), acaba conociendo a demasiadas clases (alto acoplamiento).

```mermaid
flowchart LR
    subgraph MAL["⚠️ <b>Baja cohesión, alto acoplamiento</b>"]
        G["🧰 <b>GestorPedidos</b><br/>precios, PDF, correo, BD"]
    end
    subgraph BIEN["✅ <b>Alta cohesión, bajo acoplamiento</b>"]
        P["🧾 <b>Pedido</b><br/>líneas y total"]
        F["📄 <b>FacturaPdf</b>"]
        N["📧 <b>Notificador</b>"]
    end
    F -->|"usa"| P
    N -->|"usa"| P
    class G aviso
    class P dato
    class F,N proceso
```

```nodos
MAL:
  titulo: Diseño con una clase que lo hace todo
  texto: Mezcla responsabilidades y depende de muchas bibliotecas. Cualquier cambio la toca.
G:
  titulo: GestorPedidos
  texto: Calcula precios, genera PDF, envía correos y guarda en la base de datos. Baja cohesión.
BIEN:
  titulo: Diseño repartido
  texto: Cada clase tiene un propósito y depende de pocas otras.
P:
  concepto: cohesion
  texto: El pedido solo sabe de sus líneas y su total. No conoce PDF ni correo.
F:
  concepto: acoplamiento
  texto: La factura depende del pedido, pero el pedido no depende de ella.
N:
  titulo: Notificador
  texto: Avisa al cliente. Se puede cambiar sin tocar el pedido.
```

## Cómo medir sin herramientas

- **Cohesión:** para cada método, ¿qué atributos usa? Si los métodos se reparten en grupos que no comparten atributos, la clase son varias clases juntas.
- **Acoplamiento:** cuenta los `import` y los tipos que aparecen en los parámetros y atributos. Muchos tipos de mundos distintos (red, ficheros, interfaz, dominio) en una clase son mala señal.

Existen métricas formales (LCOM para la cohesión, acoplamiento aferente y eferente), que calculan herramientas de análisis estático. Para el día a día bastan las preguntas anteriores.

## Acoplarse bien

No se trata de no depender de nada, sino de depender de lo **estable**: interfaces antes que clases concretas, objetos de valor antes que entidades con mucha lógica, y el dominio antes que la infraestructura.

## Puntos clave

- Cohesión: cuánto trabaja junto lo de dentro de una clase. Se busca alta.
- Acoplamiento: cuánto depende una clase de los detalles de otras. Se busca bajo.
- Una clase que hace demasiado tiene baja cohesión y alto acoplamiento a la vez.
- Grupos de métodos que no comparten atributos indican varias clases en una.
- Depende de lo estable: interfaces, objetos de valor y el dominio.

## Referencias

- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
- En «Informática Básica»: [Responsabilidad única](/c/informatica-basica/modulo/01-principios-solid/01-responsabilidad-unica) y [Olores de código](/c/informatica-basica/modulo/34-codigo-limpio-y-refactorizacion/02-olores-de-codigo).
