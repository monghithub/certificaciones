# Juntar datos y acciones

## Lo que vas a aprender

- **1.2.1** Explicar por qué conviene juntar los datos y las acciones en un objeto.

## Un juego de mascotas con cajas sueltas

Imagina que programas un juego con dos mascotas, Luna y Coco. Cada una tiene un nombre y un nivel de hambre. Con lo que ya sabes, usarías variables sueltas:

```java pestaña
void main() {
    String nombre1 = "Luna";
    int hambre1 = 5;
    String nombre2 = "Coco";
    int hambre2 = 5;

    hambre1 = hambre1 - 3;    // Luna come
    hambre2 = -40;            // ¡ups! Nadie lo impide
    IO.println(nombre2 + ": hambre " + hambre2);
}
```

```python pestaña
nombre1 = "Luna"
hambre1 = 5
nombre2 = "Coco"
hambre2 = 5

hambre1 = hambre1 - 3    # Luna come
hambre2 = -40            # ¡ups! Nadie lo impide
print(nombre2 + ": hambre " + str(hambre2))
```

```text
Coco: hambre -40
```

Funciona, pero tiene problemas:

- **Cualquier línea puede cambiar cualquier caja.** Nadie impide poner un hambre de -40, que no tiene sentido.
- **Las reglas están repartidas.** «El hambre no baja de 0» habría que recordarlo en cada sitio donde una mascota come.
- **Con muchas mascotas es un lío.** ¿Y si tienes 20? `nombre1`, `hambre1`, `nombre2`, `hambre2`…

## La idea: un juguete con sus botones

Piensa en un juguete electrónico. Tiene sus pilas, sus luces y su memoria **dentro**. Por fuera tiene **botones**. Tú no abres el juguete para tocar los cables: pulsas un botón y el juguete hace lo que sabe hacer.

Un **objeto** es igual: junta en una sola pieza **sus datos** (lo que sabe) y **sus acciones** (lo que sabe hacer). El resto del programa no toca sus datos: le **pide** cosas.

```java pestaña
luna.comer();      // le pides a Luna que coma
coco.jugar();      // le pides a Coco que juegue
```

```python pestaña
luna.comer()       # le pides a Luna que coma
coco.jugar()       # le pides a Coco que juegue
```

Ya no cambias `hambre1` a mano. Le dices a Luna «come». Es **Luna** quien sabe cuánto baja su hambre y que no puede bajar de 0. Cómo se escribe una mascota así lo verás en el módulo siguiente.

```mermaid
flowchart LR
    subgraph S["🗃️ <b>Cajas sueltas</b>"]
        V["🏷️ <b>nombre1, hambre1…</b><br/>cualquiera las cambia"]
    end
    subgraph O["🧸 <b>Objeto Luna</b>"]
        D["🎒 <b>Lo que sabe</b><br/>nombre, hambre"]
        A["🎮 <b>Lo que hace</b><br/>comer, jugar"]
    end
    P["🧒 <b>Resto del programa</b>"] -->|"cambia a mano"| V
    P -->|"✉️ pide «come»"| A
    A -->|"cambia"| D
    class V aviso
    class D dato
    class A accion
    class P proceso
```

```nodos
S:
  titulo: Cajas sueltas
  texto: Variables separadas para cada dato de cada mascota. Cualquier línea del programa puede cambiarlas.
V:
  titulo: Variables sueltas
  texto: Nada impide guardar un hambre de -40. Las reglas hay que recordarlas en cada sitio.
O:
  titulo: El objeto Luna
  texto: Una sola pieza con sus datos y sus acciones juntos.
D:
  titulo: Lo que sabe
  texto: Los datos del objeto. Solo cambian a través de sus acciones.
A:
  titulo: Lo que hace
  texto: Las acciones del objeto. Conocen las reglas, como que el hambre no baja de 0.
P:
  titulo: Resto del programa
  texto: Con objetos, no toca los datos. Le pide al objeto lo que necesita.
```

## A diferencia de un juguete…

Un juguete de verdad no se puede abrir con facilidad. En los programas, a veces sí se puede tocar lo de dentro. En el nivel Básico aprenderás a cerrar el objeto con llave 🔒 para que nadie lo haga.

## No todo tiene que ser un objeto

Para un programa muy pequeño, como el del cohete, no hacen falta objetos. Son útiles cuando hay muchas cosas que **cambian con el tiempo** y tienen sus propias reglas: mascotas, personajes de un juego, robots…

## Los símbolos del curso

En los dibujos de este curso verás siempre estos símbolos. Si alguna vez no te acuerdas, vuelve aquí o mira el glosario.

| Símbolo | Qué significa | Cómo lo llaman los programadores |
|---|---|---|
| 🍪 | Molde para hacer objetos | Clase |
| 🧸 | Un objeto hecho con el molde | Objeto o instancia |
| 🎒 | Lo que el objeto sabe o guarda | Atributo o estado |
| 🎮 | Lo que el objeto sabe hacer | Método |
| 🏷️ | Etiqueta con nombre que apunta a un objeto | Variable o referencia |
| ✉️ | Pedirle algo a un objeto | Mensaje o llamada a un método |
| 🔒 / 🔓 | Secreto / a la vista de todos | Privado / público |
| 👪 | «Es de la familia de» | Herencia |
| 📜 | Lista de promesas | Interfaz |
| 🤝 / 🧱 | «Conoce a» / «está hecho de» | Asociación / composición |

Algunos los usarás ya en este nivel; otros, en el nivel Básico.

## Para recordar

- Con variables sueltas, cualquier línea puede cambiar cualquier dato y las reglas se reparten.
- Un objeto junta sus datos (lo que sabe) y sus acciones (lo que hace).
- El resto del programa no toca los datos del objeto: le pide cosas.
- Los objetos son útiles cuando hay muchas cosas que cambian y tienen sus reglas.

## Para saber más

- dev.java, [Objects, Classes, Interfaces, Packages, and Inheritance](https://dev.java/learn/language/oop/classes/) (en inglés).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html) (en inglés).
