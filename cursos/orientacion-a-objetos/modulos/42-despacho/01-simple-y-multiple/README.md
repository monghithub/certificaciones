# Despacho simple y múltiple

## Objetivos de aprendizaje

- **4.2.1** Distinguir despacho simple y múltiple.

## Por quién se elige el método

En `forma.area()`, el método que se ejecuta depende de la clase real de **un** objeto, el receptor (`forma`). Eso es **despacho simple**, el de Java y Python. El **despacho múltiple** elegiría el método por la clase real de **varios** argumentos a la vez: `colisionar(asteroide, nave)` haría algo distinto que `colisionar(nave, nave)`.

| | Elige por | Lenguajes |
|---|---|---|
| Despacho simple | La clase real del receptor | Java, Python, C#, la mayoría |
| Despacho múltiple | La clase real de todos los argumentos | Common Lisp (CLOS), Julia |

## Lo que tienen Java y Python

- **Java** combina despacho dinámico por el receptor con **sobrecarga** resuelta al compilar por los tipos **declarados** de los argumentos. No es despacho múltiple: `f(Object o)` y `f(String s)` con `Object o = "hola"` llama a `f(Object)`, como viste en el nivel Básico.
- **Python** tiene `functools.singledispatch`, que elige por la clase real del **primer** argumento al ejecutar. Es despacho por un argumento que no es el receptor: útil para añadir operaciones a clases ajenas.

```python
# Rect y Circulo son las clases de la práctica del módulo: deben existir antes de registrar,
# porque register lee la anotación del parámetro al ejecutarse.
from functools import singledispatch

@singledispatch
def a_json(f: object) -> str:
    raise TypeError(f"forma no admitida: {type(f).__name__}")

@a_json.register
def _(f: Rect) -> str:
    return f'{{"rect":[{f.ancho},{f.alto}]}}'

@a_json.register
def _(f: Circulo) -> str:
    return f'{{"circulo":{f.radio}}}'
```

## Cómo simular el múltiple

Cuando el comportamiento depende de dos tipos, hay tres opciones habituales:

1. **Doble despacho** (lección siguiente): dos llamadas polimórficas seguidas.
2. **Coincidencia de patrones** sobre los dos valores (`switch` con patrones, `match`), en jerarquías cerradas.
3. **Tabla** de pares de tipos a funciones (`Map<Par, Funcion>`, `dict[tuple[type, type], Callable]`).

## Puntos clave

- Despacho simple: el método se elige por la clase real del receptor. Es el de Java y Python.
- Despacho múltiple: por la clase real de todos los argumentos; no lo tienen ni Java ni Python.
- La sobrecarga de Java elige por tipos declarados al compilar: no es despacho múltiple.
- `functools.singledispatch` elige por la clase real del primer argumento al ejecutar.
- El múltiple se simula con doble despacho, coincidencia de patrones o tablas de funciones.

## Referencias

- Documentación de Python, [`functools.singledispatch`](https://docs.python.org/3/library/functools.html#functools.singledispatch).
- Oracle, [Polymorphism](https://docs.oracle.com/javase/tutorial/java/IandI/polymorphism.html).
