# Práctica: una lista de tareas

## Objetivos de aprendizaje

- **1.3.1** Llevar a código el modelo de la lista de tareas.
- **1.3.2** Escribir el mismo programa en Java y en Python.
- **1.3.3** Ejecutarlo e inspeccionar sus objetos con el depurador.

## Qué vas a hacer

El programa completo del módulo: una `ListaDeTareas` que crea y guarda objetos `Tarea`, cuenta las pendientes y se muestra.

## El código

[//]: # (practica:13-tareas)

```java pestaña
import java.util.ArrayList;
import java.util.List;

class Tarea {
    private final String titulo;
    private boolean hecha = false;

    Tarea(String titulo) {
        this.titulo = titulo;
    }

    void completar() {
        hecha = true;
    }

    boolean estaHecha() {
        return hecha;
    }

    String describir() {
        return (hecha ? "[x] " : "[ ] ") + titulo;
    }
}

class ListaDeTareas {
    private final String nombre;
    private final List<Tarea> tareas = new ArrayList<>();

    ListaDeTareas(String nombre) {
        this.nombre = nombre;
    }

    Tarea anadir(String titulo) {
        Tarea tarea = new Tarea(titulo);
        tareas.add(tarea);
        return tarea;
    }

    int pendientes() {
        int n = 0;
        for (Tarea t : tareas) {
            if (!t.estaHecha()) {
                n++;
            }
        }
        return n;
    }

    void mostrar() {
        System.out.println(nombre + " (" + pendientes() + " pendientes)");
        for (Tarea t : tareas) {
            System.out.println("  " + t.describir());
        }
    }
}

public class Main {
    public static void main(String[] args) {
        ListaDeTareas casa = new ListaDeTareas("Casa");
        Tarea compra = casa.anadir("Hacer la compra");
        casa.anadir("Regar las plantas");
        casa.anadir("Pagar la luz");

        compra.completar();
        casa.mostrar();
    }
}
```

```python pestaña
class Tarea:
    def __init__(self, titulo: str) -> None:
        self.titulo = titulo
        self.hecha = False

    def completar(self) -> None:
        self.hecha = True

    def describir(self) -> str:
        return ("[x] " if self.hecha else "[ ] ") + self.titulo


class ListaDeTareas:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.tareas: list[Tarea] = []

    def anadir(self, titulo: str) -> Tarea:
        tarea = Tarea(titulo)
        self.tareas.append(tarea)
        return tarea

    def pendientes(self) -> int:
        return sum(1 for t in self.tareas if not t.hecha)

    def mostrar(self) -> None:
        print(f"{self.nombre} ({self.pendientes()} pendientes)")
        for t in self.tareas:
            print("  " + t.describir())


casa = ListaDeTareas("Casa")
compra = casa.anadir("Hacer la compra")
casa.anadir("Regar las plantas")
casa.anadir("Pagar la luz")

compra.completar()
casa.mostrar()
```

Salida (la misma en los dos lenguajes):

```text
Casa (2 pendientes)
  [x] Hacer la compra
  [ ] Regar las plantas
  [ ] Pagar la luz
```

[//]: # (/practica)

## Ejecutarlo y depurarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py

# depurar (-it para poder escribir órdenes)
docker run --rm -it -v "$PWD:/p" -w /p python:3.15.2-slim python -m pdb main.py
docker run --rm -it -v "$PWD:/p" -w /tmp eclipse-temurin:25.0.5.1_2-jdk \
  sh -c 'cp /p/Main.java . && javac -g Main.java && jdb Main'
```

Repite la sesión de la lección anterior: para en `compra.completar()` y comprueba el estado de la tarea antes y después.

## Qué observar

1. **`anadir` devuelve la tarea creada.** Así el programa principal puede guardar una referencia (`compra`) y completarla después. La tarea de la variable y la de la lista son el mismo objeto.
2. **`pendientes` es de la lista**, porque es la que conoce todas las tareas. Java recorre con `for`; Python usa una expresión generadora con `sum`. Las dos formas son idiomáticas en su lenguaje.
3. **Colecciones:** Java guarda las tareas en un `List<Tarea>` (`ArrayList`); Python, en una `list[Tarea]`. Las colecciones también son objetos con sus propios métodos (`add`, `append`).

## Ejercicios

1. Añade a `ListaDeTareas` un método que borre las tareas hechas. Comprueba que `pendientes()` no cambia y que la lista se acorta.
2. Añade una fecha límite opcional a `Tarea` (un texto basta por ahora) y muéstrala en `describir()`. En Java usa un segundo constructor; en Python, un valor por defecto.
3. Con el depurador, para dentro de `pendientes()` y avanza paso a paso viendo cómo cambia el contador.

### Preguntas de reflexión

- **¿Por qué no hay un método `completar(titulo)` en la lista?** Podría haberlo, pero entonces la lista buscaría por texto y fallaría con títulos repetidos. Trabajar con la referencia a la tarea evita la ambigüedad.
- **¿Qué clase cambiarías para mostrar las tareas en HTML?** La forma de mostrar es una responsabilidad distinta; en el nivel Medio verás por qué conviene separarla.
