# De la historia al código

## Lo que vas a aprender

- **1.4.1** Pasar de una historia a moldes y acciones.

## Empieza por contar la historia

Antes de escribir código, cuenta con palabras qué tiene que pasar. Por ejemplo:

> En un tablero hay un **robot** llamado Bip. El robot tiene una **posición** y lleva la cuenta de sus **estrellas**. Puede **moverse** a la derecha o hacia arriba. En el tablero hay **estrellas**; cada una está en una **casilla**. Cuando el robot está en la casilla de una estrella, puede **recogerla**. Una estrella recogida ya no se puede volver a recoger.

## Sustantivos y verbos

Ahora busca en la historia dos tipos de palabras:

- Los **sustantivos** (cosas) que hacen algo o tienen datos propios suelen ser **moldes** 🍪: *robot*, *estrella*.
- Los sustantivos que **describen** a otro suelen ser **atributos** 🎒: la *posición* y las *estrellas* que lleva el robot, la *casilla* de la estrella.
- Los **verbos** (acciones) suelen ser **métodos** 🎮: *moverse*, *recoger*.

| En la historia | En el código | Símbolo |
|---|---|---|
| robot, estrella | Moldes `Robot` y `Estrella` | 🍪 |
| nombre, posición, estrellas que lleva | Atributos `nombre`, `x`, `y`, `estrellas` del robot | 🎒 |
| casilla de la estrella, si está recogida | Atributos `x`, `y`, `recogida` de la estrella | 🎒 |
| moverse, recoger | Métodos `mover` y `recoger` del robot | 🎮 |

No todos los sustantivos son moldes. El *tablero* aparece en la historia, pero en este juego no tiene datos propios ni hace nada. Basta con las posiciones `x` e `y`. Si más adelante el tablero tuviera paredes, quizá sí sería un molde.

## ¿De quién es cada acción?

Una pregunta importante: ¿quién **recoge**, el robot o la estrella? En la historia, el robot recoge la estrella. Así que `recoger` es un método del robot, que recibe la estrella como ingrediente: `bip.recoger(estrella)`.

Un buen truco: la acción va en el molde que **tiene los datos** que cambian. Recoger cambia las estrellas que lleva el robot y marca la estrella como recogida.

```mermaid
flowchart LR
    subgraph R["🍪 <b>Molde Robot</b>"]
        RA["🎒 <b>Sabe</b><br/>nombre, x, y, estrellas"]
        RM["🎮 <b>Hace</b><br/>mover, recoger"]
    end
    subgraph E["🍪 <b>Molde Estrella</b>"]
        EA["🎒 <b>Sabe</b><br/>x, y, recogida"]
    end
    RM -->|"✉️ recoger mira y marca"| EA
    class RA,EA dato
    class RM accion
```

```nodos
R:
  titulo: El molde Robot
  texto: Sale del sustantivo «robot». Tiene datos propios y hace cosas.
RA:
  titulo: Lo que sabe el robot
  texto: Su nombre, su posición (x, y) y cuántas estrellas lleva.
RM:
  titulo: Lo que hace el robot
  texto: Salen de los verbos «moverse» y «recoger».
E:
  titulo: El molde Estrella
  texto: Sale del sustantivo «estrella». Cada estrella del tablero es un objeto de este molde.
EA:
  titulo: Lo que sabe una estrella
  texto: En qué casilla está y si ya la han recogido.
```

## Pasos para tu propio programa

1. Cuenta la historia en pocas frases.
2. Subraya los sustantivos y los verbos.
3. Decide qué sustantivos son moldes y cuáles son atributos.
4. Pon cada verbo en el molde cuyos datos cambia.
5. Escribe el código y pruébalo poco a poco.

## Para recordar

- Antes de programar, cuenta la historia con palabras.
- Los sustantivos con datos propios son moldes; los que describen a otro, atributos.
- Los verbos son métodos.
- Cada acción va en el molde cuyos datos cambia.
- No todos los sustantivos tienen que ser moldes.

## Para saber más

- dev.java, [Objects, Classes, Interfaces, Packages, and Inheritance](https://dev.java/learn/language/oop/classes/) (en inglés).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html) (en inglés).
