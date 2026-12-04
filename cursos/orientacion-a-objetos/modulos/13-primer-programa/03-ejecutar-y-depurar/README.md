# Ejecutar y depurar

## Objetivos de aprendizaje

- **1.3.3** Ejecutar un programa y depurar el estado de sus objetos.

## Ejecutar

| | Java 25 | Python 3.15 |
|---|---|---|
| Un solo fichero | `java Main.java` (lo compila en memoria y lo ejecuta) | `python main.py` |
| Compilar aparte | `javac Main.java` y después `java Main` | No hace falta |
| Con información para depurar | `javac -g Main.java` | Siempre la tiene |

Desde Java 11 se puede ejecutar directamente un fichero fuente (JEP 330), y desde Java 22, un programa de varios ficheros fuente (JEP 458). Para proyectos grandes se usan herramientas de construcción como Maven o Gradle, fuera del alcance de este nivel.

## Ver el estado: imprimir

Lo más rápido es que cada objeto sepa describirse, como el método `describir()` de las prácticas, e imprimirlo. En el nivel Básico verás la forma estándar: `toString()` en Java y `__repr__`/`__str__` en Python.

## Ver el estado: el depurador

Cuando no sabes en qué paso cambia un objeto, un **depurador** detiene el programa en un **punto de ruptura** (*breakpoint*) y deja inspeccionar las variables y avanzar línea a línea. Los IDE (IntelliJ IDEA, VS Code, PyCharm) lo hacen con botones; aquí se muestran los depuradores de línea de órdenes que traen los lenguajes, sobre la práctica de este módulo.

```python pestaña
# python -m pdb main.py
(Pdb) b 37                 # punto de ruptura en la línea 37: compra.completar()
Breakpoint 1 at /p/main.py:37
(Pdb) c                    # continuar hasta el punto de ruptura
> /p/main.py(37)<module>()
-> compra.completar()
(Pdb) p compra.hecha       # imprimir una expresión
False
(Pdb) n                    # ejecutar la línea y parar en la siguiente
> /p/main.py(38)<module>()
-> casa.mostrar()
(Pdb) p compra.hecha
True
(Pdb) p casa.pendientes()
2
```

```java pestaña
// javac -g Main.java && jdb Main
> stop at Main:64
Deferring breakpoint Main:64.
> run
Breakpoint hit: "thread=main", Main.main(), line=64 bci=31
64            compra.completar();
main[1] print compra.estaHecha()
 compra.estaHecha() = false
main[1] next
Step completed: "thread=main", Main.main(), line=65 bci=35
65            casa.mostrar();
main[1] print compra.estaHecha()
 compra.estaHecha() = true
main[1] dump compra
 compra = {
    titulo: "Hacer la compra"
    hecha: true
}
```

Son sesiones reales con las imágenes del curso; se han quitado algunas líneas de arranque. En Python también se puede parar desde el código con `breakpoint()`, sin arrancar `pdb` aparte.

| Acción | `pdb` | `jdb` |
|---|---|---|
| Punto de ruptura | `b 37` | `stop at Main:64` |
| Arrancar o continuar | `c` | `run`, después `cont` |
| Siguiente línea sin entrar en llamadas | `n` | `next` |
| Entrar en la llamada | `s` | `step` |
| Ver una expresión | `p expresión` | `print expresión` |
| Ver todos los atributos de un objeto | `p vars(objeto)` | `dump objeto` |
| Salir | `q` | `quit` |

## Leer un error

Cuando el programa falla, la traza dice **qué** pasó y **dónde**. Léela de abajo arriba en Python (la última línea es el error) y de arriba abajo en Java (la primera línea es el error; las `at` indican la cadena de llamadas). El nombre del método y el número de línea suelen bastar para encontrar el objeto con el estado equivocado.

## Puntos clave

- Java 25 ejecuta un fichero fuente con `java Main.java`; Python, con `python main.py`.
- Imprimir una descripción del objeto es la forma más rápida de ver su estado.
- Un depurador para en un punto de ruptura y deja inspeccionar y avanzar paso a paso.
- `pdb` (Python) y `jdb` (Java) vienen con los lenguajes; los IDE ofrecen lo mismo con botones.
- En Java, compila con `javac -g` para depurar con nombres de variables.

## Referencias

- Documentación de Python, [`pdb`](https://docs.python.org/3/library/pdb.html) y [`breakpoint()`](https://docs.python.org/3/builtins/functions.html#breakpoint).
- Oracle, [`jdb`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/jdb.html) y [`java`](https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html) (Java 25).
- OpenJDK, [JEP 330](https://openjdk.org/jeps/330) y [JEP 458](https://openjdk.org/jeps/458).
