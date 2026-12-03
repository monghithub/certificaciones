# Funciones: recetas con nombre

## Lo que vas a aprender

- **1.1.4** Agrupar órdenes en funciones.

## Una receta con nombre

Para hacer un bocadillo sigues siempre los mismos pasos: abrir el pan, poner el relleno y cerrar. En lugar de explicar los pasos cada vez, dices «hazme un bocadillo».

Una **función** es eso: unas órdenes agrupadas con un nombre. Cuando quieres hacerlas, solo dices el nombre.

```java pestaña
void saludar() {
    IO.println("¡Hola!");
    IO.println("¿Jugamos?");
}

void main() {
    saludar();
    saludar();
}
```

```python pestaña
def saludar():
    print("¡Hola!")
    print("¿Jugamos?")


saludar()
saludar()
```

```text
¡Hola!
¿Jugamos?
¡Hola!
¿Jugamos?
```

- En Java, la función se escribe con `void`, su nombre y paréntesis. Sus órdenes van entre llaves.
- En Python se escribe con `def`, el nombre, paréntesis y dos puntos. Sus órdenes van con sangría.
- Para usarla, escribes su nombre con paréntesis: `saludar()`. A esto se le llama **llamar** a la función.

`main` también es una función: la que Java ejecuta al empezar.

## Ingredientes: los parámetros

Un bocadillo puede ser de queso o de tomate. La receta es la misma; cambia un **ingrediente**. Las funciones también pueden recibir ingredientes, que se llaman *parámetros*:

```java pestaña
void saludar(String nombre) {
    IO.println("¡Hola, " + nombre + "!");
}

void main() {
    saludar("Lía");
    saludar("Teo");
}
```

```python pestaña
def saludar(nombre):
    print("¡Hola, " + nombre + "!")


saludar("Lía")
saludar("Teo")
```

```text
¡Hola, Lía!
¡Hola, Teo!
```

En Java, cada parámetro lleva su tipo: `String nombre`.

## Funciones que devuelven algo

Algunas funciones calculan algo y te lo **devuelven**, como una máquina que recibe monedas y te da un zumo. Para devolver se usa `return`:

```java pestaña
int doble(int numero) {
    return numero * 2;
}

void main() {
    int resultado = doble(7);
    IO.println(resultado);
}
```

```python pestaña
def doble(numero):
    return numero * 2


resultado = doble(7)
print(resultado)
```

```text
14
```

En Java, delante del nombre se pone el tipo de lo que devuelve (`int`). Si no devuelve nada, se pone `void`, que significa «vacío».

```mermaid
flowchart LR
    E["🔢 <b>Ingrediente</b><br/>7"] -->|"entra"| F["⚙️ <b>Función doble</b><br/>multiplica por 2"]
    F -->|"devuelve"| S["📦 <b>Resultado</b><br/>14"]
    class E dato
    class F proceso
    class S dato
```

```nodos
E:
  titulo: El parámetro
  texto: El dato que le das a la función al llamarla. Aquí, el número 7.
F:
  titulo: La función
  texto: Hace siempre lo mismo con lo que recibe. Aquí multiplica por 2.
S:
  titulo: Lo que devuelve
  texto: Con return, la función entrega el resultado a quien la llamó, que puede guardarlo en una variable.
```

## Por qué usar funciones

- **No repites:** escribes los pasos una vez y los usas muchas.
- **Pones nombre a las cosas:** `saludar()` se entiende mejor que dos `print` sueltos.
- **Arreglas en un solo sitio:** si cambias la función, cambia en todos los sitios donde la usas.

## Para recordar

- Una función agrupa órdenes con un nombre. Se usa escribiendo su nombre con paréntesis.
- Java: `void nombre() { … }`. Python: `def nombre():` con sangría.
- Los parámetros son los ingredientes que recibe.
- `return` devuelve un resultado. En Java, `void` significa que no devuelve nada.

## Para saber más

- dev.java, [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/) (en inglés).
- Documentación de Python, [Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) (en inglés).
