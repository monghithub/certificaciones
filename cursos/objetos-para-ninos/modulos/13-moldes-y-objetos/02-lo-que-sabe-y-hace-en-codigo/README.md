# Lo que sabe y lo que hace, en código

## Lo que vas a aprender

- **1.3.2** Escribir lo que sabe (atributos) y lo que hace (métodos) un objeto.

## Atributos: la mochila del objeto 🎒

Lo que sabe cada objeto se guarda en unas cajas que van **dentro** del objeto. Los programadores las llaman *atributos*. Son como variables, pero cada objeto tiene las suyas.

Para leer o cambiar un atributo se usa el punto: `misi.vidas` es «las vidas de Misi».

## Métodos: los botones del objeto 🎮

Lo que sabe hacer el objeto se escribe como funciones **dentro** del molde. Los programadores las llaman *métodos*. Un método puede usar y cambiar los atributos de su objeto.

```java pestaña
class Gato {
    String nombre;
    int vidas;

    void maullar() {
        IO.println(nombre + ": ¡miau!");
    }

    void caerse() {
        vidas = vidas - 1;
        IO.println(nombre + " se cae. Le quedan " + vidas + " vidas");
    }
}

void main() {
    var misi = new Gato();
    misi.nombre = "Misi";
    misi.vidas = 7;
    misi.maullar();
    misi.caerse();
}
```

```python pestaña
class Gato:
    def maullar(self) -> None:
        print(f"{self.nombre}: ¡miau!")

    def caerse(self) -> None:
        self.vidas = self.vidas - 1
        print(f"{self.nombre} se cae. Le quedan {self.vidas} vidas")


misi = Gato()
misi.nombre = "Misi"
misi.vidas = 7
misi.maullar()
misi.caerse()
```

```text
Misi: ¡miau!
Misi se cae. Le quedan 6 vidas
```

## ¿De quién son las vidas?

Dentro de `caerse`, ¿cómo sabe el método que tiene que quitar una vida a **Misi** y no a otro gato? Porque el mensaje se envió a Misi: `misi.caerse()`.

- **En Python** se ve claro: cada método recibe primero `self`, que significa «yo mismo». `self.vidas` son «mis vidas», las del gato que recibió el mensaje.
- **En Java** también existe esa palabra, `this` («este»), pero normalmente no hace falta escribirla: `vidas` ya significa «las vidas de este gato».

```mermaid
flowchart LR
    P["🧒 <b>Programa</b>"] -->|"✉️ misi.caerse()"| M["🧸 <b>Misi</b>"]
    M -->|"🎮 caerse usa self"| V["🎒 <b>vidas de Misi</b><br/>de 7 a 6"]
    class P proceso
    class M accion
    class V dato
```

```nodos
P:
  titulo: El programa
  texto: Envía el mensaje caerse al objeto misi.
M:
  titulo: Misi recibe el mensaje
  texto: Ejecuta su método caerse. Dentro, self (Python) o this (Java) es Misi.
V:
  titulo: Las vidas de Misi
  texto: El atributo que cambia. Las vidas de otros gatos no cambian.
```

## Pistas para quien lee: los tipos en Python

En el código de Python ha aparecido `-> None`. Es una **pista** para quien lee el código: dice que el método no devuelve nada. Si devolviera un texto, pondría `-> str`.

Python no necesita estas pistas para funcionar. Pero ayudan a entender el código, y los editores las usan para avisarte de errores. A partir de ahora las verás a menudo:

| Pista en Python | Significa | En Java |
|---|---|---|
| `nombre: str` | un texto | `String nombre` |
| `vidas: int` | un número entero | `int vidas` |
| `-> None` | no devuelve nada | `void` |

## Para recordar

- Los atributos 🎒 son las cajas que guarda cada objeto.
- Los métodos 🎮 son funciones dentro del molde que usan y cambian los atributos.
- `misi.vidas` lee un atributo; `misi.caerse()` envía un mensaje.
- `self` (Python) y `this` (Java) significan «yo mismo»: el objeto que recibió el mensaje.
- Las pistas de tipos de Python (`: str`, `-> None`) ayudan a leer el código.

## Para saber más

- dev.java, [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/) (en inglés).
- Documentación de Python, [Method Objects](https://docs.python.org/3/tutorial/classes.html#method-objects) (en inglés).
