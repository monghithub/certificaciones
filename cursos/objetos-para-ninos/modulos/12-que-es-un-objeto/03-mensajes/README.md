# Los objetos se piden cosas

## Lo que vas a aprender

- **1.2.3** Explicar cómo se piden cosas los objetos (mensajes).

## Pedir, no hacer por el otro

Cuando quieres que tu perro se siente, no le doblas las patas. Le dices «¡siéntate!» y él lo hace a su manera.

Los objetos funcionan igual. Un objeto no cambia los datos de otro: le **pide** que haga algo. A esa petición se le llama **mensaje** ✉️.

En el código, un mensaje se escribe con un **punto**: primero el objeto, luego un punto y luego lo que le pides.

```java pestaña
toby.sentarse();      // a Toby: «siéntate»
bip.andar(3);         // a Bip: «anda 3 pasos»
```

```python pestaña
toby.sentarse()       # a Toby: «siéntate»
bip.andar(3)          # a Bip: «anda 3 pasos»
```

Lo que va entre paréntesis son los detalles del mensaje, como los parámetros de una función: «anda **3** pasos».

## Objetos que hablan entre sí

Un objeto también puede enviar mensajes a otro objeto. En este programa, la cuidadora Ana le da de comer a su mascota. Ana no cambia el hambre de la mascota: le envía el mensaje «come».

```java pestaña
class Mascota {
    String nombre;
    int hambre = 5;

    Mascota(String nombre) {
        this.nombre = nombre;
    }

    void comer() {
        hambre = hambre - 3;
        IO.println(nombre + " come. Hambre: " + hambre);
    }
}

class Cuidadora {
    String nombre;

    Cuidadora(String nombre) {
        this.nombre = nombre;
    }

    void darDeComer(Mascota mascota) {
        IO.println(nombre + " le pone comida a " + mascota.nombre);
        mascota.comer();
    }
}

void main() {
    var ana = new Cuidadora("Ana");
    var toby = new Mascota("Toby");
    ana.darDeComer(toby);
}
```

```python pestaña
class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 5

    def comer(self):
        self.hambre = self.hambre - 3
        print(f"{self.nombre} come. Hambre: {self.hambre}")


class Cuidadora:
    def __init__(self, nombre):
        self.nombre = nombre

    def dar_de_comer(self, mascota):
        print(f"{self.nombre} le pone comida a {mascota.nombre}")
        mascota.comer()


ana = Cuidadora("Ana")
toby = Mascota("Toby")
ana.dar_de_comer(toby)
```

```text
Ana le pone comida a Toby
Toby come. Hambre: 2
```

Sigue el camino de los mensajes:

```mermaid
flowchart LR
    P["🧒 <b>Programa</b>"] -->|"✉️ darDeComer(toby)"| A["🧸 <b>Ana</b><br/>la cuidadora"]
    A -->|"✉️ comer()"| T["🧸 <b>Toby</b><br/>la mascota"]
    T -->|"cambia"| H["🎒 <b>hambre</b><br/>de 5 a 2"]
    class P proceso
    class A accion
    class T accion
    class H dato
```

```nodos
P:
  titulo: El programa
  texto: Crea a Ana y a Toby y le envía a Ana el mensaje darDeComer.
A:
  titulo: Ana
  texto: Para cumplir el mensaje, pone la comida y le envía a Toby el mensaje comer. No toca el hambre de Toby.
T:
  titulo: Toby
  texto: Recibe el mensaje comer y decide cómo cumplirlo. Es él quien cambia su hambre.
H:
  titulo: El hambre de Toby
  texto: Un dato de Toby. Solo cambia porque Toby ha comido.
```

Ana no sabe cuánto baja el hambre de Toby. Eso lo sabe Toby. Si mañana decides que comer baja el hambre en 4, solo cambias a la mascota. Ana sigue diciendo «come».

## El texto con `f"…"` de Python

En Python ha aparecido una forma nueva de escribir textos: `f"{self.nombre} come"`. La `f` delante permite meter variables entre llaves `{ }` dentro del texto, sin `+` ni `str()`. Es muy cómoda y la usarás a menudo.

## Para recordar

- Un objeto no cambia los datos de otro: le envía un mensaje ✉️.
- Un mensaje se escribe con un punto: `toby.sentarse()`.
- Lo que va entre paréntesis son los detalles del mensaje.
- Quien recibe el mensaje decide cómo cumplirlo.
- En Python, `f"…{variable}…"` mete variables dentro de un texto.

## Para saber más

- The Java Tutorials, [What Is an Object?](https://docs.oracle.com/javase/tutorial/java/concepts/object.html) (en inglés).
- Documentación de Python, [Fancier Output Formatting](https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting) (en inglés).
