# Algo que comparten todos

## Lo que vas a aprender

- **2.6.3** Guardar algo que comparten todos los objetos de un molde (`static`, atributos de clase).

## La pizarra de la clase

En tu clase, cada alumno tiene su propio estuche. Pero en la pared hay **una sola pizarra**, que es de todos. Si alguien escribe en ella, todos lo ven.

Con los moldes pasa igual:

- Los atributos normales son como los estuches: **cada objeto** tiene los suyos.
- Un atributo **del molde** es como la pizarra: hay **uno solo**, y lo comparten todos los objetos de ese molde.

## Contar cuántos robots se han fabricado

Imagina que quieres saber cuántos robots ha fabricado la fábrica. Ningún robot por separado lo sabe. Pero el molde sí puede llevar la cuenta.

- **En Java** se escribe `static` delante del atributo. *Static* significa «fijo»: no va en cada objeto, va en el molde.
- **En Python** se escribe el atributo dentro de la clase, fuera de `__init__`. Se usa con el nombre del molde: `Robot.fabricados`.

```java pestaña
class Robot {
    static int fabricados = 0;   // uno solo, del molde

    String nombre;               // uno por robot

    Robot(String nombre) {
        this.nombre = nombre;
        fabricados = fabricados + 1;
    }
}

void main() {
    var bip = new Robot("Bip");
    var bop = new Robot("Bop");
    var bup = new Robot("Bup");
    IO.println("Robots fabricados: " + Robot.fabricados);
}
```

```python pestaña
class Robot:
    fabricados = 0               # uno solo, del molde

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre     # uno por robot
        Robot.fabricados = Robot.fabricados + 1


bip = Robot("Bip")
bop = Robot("Bop")
bup = Robot("Bup")
print(f"Robots fabricados: {Robot.fabricados}")
```

```text
Robots fabricados: 3
```

Cada vez que nace un robot, su constructor suma 1 a la cuenta del molde. Al final, la cuenta vale 3, aunque cada robot solo se haya contado a sí mismo.

```mermaid
flowchart TB
    M["🍪 <b>Molde Robot</b><br/>🎒 fabricados: 3<br/>uno solo para todos"]
    M -->|"fabrica"| A["🧸 <b>Bip</b><br/>🎒 nombre: Bip"]
    M -->|"fabrica"| B["🧸 <b>Bop</b><br/>🎒 nombre: Bop"]
    M -->|"fabrica"| C["🧸 <b>Bup</b><br/>🎒 nombre: Bup"]
    class M proceso
    class A,B,C dato
```

```nodos
M:
  titulo: El molde Robot
  texto: Guarda la cuenta de robots fabricados. Hay una sola cuenta, que comparten todos.
A:
  titulo: Bip
  texto: Tiene su propio nombre. La cuenta no está dentro de Bip, sino en el molde.
B:
  titulo: Bop
  texto: Otro robot con su propio nombre.
C:
  titulo: Bup
  texto: Al nacer, su constructor sumó 1 a la cuenta del molde, que pasó de 2 a 3.
```

## Cuidado con la pizarra

Lo compartido es cómodo, pero si cualquiera puede cambiarlo, es fácil liarse. Úsalo solo para cosas que de verdad son **de todos**. Por ejemplo, una cuenta o un valor que no cambia, como el máximo de vidas de un juego. Lo que es de cada objeto va en sus atributos normales.

## Para recordar

- Los atributos normales son de cada objeto; los del molde son uno solo para todos.
- Java: `static` delante del atributo. Python: el atributo dentro de la clase, fuera de `__init__`.
- Se usan con el nombre del molde: `Robot.fabricados`.
- Usa lo compartido solo para cosas que de verdad son de todos.

## Para saber más

- dev.java, [More on Classes](https://dev.java/learn/language/oop/classes-objects/more-on-classes/) (en inglés; apartado *Understanding Class Members*).
- Documentación de Python, [Class and Instance Variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables) (en inglés).
