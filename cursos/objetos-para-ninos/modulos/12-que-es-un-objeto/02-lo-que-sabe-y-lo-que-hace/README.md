# Lo que sabe, lo que hace y quién es

## Lo que vas a aprender

- **1.2.2** Describir un objeto por lo que sabe, lo que hace y quién es.

## Tres preguntas para describir un objeto

Para describir cualquier objeto, de un programa o de la vida real, hazte tres preguntas.

| Pregunta | Ejemplo: un robot de juguete | Palabra de programador |
|---|---|---|
| 🎒 ¿Qué **sabe**? | Su nombre, su batería, dónde está | *Estado* |
| 🎮 ¿Qué **hace**? | Andar, girar, encender la luz | *Comportamiento* |
| 🧸 ¿**Quién** es? | Es *este* robot y no otro | *Identidad* |

## Lo que sabe: el estado 🎒

Lo que el objeto sabe es como lo que lleva en su mochila: su nombre, cuánta batería le queda, en qué casilla está. Los programadores lo llaman *estado*.

El estado **cambia con el tiempo**. Al empezar, el robot tiene la batería al 100 %. Después de andar un rato, al 80 %. Sigue siendo el mismo robot, pero su estado ha cambiado.

## Lo que hace: el comportamiento 🎮

Lo que el objeto sabe hacer son sus botones: andar, girar, encender la luz. Los programadores lo llaman *comportamiento*.

Muchas acciones **cambian el estado**. Cuando el robot anda, cambia su posición y gasta batería. Otras solo lo consultan, como «dime cuánta batería te queda».

## Quién es: la identidad 🧸

Imagina dos ositos de peluche iguales: mismo color, mismo tamaño, mismo lazo. ¿Son el mismo osito? No. Si le cortas el lazo a uno, el otro sigue teniéndolo. Son **dos ositos**, aunque se parezcan.

Con los objetos pasa igual. Cada objeto es **él mismo**, aunque haya otro con el mismo estado. A esto se le llama *identidad*.

En Java, `==` entre dos objetos pregunta «¿es el mismo?». En Python se pregunta con `is`:

```java pestaña
class Peluche {
    String nombre;

    Peluche(String nombre) {
        this.nombre = nombre;
    }
}

void main() {
    var osito1 = new Peluche("Osito");
    var osito2 = new Peluche("Osito");
    IO.println(osito1 == osito2);
    IO.println(osito1 == osito1);
}
```

```python pestaña
class Peluche:
    def __init__(self, nombre):
        self.nombre = nombre


osito1 = Peluche("Osito")
osito2 = Peluche("Osito")
print(osito1 is osito2)
print(osito1 is osito1)
```

Salida:

```java pestaña
false
true
```

```python pestaña
False
True
```

Los dos se llaman «Osito», pero `osito1` y `osito2` son dos objetos distintos. Cómo se escribe `class Peluche` lo verás en el módulo siguiente; ahora fíjate solo en el resultado.

```mermaid
flowchart LR
    subgraph R["🧸 <b>Robot Bip</b>"]
        E["🎒 <b>Lo que sabe</b><br/>nombre: Bip<br/>batería: 80"]
        C["🎮 <b>Lo que hace</b><br/>andar, girar<br/>decir su batería"]
    end
    C -->|"cambia"| E
    class E dato
    class C accion
```

```nodos
R:
  titulo: El robot Bip
  texto: Un objeto. Es este robot y no otro, aunque haya otro robot con el mismo nombre y la misma batería.
E:
  titulo: Su estado
  texto: Lo que el robot sabe en este momento. Cambia con el tiempo.
C:
  titulo: Su comportamiento
  texto: Lo que el robot sabe hacer. Algunas acciones cambian su estado, como andar, que gasta batería.
```

## Para recordar

- Un objeto se describe con tres preguntas: qué sabe, qué hace y quién es.
- Lo que sabe es su *estado* 🎒 y cambia con el tiempo.
- Lo que hace es su *comportamiento* 🎮; muchas acciones cambian el estado.
- Cada objeto tiene su *identidad*: dos objetos iguales siguen siendo dos.
- «¿Es el mismo objeto?» se pregunta con `==` en Java y con `is` en Python.

## Para saber más

- The Java Tutorials, [What Is an Object?](https://docs.oracle.com/javase/tutorial/java/concepts/object.html) (en inglés).
- Documentación de Python, [Objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types) (en inglés).
