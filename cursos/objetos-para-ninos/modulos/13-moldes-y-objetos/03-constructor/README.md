# El constructor: preparar cada objeto al nacer

## Lo que vas a aprender

- **1.3.3** Preparar cada objeto nuevo al crearlo (constructor).

## ¿Qué pasa si se te olvida algo?

En la lección anterior, después de fabricar a Misi había que ponerle el nombre y las vidas a mano. ¿Y si se te olvida?

```java pestaña
class Gato {
    String nombre;
    int vidas;
}

void main() {
    var misi = new Gato();
    IO.println(misi.nombre + " tiene " + misi.vidas + " vidas");
}
```

```python pestaña
class Gato:
    pass


misi = Gato()
print(misi.nombre)
```

Salida:

```java pestaña
null tiene 0 vidas
```

```python pestaña
Traceback (most recent call last):
  File "/p/main.py", line 6, in <module>
    print(misi.nombre)
          ^^^^^^^^^^^
AttributeError: 'Gato' object has no attribute 'nombre'
```

Java pone valores «vacíos»: `null` (ningún texto) y `0`. Python se queja: «el objeto Gato no tiene el atributo `nombre`». En los dos casos, el gato ha nacido a medias.

## El constructor

El **constructor** es un método especial que se ejecuta **solo**, en el momento de fabricar el objeto. Sirve para prepararlo, como la persona que pone nombre a un gatito recién llegado.

- **En Java** se llama igual que el molde y no lleva tipo delante: `Gato(...)`.
- **En Python** se llama `__init__`, con dos guiones bajos a cada lado. *Init* viene de «iniciar».

```java pestaña
class Gato {
    String nombre;
    int vidas;

    Gato(String nombre) {
        this.nombre = nombre;
        this.vidas = 7;
    }
}

void main() {
    var misi = new Gato("Misi");
    var nube = new Gato("Nube");
    IO.println(misi.nombre + " tiene " + misi.vidas + " vidas");
    IO.println(nube.nombre + " tiene " + nube.vidas + " vidas");
}
```

```python pestaña
class Gato:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.vidas = 7


misi = Gato("Misi")
nube = Gato("Nube")
print(f"{misi.nombre} tiene {misi.vidas} vidas")
print(f"{nube.nombre} tiene {nube.vidas} vidas")
```

```text
Misi tiene 7 vidas
Nube tiene 7 vidas
```

Ahora es imposible fabricar un gato sin nombre: `new Gato("Misi")` y `Gato("Misi")` **obligan** a dárselo.

## `this.nombre = nombre`: dos nombres iguales

Dentro del constructor hay dos cosas que se llaman `nombre`:

- `nombre` a secas es el **ingrediente** que llega: `"Misi"`.
- `this.nombre` (Java) o `self.nombre` (Python) es el **atributo** del gato: su caja en la mochila.

`this.nombre = nombre` significa «guarda en mi caja `nombre` el nombre que me han dado».

```mermaid
flowchart LR
    N["🧒 <b>new Gato(«Misi»)</b>"] -->|"llama"| C["🛠️ <b>Constructor</b><br/>prepara el gato"]
    C -->|"guarda"| A["🎒 <b>nombre: Misi</b><br/>vidas: 7"]
    C -->|"entrega"| G["🧸 <b>misi</b><br/>listo para jugar"]
    class N proceso
    class C accion
    class A dato
    class G servicio
```

```nodos
N:
  titulo: Fabricar el objeto
  texto: Con new en Java o con Gato("Misi") en Python. El nombre va entre paréntesis.
C:
  titulo: El constructor
  texto: Se ejecuta solo al fabricar el objeto. Recibe el nombre y prepara los atributos.
A:
  titulo: Los atributos preparados
  texto: El nombre que llegó y las 7 vidas con las que nace cada gato.
G:
  titulo: El objeto listo
  texto: Cuando el constructor termina, el gato está completo y se guarda en la etiqueta misi.
```

## Para recordar

- Sin constructor, un objeto puede nacer a medias: Java pone `null` o `0` y Python no crea el atributo.
- El constructor se ejecuta solo al fabricar el objeto y lo prepara.
- En Java se llama como el molde; en Python, `__init__`.
- `this.nombre = nombre` guarda el ingrediente en el atributo del objeto.

## Para saber más

- dev.java, [Providing Constructors for your Classes](https://dev.java/learn/language/oop/classes-objects/defining-constructors/) (en inglés).
- Documentación de Python, [Class Objects](https://docs.python.org/3/tutorial/classes.html#class-objects) (en inglés).
