# Estrategia y método plantilla

## Objetivos de aprendizaje

- **3.6.1** Aplicar los patrones estrategia y método plantilla.

## Qué es un patrón

Un **patrón de diseño** es una solución con nombre para un problema que se repite. El catálogo clásico es el libro de Gamma, Helm, Johnson y Vlissides (1994), con 23 patrones. El tema [Patrones de diseño](/c/informatica-basica/modulo/02-patrones-de-diseno/01-que-son) de «Informática Básica» los recorre por familias; aquí se trabajan los más usados con los dos lenguajes del curso.

Un patrón no es código para copiar, sino una idea para adaptar. Y no es obligatorio: si el problema no aparece, el patrón sobra.

## Estrategia

**Problema:** hay varias formas de hacer lo mismo (calcular un descuento, ordenar, exportar) y hay que elegir una al ejecutar sin llenar el código de `if`.

**Solución:** cada forma es una clase que cumple una interfaz común; quien la usa recibe la que toque.

```java pestaña
interface Descuento {
    int aplicar(int importe);
}

class Porcentaje implements Descuento {
    private final int porcentaje;
    Porcentaje(int porcentaje) { this.porcentaje = porcentaje; }
    public int aplicar(int importe) { return importe - importe * porcentaje / 100; }
}

caja.cobrar(10000, new Porcentaje(20));        // la estrategia se elige al llamar
```

```python pestaña
class Descuento(Protocol):
    def aplicar(self, importe: int) -> int: ...

class Porcentaje:
    def __init__(self, porcentaje: int) -> None:
        self._porcentaje = porcentaje
    def aplicar(self, importe: int) -> int:
        return importe - importe * self._porcentaje // 100

caja.cobrar(10000, Porcentaje(20))             # la estrategia se elige al llamar
```

En los dos lenguajes, si la estrategia no tiene estado, basta una **función**: una lambda (`importe -> importe`) en Java o cualquier función en Python. Es el mismo patrón con menos ceremonia.

## Método plantilla

**Problema:** varias clases siguen los mismos pasos y solo cambia uno.

**Solución:** una clase abstracta fija los pasos en un método (la plantilla) y deja el paso variable como método abstracto. Ya lo usaste en el nivel Básico: `CanalConRegistro.enviar` numera el envío y llama a `entregar`, que implementa cada canal.

| | Estrategia | Método plantilla |
|---|---|---|
| Mecanismo | Composición: se pasa un objeto | Herencia: se sobrescribe un paso |
| Cuándo se elige | Al ejecutar | Al escribir la subclase |
| Flexibilidad | Mayor: se cambia sin crear subclases | Menor, pero el esqueleto queda protegido |

Siguiendo el criterio del módulo de composición, la estrategia suele ser la opción por defecto.

## Puntos clave

- Un patrón de diseño es una solución con nombre para un problema recurrente; se adapta, no se copia.
- Estrategia: algoritmos intercambiables detrás de una interfaz, elegidos al ejecutar.
- Si la estrategia no tiene estado, una función o lambda basta.
- Método plantilla: una clase abstracta fija los pasos y las subclases rellenan el variable.
- Estrategia usa composición; plantilla, herencia.

## Referencias

- En «Informática Básica»: [Patrones de comportamiento](/c/informatica-basica/modulo/02-patrones-de-diseno/04-comportamiento).
- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/) y [Abstract Methods and Classes](https://dev.java/learn/language/oop/inheritance/abstract-classes/).
