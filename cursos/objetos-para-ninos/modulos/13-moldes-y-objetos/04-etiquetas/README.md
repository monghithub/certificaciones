# Etiquetas que apuntan a objetos

## Lo que vas a aprender

- **1.3.4** Entender las etiquetas que apuntan a un objeto y la etiqueta vacía (`null`, `None`).

## La caja no guarda el objeto: lo señala

Con los números, una variable es una caja que guarda el número. Con los objetos es un poco distinto: la variable es una **etiqueta** 🏷️ con una flecha que **señala** al objeto.

¿Qué pasa si pones dos etiquetas que señalan al mismo objeto?

```java pestaña
class Gato {
    String nombre;
    int vidas = 7;

    Gato(String nombre) {
        this.nombre = nombre;
    }
}

void main() {
    var misi = new Gato("Misi");
    var miGato = misi;          // otra etiqueta, el mismo gato
    miGato.vidas = 5;
    IO.println(misi.vidas);
}
```

```python pestaña
class Gato:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.vidas = 7


misi = Gato("Misi")
mi_gato = misi              # otra etiqueta, el mismo gato
mi_gato.vidas = 5
print(misi.vidas)
```

```text
5
```

¡Las vidas de `misi` han cambiado! Es porque `miGato = misi` **no fabrica otro gato**. Solo pega una segunda etiqueta en el mismo gato. Es como tener un mote: «Misi» y «mi gato» son dos nombres para la misma gata.

```mermaid
flowchart LR
    E1["🏷️ <b>misi</b>"] -->|"señala"| G["🧸 <b>Gato</b><br/>nombre: Misi<br/>vidas: 5"]
    E2["🏷️ <b>miGato</b>"] -->|"señala"| G
    class E1,E2 proceso
    class G dato
```

```nodos
E1:
  titulo: La etiqueta misi
  texto: Apunta al gato que se fabricó con new Gato("Misi").
E2:
  titulo: La etiqueta miGato
  texto: Se creó con miGato = misi. No fabricó nada nuevo; apunta al mismo gato.
G:
  titulo: Un solo gato
  texto: Solo hay un objeto. Lo que cambies por una etiqueta lo verás por la otra. Los programadores llaman alias a una segunda etiqueta.
```

Si quieres **dos gatos**, tienes que fabricar dos: `new Gato(...)` o `Gato(...)` dos veces.

## La etiqueta vacía

A veces una etiqueta todavía no señala a nada. Por ejemplo, el ganador de una carrera que aún no ha terminado. Para eso hay una palabra especial:

- **En Java:** `null`, que significa «nada».
- **En Python:** `None`, que significa «ninguno».

```java pestaña
class Gato {
    String nombre;

    Gato(String nombre) {
        this.nombre = nombre;
    }
}

void main() {
    Gato ganador = null;
    if (ganador == null) {
        IO.println("Todavía no hay ganador");
    }
    ganador = new Gato("Nube");
    IO.println("¡Gana " + ganador.nombre + "!");
}
```

```python pestaña
class Gato:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


ganador: Gato | None = None
if ganador is None:
    print("Todavía no hay ganador")
ganador = Gato("Nube")
print(f"¡Gana {ganador.nombre}!")
```

```text
Todavía no hay ganador
¡Gana Nube!
```

En Python, la pista `Gato | None` se lee «un Gato o ninguno».

## Cuidado: pedir algo a nadie

Si le pides algo a una etiqueta vacía, no hay nadie que conteste. El programa se para con un error. Esto pasa si escribes `ganador.nombre` cuando `ganador` todavía es `null` o `None`:

```text
Exception in thread "main" java.lang.NullPointerException: Cannot read field "nombre" because "<local1>" is null
    at Main.main(Main.java:11)
```

```text
Traceback (most recent call last):
  File "/p/main.py", line 7, in <module>
    print(f"¡Gana {ganador.nombre}!")
                   ^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'nombre'
```

El primero es el de Java y el segundo, el de Python. Los dos dicen lo mismo con otras palabras: «no puedo leer `nombre` de algo que es `null` (o `None`)». Java llama a la etiqueta `<local1>` porque no ha guardado su nombre. Es uno de los errores más famosos de la programación. Para evitarlo, pregunta antes: `if (ganador != null)` en Java o `if ganador is not None:` en Python.

## Para recordar

- Con objetos, la variable es una etiqueta 🏷️ que señala al objeto.
- `miGato = misi` no fabrica otro gato: pega otra etiqueta en el mismo.
- `null` (Java) y `None` (Python) son la etiqueta vacía.
- Pedir algo a una etiqueta vacía para el programa con un error.

## Para saber más

- dev.java, [Creating Objects](https://dev.java/learn/language/oop/classes-objects/creating-objects/) (en inglés).
- Documentación de Python, [The None Object](https://docs.python.org/3/builtins/constants.html#None) (en inglés).
