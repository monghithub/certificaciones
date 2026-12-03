# Dibujar moldes

## Lo que vas a aprender

- **2.5.2** Dibujar moldes y sus relaciones, y reconocer el dibujo UML de los mayores.

## Antes de programar, dibuja

Antes de escribir un programa con varios moldes, conviene dibujarlos en un papel. Así ves de un vistazo qué hay y cómo se relaciona cada cosa. En este curso has visto dibujos así todo el rato.

Para dibujar un molde:

1. Una caja con 🍪 y su nombre.
2. Dentro, 🎒 lo que sabe y 🎮 lo que hace. Marca con 🔒 lo secreto.
3. Flechas con palabras entre los moldes: «👪 es un», «🧱 está hecho de», «tiene», «🤝 conoce a».

Este es el dibujo del equipo de robots de la práctica:

```mermaid
flowchart TB
    E["🍪 <b>Equipo</b><br/>🎒 nombre<br/>🎮 fichar, despedir, presentar"]
    N["🍪 <b>Entrenadora</b><br/>🎒 nombre"]
    R["🍪 <b>Robot</b><br/>🎒 nombre"]
    B["🍪 <b>Bateria</b><br/>🎒 carga"]
    E -->|"🤝 conoce a"| N
    E -->|"tiene"| R
    R -->|"🧱 está hecho de"| B
    class E accion
    class N,R proceso
    class B dato
```

```nodos
E:
  titulo: Equipo
  texto: Conoce a su entrenadora y tiene una lista de robots que puede fichar y despedir.
N:
  titulo: Entrenadora
  texto: Existe por su cuenta. El equipo solo sabe quién es.
R:
  titulo: Robot
  texto: Se crea fuera del equipo. Puede entrar y salir del equipo y sigue existiendo.
B:
  titulo: Batería
  texto: Cada robot crea la suya al nacer. Es parte del robot.
```

## El dibujo de los mayores: UML

Los programadores de todo el mundo usan un dibujo con reglas fijas, para entenderse aunque hablen idiomas distintos. Se llama **UML**, que en inglés quiere decir «lenguaje de modelado unificado». Es igual que el nuestro, pero con otros símbolos.

Así es la hucha en UML:

```text
┌──────────────────────┐
│        Hucha         │   ← el nombre del molde
├──────────────────────┤
│ - monedas: int       │   ← lo que sabe
├──────────────────────┤
│ + meter(cantidad)    │   ← lo que hace
│ + getMonedas(): int  │
└──────────────────────┘
```

- La caja tiene tres pisos: nombre, lo que sabe y lo que hace.
- Un **menos** `-` delante significa secreto 🔒 (*private*).
- Un **más** `+` delante significa a la vista 🔓 (*public*).
- `: int` dice el tipo de dato.

Y así son las relaciones:

```text
Perro ───────▷ Animal        Perro es un Animal          (triángulo vacío)
Pajaro ─ ─ ─ ▷ Volador       Pajaro cumple Volador       (línea de puntos y triángulo)
Robot ◆─────── Bateria       Robot está hecho de Bateria (rombo relleno)
Equipo ◇────── Robot         Equipo tiene Robots         (rombo vacío)
Equipo ─────── Entrenadora   Equipo conoce a Entrenadora (línea sola)
```

## Nuestro dibujo y el de los mayores

| Nuestro dibujo | UML | Qué significa |
|---|---|---|
| 🔒 / 🔓 | `-` / `+` | Secreto / a la vista |
| 👪 es un | Línea con triángulo vacío ▷ | Herencia |
| 📜 cumple | Línea de puntos con triángulo ▷ | Cumplir una interfaz |
| 🧱 está hecho de | Rombo relleno ◆ | Composición |
| tiene | Rombo vacío ◇ | Agregación |
| 🤝 conoce a | Línea sola | Asociación |

No hace falta que te aprendas los símbolos de UML ahora. Si un día ves uno de estos dibujos, sabrás que es lo mismo que ya haces con tus emojis.

## Para recordar

- Dibuja los moldes antes de programar: caja, lo que sabe, lo que hace y flechas con palabras.
- UML es el dibujo con reglas fijas que usan los programadores.
- En UML, `-` es secreto y `+` es a la vista.
- El triángulo es herencia, el rombo relleno «está hecho de», el rombo vacío «tiene» y la línea sola «conoce a».

## Para saber más

- Object Management Group, [About the Unified Modeling Language Specification](https://www.omg.org/spec/UML/) (en inglés, para mayores).
- dev.java, [Objects, Classes, Interfaces, Packages, and Inheritance](https://dev.java/learn/language/oop/classes/) (en inglés).
