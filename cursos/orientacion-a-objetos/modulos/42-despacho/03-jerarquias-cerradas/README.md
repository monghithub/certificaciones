# Jerarquías cerradas y coincidencia de patrones

## Objetivos de aprendizaje

- **4.2.3** Modelar jerarquías cerradas con `sealed` y coincidencia de patrones.

## Cerrar la jerarquía

Una interfaz normal admite cualquier implementación futura. A veces el conjunto de variantes es **cerrado y conocido**: las formas que maneja el programa, los estados de un pedido, el resultado de una operación (éxito o error). Java 17 permite declararlo:

```java
sealed interface Forma permits Rect, Circulo, Tri { }

record Rect(int ancho, int alto) implements Forma { }
record Circulo(int radio) implements Forma { }
record Tri(int base, int altura) implements Forma { }
```

Solo esas tres pueden implementar `Forma`. Las subclases permitidas deben ser `final` (los `record` lo son), `sealed` o `non-sealed`.

## Coincidencia de patrones

Con una jerarquía cerrada, un `switch` con **patrones** (Java 21) examina la forma, extrae sus datos y el compilador comprueba que no falta ningún caso:

```java pestaña
static String describir(Forma f) {
    return switch (f) {
        case Rect(int a, int h) when a == h -> "cuadrado de lado " + a;
        case Rect(int a, int h) -> "rectángulo " + a + "x" + h;
        case Circulo(int r) -> "círculo de radio " + r;
        case Tri(int b, int h) -> "triángulo " + b + "x" + h;
    };
}
```

```python pestaña
type Forma = Rect | Circulo | Tri    # unión cerrada

def describir(f: Forma) -> str:
    match f:
        case Rect(ancho=a, alto=h) if a == h:
            return f"cuadrado de lado {a}"
        case Rect(ancho=a, alto=h):
            return f"rectángulo {a}x{h}"
        case Circulo(radio=r):
            return f"círculo de radio {r}"
        case Tri(base=b, altura=h):
            return f"triángulo {b}x{h}"
```

Si se borra el caso de `Tri`, cada herramienta avisa (comprobado):

| Herramienta | Mensaje |
|---|---|
| Compilador de Java 25 | `error: the switch expression does not cover all possible input values` |
| `mypy` 2.4.1 | `error: Missing return statement  [return]` |

En Python, el intérprete no comprueba nada: `match` sin caso para un `Tri` simplemente no devolvería nada. La exhaustividad la comprueba el verificador de tipos gracias a la unión cerrada.

## Patrones frente a polimorfismo

| | Métodos polimórficos | Jerarquía cerrada + patrones |
|---|---|---|
| Añadir un tipo | Fácil: una clase nueva | Hay que revisar cada `switch`/`match` (el compilador o el verificador avisan) |
| Añadir una operación | Hay que tocar todas las clases | Fácil: una función nueva |
| Encaja con | Comportamiento que pertenece a cada objeto | Datos (`record`, `dataclass`) y operaciones externas |

Son complementarios: el estilo orientado a objetos clásico y el de datos algebraicos, más propio de la programación funcional.

## Puntos clave

- `sealed ... permits` (Java 17) cierra una jerarquía a las subclases enumeradas.
- El `switch` con patrones de Java 21 extrae datos de los `record` y admite guardas (`when`).
- Con jerarquías selladas, el compilador exige cubrir todos los casos.
- En Python, `match` (3.10+) sobre una unión cerrada; la exhaustividad la comprueba el verificador, no el intérprete.
- Patrones para añadir operaciones fácilmente; polimorfismo para añadir tipos fácilmente.

## Referencias

- OpenJDK, [JEP 409: Sealed Classes](https://openjdk.org/jeps/409), [JEP 440: Record Patterns](https://openjdk.org/jeps/440) y [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441).
- Documentación de Python, [match Statements](https://docs.python.org/3/tutorial/controlflow.html#match-statements) y PEP 636, [Structural Pattern Matching: Tutorial](https://peps.python.org/pep-0636/).
