# Representación textual

## Objetivos de aprendizaje

- **2.6.2** Dar a los objetos una representación textual útil.

## El texto por defecto no ayuda

Sin redefinir nada, imprimir un objeto da algo como `Dinero@1b6d3586` en Java o `<__main__.Dinero object at 0x7f…>` en Python: la clase y un identificador interno. En un registro de errores o en el depurador, eso no dice qué valía el objeto.

## Cómo redefinirlo

```java pestaña
@Override
public String toString() {
    return "Dinero(" + centimos + ", " + moneda + ")";
}

// System.out.println(a) y "Texto: " + a llaman a toString()
```

```python pestaña
def __repr__(self) -> str:
    return f"Dinero({self._centimos}, {self._moneda})"

# print(a) usa __str__; si no existe, usa __repr__
```

| | Java | Python |
|---|---|---|
| Para programadores (registros, depurador) | `toString()` | `__repr__()` |
| Para usuarios finales | Normalmente otro método (`formatear()`) | `__str__()` |
| Si solo defines uno | — | Basta `__repr__`: `str()` y `print` lo usan si falta `__str__` |

La documentación de Python recomienda que `__repr__` parezca, si es posible, una expresión que vuelva a crear el objeto: `Dinero(500, EUR)` cumple casi (le faltan las comillas de la moneda). El depurador y las listas (`[Dinero(500, EUR)]`) usan `__repr__`.

## Qué incluir

- **Sí:** la clase y los campos que identifican el estado.
- **No:** contraseñas, tokens o datos personales. El texto de un objeto acaba en registros que lee mucha gente.
- **Sin efectos:** `toString` y `__repr__` no deben cambiar el objeto ni hacer trabajo lento; los llama el depurador cuando quiere.

Los `record` de Java y las `dataclass` de Python generan esta representación solos: `Punto[x=1, y=2]` y `A(x=1)`.

## Puntos clave

- El texto por defecto muestra la clase y un identificador interno, que no sirve para depurar.
- Java usa `toString()`; Python, `__repr__` (programadores) y `__str__` (usuarios).
- En Python basta con `__repr__`: `print` lo usa si falta `__str__`.
- Incluye la clase y los campos que identifican el estado; nunca datos sensibles.
- La representación no debe tener efectos ni ser lenta.

## Referencias

- Oracle, [`Object.toString`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) (Java 25).
- Documentación de Python, [`object.__repr__`](https://docs.python.org/3/reference/datamodel.html#object.__repr__) y [`object.__str__`](https://docs.python.org/3/reference/datamodel.html#object.__str__).
