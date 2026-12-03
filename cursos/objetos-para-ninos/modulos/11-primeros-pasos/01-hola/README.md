# ¡Hola! Tu primer programa

## Lo que vas a aprender

- **1.1.1** Escribir y ejecutar un programa que muestra mensajes.

## Qué es un programa

Un programa es una lista de órdenes para el ordenador. El ordenador las hace una detrás de otra, de arriba abajo, sin saltarse ninguna.

El ordenador es muy obediente, pero no adivina nada. Si escribes una orden mal, no sabe qué querías decir y se queja.

Las órdenes se escriben en un idioma especial, un **lenguaje de programación**. En este curso usarás dos: **Java** y **Python**. Verás cada ejemplo en los dos, en pestañas. Elige el que más te guste o mira los dos.

```mermaid
flowchart LR
    T["✍️ <b>Tú</b><br/>escribes las órdenes"] -->|"guardas"| F["📄 <b>Fichero</b><br/>Main.java o main.py"]
    F -->|"lo ejecutas"| O["🖥️ <b>Ordenador</b><br/>hace las órdenes en orden"]
    O -->|"muestra"| P["💬 <b>Pantalla</b><br/>¡Hola, mundo!"]
    class T accion
    class F dato
    class O proceso
    class P servicio
```

```nodos
T:
  titulo: Tú
  texto: Escribes las órdenes en un editor de texto, en Java o en Python.
F:
  titulo: El fichero
  texto: Las órdenes se guardan en un fichero. En Java se suele llamar Main.java; en Python, main.py.
O:
  titulo: El ordenador
  texto: Lee el fichero y hace las órdenes una detrás de otra, de arriba abajo.
P:
  titulo: La pantalla
  texto: Lo que el programa muestra aparece aquí.
```

## Tu primer programa

Este programa le dice al ordenador que muestre un mensaje:

```java pestaña
void main() {
    IO.println("¡Hola, mundo!");
}
```

```python pestaña
print("¡Hola, mundo!")
```

Al ejecutarlo, en la pantalla aparece:

```text
¡Hola, mundo!
```

Fíjate en tres cosas:

- **La orden para mostrar** es `IO.println` en Java y `print` en Python. *Print* significa «imprimir» en inglés.
- **El texto va entre comillas** `"…"`. Así el ordenador sabe dónde empieza y dónde acaba.
- **En Java** las órdenes van dentro de `void main() { … }` y cada una acaba en punto y coma `;`. Python no necesita nada de eso.

## Varias órdenes seguidas

Si escribes varias órdenes, el ordenador las hace en orden:

```java pestaña
void main() {
    IO.println("Uno");
    IO.println("Dos");
    IO.println("¡Tres!");
}
```

```python pestaña
print("Uno")
print("Dos")
print("¡Tres!")
```

```text
Uno
Dos
¡Tres!
```

## Cómo se ejecuta

Para ejecutar los programas necesitas tener Java y Python instalados en tu ordenador. Pide ayuda a un adulto para instalarlos desde sus páginas oficiales. Luego, en la ventana de órdenes (el *terminal*), escribe:

```bash
java Main.java     # para el programa de Java
python main.py     # para el programa de Python
```

## Cuando el ordenador se queja

Equivocarse es normal. A todos los programadores les pasa cada día. Mira qué ocurre si escribes `printn` en lugar de `println`, o `prnt` en lugar de `print`:

```java pestaña
Main.java:2: error: cannot find symbol
    IO.printn("¡Hola!");
      ^
  symbol:   method printn(String)
  location: class IO
1 error
error: compilation failed
```

```python pestaña
Traceback (most recent call last):
  File "/p/main.py", line 1, in <module>
    prnt("¡Hola!")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

El mensaje está en inglés, pero te da pistas muy útiles:

- **La línea** donde está el fallo: `Main.java:2` o `line 1`.
- **Una flechita** `^` que señala la palabra que no entiende.
- **Qué pasa:** *cannot find symbol* significa «no encuentro esa palabra». Python incluso pregunta *Did you mean: 'print'?*: «¿querías decir `print`?».

Lee siempre el mensaje con calma. Casi siempre te dice dónde mirar.

## Para recordar

- Un programa es una lista de órdenes que el ordenador hace en orden.
- Para mostrar un mensaje: `IO.println("…")` en Java y `print("…")` en Python.
- El texto va entre comillas.
- En Java, las órdenes van dentro de `void main() { … }` y acaban en `;`.
- Si el ordenador se queja, lee el mensaje: te dice la línea y qué no entiende.

## Para saber más

- dev.java, [Getting Started with Java](https://dev.java/learn/first-steps/first-java-code/getting-started/) (en inglés, para leer con un adulto).
- Documentación de Python, [An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) (en inglés).
