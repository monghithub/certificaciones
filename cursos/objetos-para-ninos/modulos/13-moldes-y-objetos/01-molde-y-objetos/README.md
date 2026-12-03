# El molde y las galletas

## Lo que vas a aprender

- **1.3.1** Distinguir el molde (clase) de los objetos hechos con él.

## Un molde, muchas galletas

Con un molde de galletas con forma de estrella puedes hacer muchas galletas. Todas tienen forma de estrella, pero cada una es una galleta distinta: a una le pones chocolate y a otra, azúcar.

En programación pasa lo mismo:

- El **molde** 🍪 dice cómo serán los objetos: qué sabrán y qué sabrán hacer. Los programadores lo llaman *clase*.
- Cada **objeto** 🧸 se fabrica con el molde. Los programadores también lo llaman *instancia* de la clase.

El molde no es una galleta: no te lo puedes comer. Igual, la clase no es un objeto: es la descripción para fabricarlos.

```mermaid
flowchart TB
    M["🍪 <b>Molde Gato</b><br/>todos tendrán nombre y vidas"]
    M -->|"fabrica"| A["🧸 <b>Misi</b><br/>nombre: Misi, vidas: 7"]
    M -->|"fabrica"| B["🧸 <b>Bigotes</b><br/>nombre: Bigotes, vidas: 7"]
    M -->|"fabrica"| C["🧸 <b>Nube</b><br/>nombre: Nube, vidas: 7"]
    class M proceso
    class A,B,C dato
```

```nodos
M:
  titulo: El molde Gato
  texto: La clase. Dice que cada gato tendrá un nombre y unas vidas, pero no es ningún gato en concreto.
A:
  titulo: Misi
  texto: Un objeto hecho con el molde Gato. Tiene su propio nombre y sus propias vidas.
B:
  titulo: Bigotes
  texto: Otro objeto del mismo molde. Si Misi pierde una vida, Bigotes no.
C:
  titulo: Nube
  texto: Un tercer objeto. Con un molde se pueden fabricar todos los objetos que quieras.
```

## El molde en código

Un molde se escribe con la palabra `class`, que significa «clase». Después va su nombre, que empieza por **mayúscula**: `Gato`.

```java pestaña
class Gato {
    String nombre;
    int vidas;
}

void main() {
    var misi = new Gato();
    misi.nombre = "Misi";
    misi.vidas = 7;
    var bigotes = new Gato();
    bigotes.nombre = "Bigotes";
    bigotes.vidas = 7;
    bigotes.vidas = bigotes.vidas - 1;
    IO.println(misi.nombre + ": " + misi.vidas + " vidas");
    IO.println(bigotes.nombre + ": " + bigotes.vidas + " vidas");
}
```

```python pestaña
class Gato:
    pass    # de momento, el molde está vacío


misi = Gato()
misi.nombre = "Misi"
misi.vidas = 7
bigotes = Gato()
bigotes.nombre = "Bigotes"
bigotes.vidas = 7
bigotes.vidas = bigotes.vidas - 1
print(misi.nombre + ": " + str(misi.vidas) + " vidas")
print(bigotes.nombre + ": " + str(bigotes.vidas) + " vidas")
```

```text
Misi: 7 vidas
Bigotes: 6 vidas
```

## Fabricar un objeto

- **En Java** se fabrica con la palabra `new`, que significa «nuevo»: `new Gato()`.
- **En Python** basta con escribir el nombre del molde con paréntesis: `Gato()`.

Cada vez que lo haces, sale un objeto nuevo. `misi` y `bigotes` salen del mismo molde, pero son dos gatos distintos: Bigotes pierde una vida y Misi sigue con 7.

En Java, el molde dice qué tendrá cada gato: `String nombre;` e `int vidas;`. En Python, el molde está vacío de momento: `pass` significa «nada por ahora». Cada gato recibe su nombre y sus vidas después.

En Java, `var` delante de `misi` crea una caja nueva y deja que Java adivine su tipo: como guardas un `new Gato()`, la caja es de tipo `Gato`.

Este programa todavía es un poco torpe: hay que poner el nombre y las vidas de cada gato a mano después de fabricarlo. En la lección del constructor verás cómo hacerlo al fabricarlo. Así lo hace todo el mundo.

## Para recordar

- La clase es el molde 🍪; los objetos 🧸 se fabrican con él.
- Todos los objetos de un molde tienen lo mismo (nombre, vidas), pero cada uno con sus valores.
- `class` crea el molde. Su nombre empieza por mayúscula.
- Java fabrica con `new Gato()`; Python, con `Gato()`.

## Para saber más

- dev.java, [Creating Objects](https://dev.java/learn/language/oop/classes-objects/creating-objects/) (en inglés).
- Documentación de Python, [A First Look at Classes](https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes) (en inglés).
