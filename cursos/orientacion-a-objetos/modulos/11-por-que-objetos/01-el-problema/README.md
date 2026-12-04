# El problema que resuelven los objetos

## Objetivos de aprendizaje

- **1.1.1** Explicar qué problema aparece al crecer un programa estructurado y cómo lo aborda la orientación a objetos.

## Un programa que crece

Imagina el programa de una casa con luces automáticas. La primera versión, en programación estructurada, guarda cada lámpara como un diccionario o un par de variables, y unas funciones las cambian:

```java pestaña
// Datos sueltos y funciones que los modifican
static boolean cocinaEncendida = false;
static boolean salonEncendida = false;

static void encenderCocina() { cocinaEncendida = true; }
static void encenderSalon()  { salonEncendida = true; }
```

```python pestaña
# Datos sueltos y funciones que los modifican
lamparas = {"cocina": False, "salón": False}

def encender(lugar):
    lamparas[lugar] = True
```

Funciona mientras el programa es pequeño. Al crecer aparecen tres problemas:

| Problema | Qué pasa | Ejemplo |
|---|---|---|
| **Datos sin dueño** | Cualquier función puede cambiar cualquier dato | Una función de informes pone `lamparas["cocina"] = "sí"` y rompe el resto |
| **Reglas dispersas** | La misma regla se repite en varios sitios | «No encender de día» aparece en tres funciones y una se queda sin actualizar |
| **Cambios en cadena** | Cambiar cómo se guardan los datos obliga a tocar todas las funciones | Añadir la intensidad de la luz cambia el diccionario y cada función que lo lee |

El fondo de los tres es el mismo: **los datos y el código que sabe tratarlos están separados**, así que nada impide usarlos mal ni dice dónde vive cada regla.

## La idea de la orientación a objetos

La programación orientada a objetos junta en una misma pieza, el **objeto**, los datos y las operaciones permitidas sobre ellos. El resto del programa ya no toca los datos: le **pide** al objeto lo que necesita.

```mermaid
flowchart LR
    subgraph E["📜 <b>Estructurada</b>"]
        D1["🗂️ <b>Datos</b><br/>a la vista de todos"]
        F1["⚙️ <b>Funciones</b><br/>cualquiera los cambia"]
    end
    subgraph O["📦 <b>Orientada a objetos</b>"]
        L["💡 <b>Objeto lámpara</b><br/>datos y operaciones juntos"]
    end
    F1 -->|"modifican"| D1
    P["🧑‍💻 <b>Resto del programa</b>"] -->|"pide encender"| L
    class D1 dato
    class F1 proceso
    class L dato
    class P accion
```

```nodos
E:
  concepto: programacion-estructurada
D1:
  titulo: Datos sueltos
  texto: Variables o diccionarios que cualquier función puede leer y modificar.
F1:
  titulo: Funciones
  texto: Cada una cambia los datos a su manera; las reglas quedan repartidas entre ellas.
O:
  concepto: programacion-orientada-a-objetos
L:
  concepto: objeto
  texto: La lámpara guarda si está encendida y ofrece encender y apagar. Nadie más cambia su estado.
P:
  titulo: Resto del programa
  texto: No conoce cómo guarda la lámpara su estado; solo le envía mensajes.
  seccion: 11-por-que-objetos/03-mensajes
```

Con objetos, cada problema de la tabla tiene una respuesta:

- **Datos con dueño:** solo la lámpara cambia su estado, a través de sus métodos.
- **Reglas en un sitio:** «no encender de día» vive en el método `encender` de la lámpara.
- **Cambios acotados:** si la lámpara añade la intensidad, el resto del programa sigue llamando a `encender()`.

## No es la única forma de programar

La orientación a objetos no sustituye a la programación estructurada: la contiene. Dentro de cada método sigue habiendo secuencias, condiciones y bucles. Y hay problemas donde no aporta: un script que transforma un fichero en otro, sin estado que conservar, se escribe mejor con funciones. El nivel Experto compara objetos y funciones con más detalle.

## Puntos clave

- En un programa estructurado grande, los datos y el código que los trata están separados.
- Eso provoca datos sin dueño, reglas dispersas y cambios en cadena.
- Un objeto reúne datos y operaciones; el resto del programa le pide cosas en lugar de tocar sus datos.
- Dentro de los métodos se sigue programando de forma estructurada.
- Para transformaciones sin estado, una función suele bastar.

## Referencias

- dev.java, [Object-Oriented Programming Concepts](https://dev.java/learn/language/oop/classes/).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html).
