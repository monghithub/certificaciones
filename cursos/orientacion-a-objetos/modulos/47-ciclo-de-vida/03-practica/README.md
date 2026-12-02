# Práctica: conexiones con limpieza y ciclos

## Objetivos de aprendizaje

- **4.7.1** Ver la liberación inmediata de CPython y el recolector de ciclos.
- **4.7.2** Usar `Cleaner`, `weakref.finalize` y referencias débiles.

## Qué vas a hacer

Una `Conexion` que se cierra con `close()` y tiene una limpieza de respaldo. En Python, además, un ciclo de dos nodos que solo se libera al llamar a `gc.collect()`.

Para que la salida sea siempre la misma, la práctica solo muestra lo **determinista**: en Java, la limpieza explícita (el momento en que actuaría el recolector no está garantizado); en Python, se desactiva el recolector automático de ciclos y se llama a mano.

## El código

[//]: # (practica:47-ciclo-de-vida)

```java pestaña
import java.lang.ref.Cleaner;
import java.lang.ref.WeakReference;

// Recurso con limpieza de respaldo: close() libera ya; el Cleaner solo actúa si alguien olvida cerrar
class Conexion implements AutoCloseable {
    private static final Cleaner LIMPIADOR = Cleaner.create();

    // El estado a limpiar va en un objeto aparte que NO referencia a la Conexion
    private record Estado(String nombre) implements Runnable {
        public void run() {
            System.out.println("liberada " + nombre);
        }
    }

    private final Cleaner.Cleanable limpieza;

    Conexion(String nombre) {
        System.out.println("abierta " + nombre);
        this.limpieza = LIMPIADOR.register(this, new Estado(nombre));
    }

    @Override
    public void close() {
        limpieza.clean(); // ejecuta la acción una sola vez y la da de baja
    }
}

public class Main {
    public static void main(String[] args) {
        try (Conexion c = new Conexion("bd-1")) {
            System.out.println("usando bd-1");
        }
        Conexion c2 = new Conexion("bd-2");
        c2.close();
        c2.close(); // la segunda llamada no hace nada

        // Referencia débil: no impide que el recolector libere el objeto
        StringBuilder fuerte = new StringBuilder("datos");
        WeakReference<StringBuilder> debil = new WeakReference<>(fuerte);
        System.out.println("Con referencia fuerte: " + debil.get());
        // Sin la referencia fuerte, el recolector PUEDE liberarlo; cuándo, no está garantizado
    }
}
```

```python pestaña
import gc
import weakref

gc.disable()  # para que el ejemplo sea determinista: solo recogemos ciclos cuando lo pedimos


class Conexion:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        print("abierta", nombre)
        # Limpieza de respaldo: se ejecuta al liberarse el objeto, o antes si se llama a close()
        self._finalizador = weakref.finalize(self, print, "liberada", nombre)

    def close(self) -> None:
        self._finalizador()  # ejecuta la acción una sola vez

    def __enter__(self) -> "Conexion":
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


with Conexion("bd-1"):
    print("usando bd-1")

c2 = Conexion("bd-2")
del c2  # CPython cuenta referencias: al llegar a cero, se libera al momento
print("tras del c2")


class Nodo:
    def __init__(self, nombre: str) -> None:
        self.otro: "Nodo | None" = None
        weakref.finalize(self, print, "liberado nodo", nombre)


a, b = Nodo("a"), Nodo("b")
a.otro, b.otro = b, a  # ciclo: el contador de referencias nunca llega a cero
del a, b
print("tras del a, b (el ciclo sigue en memoria)")
gc.collect()  # el recolector de ciclos sí los libera
print("tras gc.collect()")
```

Salida:

```java pestaña
abierta bd-1
usando bd-1
liberada bd-1
abierta bd-2
liberada bd-2
Con referencia fuerte: datos
```

```python pestaña
abierta bd-1
usando bd-1
liberada bd-1
abierta bd-2
liberada bd-2
tras del c2
tras del a, b (el ciclo sigue en memoria)
liberado nodo a
liberado nodo b
tras gc.collect()
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **«liberada bd-2» una sola vez** aunque se llame dos veces a `close()`.
2. **En Python, `del c2` libera al momento:** «liberada bd-2» sale antes de «tras del c2». Es el conteo de referencias de CPython.
3. **El ciclo sobrevive al `del`** y solo se libera con `gc.collect()`.

## Ejercicios

1. En Java, quita `c2.close()` y añade `c2 = null; System.gc();`. Ejecuta varias veces: ¿sale siempre «liberada bd-2»? No está garantizado.
2. En Python, quita `gc.disable()`. El ciclo sigue liberándose con `gc.collect()`, pero el recolector automático podría adelantarse en un programa más grande.
3. Crea una caché con `weakref.WeakValueDictionary` y comprueba que la entrada desaparece al borrar el objeto.

### Preguntas de reflexión

- **¿Por qué `Estado` es una clase aparte y no la propia `Conexion`?** Si la acción referenciara a la conexión, esta nunca sería inalcanzable y la limpieza de respaldo no actuaría.
- **¿Puedes confiar en que CPython libere al momento?** En CPython sí, pero no en otras implementaciones de Python: cierra explícitamente.
