# Java y Python, lado a lado

## Objetivos de aprendizaje

- **1.3.2** Comparar la sintaxis de clases de Java y Python.

## La misma clase en los dos lenguajes

```java pestaña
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
}
```

```python pestaña
class Tarea:
    def __init__(self, titulo: str) -> None:
        self.titulo = titulo
        self.hecha = False

    def completar(self) -> None:
        self.hecha = True

    def esta_hecha(self) -> bool:
        return self.hecha
```

## Tabla de equivalencias

| Concepto | Java | Python |
|---|---|---|
| Bloques | Llaves `{ }` | Sangría (4 espacios por convención) |
| Fin de sentencia | `;` obligatorio | Salto de línea |
| Declarar atributos | En la clase, con tipo: `private boolean hecha;` | Al asignar en `__init__`: `self.hecha = False` |
| Constructor | Método con el nombre de la clase | `__init__(self, ...)` |
| El propio objeto | `this`, implícito | `self`, primer parámetro explícito |
| Crear un objeto | `new Tarea("Comprar")` | `Tarea("Comprar")` |
| Tipos | Obligatorios y comprobados al compilar | Opcionales (anotaciones); los comprueban herramientas aparte |
| Visibilidad | `private`, `public`… impuestas por el compilador | Convención: `_nombre` indica uso interno |
| Valores booleanos | `true`, `false` | `True`, `False` |
| Sin objeto | `null` | `None` |
| Nombres de métodos | `camelCase`: `estaHecha` | `snake_case`: `esta_hecha` |
| Programa principal | Método `main` | El código a nivel de módulo, o `if __name__ == "__main__":` |

## Dos diferencias de fondo

**Tipos.** Java comprueba los tipos antes de ejecutar: `tarea.completar(3)` no compila. Python ejecuta y falla solo si llega a esa línea; las anotaciones (`titulo: str`) documentan y permiten comprobaciones con herramientas como `mypy`, pero el intérprete no las impone.

**Visibilidad.** En Java, `private` impide de verdad el acceso desde otra clase. En Python no existe esa barrera: el guion bajo inicial (`self._hecha`) es un acuerdo entre programadores. El nivel Básico explica cómo se protege el estado en cada lenguaje.

## Puntos clave

- Java usa llaves, punto y coma, tipos obligatorios y `this` implícito.
- Python usa sangría, tipos opcionales y `self` explícito.
- Java crea con `new`; Python llama a la clase.
- `private` en Java es una restricción del compilador; `_nombre` en Python es una convención.
- Java nombra los métodos en `camelCase`; Python, en `snake_case`.

## Referencias

- dev.java, [Creating Classes](https://dev.java/learn/language/oop/classes-objects/creating-classes/).
- Documentación de Python, [Classes](https://docs.python.org/3/tutorial/classes.html).
- PEP 8, [Naming Conventions](https://peps.python.org/pep-0008/#naming-conventions).
- PEP 484, [Type Hints](https://peps.python.org/pep-0484/).
