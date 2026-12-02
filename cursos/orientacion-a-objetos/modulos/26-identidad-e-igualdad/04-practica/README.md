# Práctica: dinero con igualdad de valor

## Objetivos de aprendizaje

- **2.6.1** Redefinir igualdad y hash y comprobarlos con un conjunto.
- **2.6.2** Dar al objeto una representación útil.
- **2.6.3** Contar instancias con un miembro de clase.

## Qué vas a hacer

Una clase `Dinero` (céntimos y moneda) con igualdad de valor, hash coherente, representación textual y un contador de instancias creadas. Se comprueba que dos objetos de 5 € son distintos por identidad, iguales por valor y cuentan como uno en un conjunto.

## El código

[//]: # (practica:26-igualdad)

```java pestaña
import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

class Dinero {
    private static int creados = 0; // atributo de clase: uno para todas las instancias

    private final int centimos;
    private final String moneda;

    Dinero(int centimos, String moneda) {
        this.centimos = centimos;
        this.moneda = moneda;
        creados++;
    }

    static int creados() { // método de clase: no necesita instancia
        return creados;
    }

    @Override
    public boolean equals(Object otro) {
        if (this == otro) return true;
        if (!(otro instanceof Dinero d)) return false;
        return centimos == d.centimos && moneda.equals(d.moneda);
    }

    @Override
    public int hashCode() { // obligatorio si se redefine equals
        return Objects.hash(centimos, moneda);
    }

    @Override
    public String toString() {
        return "Dinero(" + centimos + ", " + moneda + ")";
    }
}

public class Main {
    public static void main(String[] args) {
        Dinero a = new Dinero(500, "EUR");
        Dinero b = new Dinero(500, "EUR");
        Dinero c = new Dinero(500, "USD");
        System.out.println("a == b: " + (a == b));
        System.out.println("a.equals(b): " + a.equals(b));
        System.out.println("a.equals(c): " + a.equals(c));
        Set<Dinero> distintos = new HashSet<>(Set.of(a, c));
        distintos.add(b);
        System.out.println("Distintos: " + distintos.size());
        System.out.println("Texto: " + a);
        System.out.println("Creados: " + Dinero.creados());
    }
}
```

```python pestaña
class Dinero:
    creados = 0  # atributo de clase: uno para todas las instancias

    def __init__(self, centimos: int, moneda: str) -> None:
        self._centimos = centimos
        self._moneda = moneda
        Dinero.creados += 1

    @classmethod
    def total_creados(cls) -> int:  # método de clase: recibe la clase, no una instancia
        return cls.creados

    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Dinero):
            return NotImplemented
        return (self._centimos, self._moneda) == (otro._centimos, otro._moneda)

    def __hash__(self) -> int:  # obligatorio si se redefine __eq__ y se quiere usar en conjuntos
        return hash((self._centimos, self._moneda))

    def __repr__(self) -> str:
        return f"Dinero({self._centimos}, {self._moneda})"


a = Dinero(500, "EUR")
b = Dinero(500, "EUR")
c = Dinero(500, "USD")
print("a is b:", a is b)
print("a == b:", a == b)
print("a == c:", a == c)
distintos = {a, c}
distintos.add(b)
print("Distintos:", len(distintos))
print("Texto:", a)
print("Creados:", Dinero.total_creados())
```

Salida:

```java pestaña
a == b: false
a.equals(b): true
a.equals(c): false
Distintos: 2
Texto: Dinero(500, EUR)
Creados: 3
```

```python pestaña
a is b: False
a == b: True
a == c: False
Distintos: 2
Texto: Dinero(500, EUR)
Creados: 3
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **Identidad y valor:** `a == b` es `false` en Java (identidad) y `a.equals(b)`, `true`. En Python, `a is b` es `False` y `a == b`, `True`.
2. **El conjunto tiene 2 elementos** aunque se añadieron tres objetos: `a` y `b` son iguales y tienen el mismo hash.
3. **Los booleanos se escriben distinto:** `true`/`false` en Java y `True`/`False` en Python. Por eso hay dos salidas.

## Ejercicios

1. Borra `hashCode` en Java y vuelve a ejecutar. ¿Cuántos elementos tiene el conjunto ahora? Repite en Python borrando `__hash__` y lee el error.
2. Añade el método de fábrica `euros(int)` de la lección y úsalo. ¿Sube el contador? Sí: el método de fábrica llama al constructor.
3. En Python, cambia `Dinero.creados += 1` por `self.creados += 1` y comprueba qué devuelve `total_creados()`.

### Preguntas de reflexión

- **¿Por qué `equals` y `hashCode` usan los mismos campos?** Para cumplir el contrato: si dos objetos son iguales, sus hash deben coincidir.
- **¿Qué pasaría si `Dinero` tuviera un método para cambiar los céntimos y lo usaras con un objeto que ya está en el conjunto?** El conjunto lo buscaría en el cubo de su hash antiguo y ya no lo encontraría.
