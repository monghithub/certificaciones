# Anotaciones y decoradores de clase

## Objetivos de aprendizaje

- **4.4.3** Usar anotaciones de Java y decoradores de clase de Python.

## Anotaciones de Java: metadatos

Una **anotación** de Java (`@Override`, `@Test`, `@Columna`) pega **información** a una clase, método o campo. Por sí sola **no hace nada**: alguien tiene que leerla.

```java
@Retention(RetentionPolicy.RUNTIME)     // se conserva al ejecutar
@Target(ElementType.FIELD)              // solo en campos
@interface Columna {
    String nombre();
}

class Cliente {
    @Columna(nombre = "nombre_completo")
    private final String nombre;
}
```

| Retención | Quién la lee | Ejemplo |
|---|---|---|
| `SOURCE` | El compilador, y se descarta | `@Override` |
| `CLASS` | Herramientas que procesan `.class` | Algunas de análisis |
| `RUNTIME` | El programa, por reflexión | `@Test` de JUnit, `@Columna` de la práctica |

Las lee un procesador de anotaciones al compilar o el propio programa por reflexión al ejecutar, como el exportador CSV de la práctica.

## Decoradores de clase de Python: código

Un **decorador de clase** es una función que **recibe la clase** recién creada y devuelve otra (normalmente la misma, modificada). A diferencia de la anotación, **ejecuta código** al definir la clase:

```python
def con_repr(cls):
    cls.__repr__ = lambda self: f"<{cls.__name__}>"
    return cls


@con_repr
class A:
    pass

# repr(A()) → '<A>'
```

`@dataclass` es el ejemplo más conocido: lee las anotaciones de tipo de los atributos y genera `__init__`, `__repr__` y `__eq__`.

## Comparación

| | Anotación de Java | Decorador de clase de Python |
|---|---|---|
| Qué es | Un metadato | Una función que se ejecuta |
| ¿Cambia la clase? | No, por sí sola | Sí, puede añadir o cambiar métodos |
| Quién actúa | Un procesador o código con reflexión | El propio decorador, al definir la clase |

Python también tiene **anotaciones**, pero son otra cosa: las de tipo (`precio: int`), que guarda en `__annotations__` y usan los verificadores y herramientas como `dataclass`.

## Puntos clave

- Una anotación de Java es un metadato; no hace nada hasta que alguien la lee.
- La retención decide quién la lee: el compilador, herramientas o el programa por reflexión (`RUNTIME`).
- Un decorador de clase de Python es una función que recibe la clase y puede modificarla.
- `@dataclass` es un decorador de clase que genera métodos a partir de las anotaciones de tipo.
- Las anotaciones de tipo de Python no son las anotaciones de Java.

## Referencias

- Oracle, [Annotations](https://docs.oracle.com/javase/tutorial/java/annotations/).
- Documentación de Python, glosario: [decorator](https://docs.python.org/3/glossary.html#term-decorator), y [`dataclasses`](https://docs.python.org/3/library/dataclasses.html).
