# Práctica: formas, visitante y patrones

## Objetivos de aprendizaje

- **4.2.1** Añadir una operación por despacho del argumento (`singledispatch`).
- **4.2.2** Implementar un visitante con doble despacho.
- **4.2.3** Describir formas con `switch` de patrones y `match`.

## Qué vas a hacer

Una jerarquía cerrada de formas y dos operaciones externas: describirla (coincidencia de patrones) y exportarla a JSON (visitante en Java, `singledispatch` en Python).

## El código

[//]: # (practica:42-despacho)

```java pestaña
import java.util.List;

// Jerarquía cerrada: solo estas clases pueden implementar Forma
sealed interface Forma permits Rect, Circulo, Tri {
    <R> R aceptar(Visitante<R> v); // para el patrón visitante
}

record Rect(int ancho, int alto) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); } // 2.º despacho: elige visitar(Rect)
}

record Circulo(int radio) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}

record Tri(int base, int altura) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}

// Visitante: una operación nueva sin tocar las formas
interface Visitante<R> {
    R visitar(Rect r);
    R visitar(Circulo c);
    R visitar(Tri t);
}

class AJson implements Visitante<String> {
    public String visitar(Rect r) { return "{\"rect\":[" + r.ancho() + "," + r.alto() + "]}"; }
    public String visitar(Circulo c) { return "{\"circulo\":" + c.radio() + "}"; }
    public String visitar(Tri t) { return "{\"tri\":[" + t.base() + "," + t.altura() + "]}"; }
}

public class Main {
    // Alternativa moderna: switch con patrones; el compilador exige cubrir todas las formas selladas
    static String describir(Forma f) {
        return switch (f) {
            case Rect(int a, int h) when a == h -> "cuadrado de lado " + a;
            case Rect(int a, int h) -> "rectángulo " + a + "x" + h;
            case Circulo(int r) -> "círculo de radio " + r;
            case Tri(int b, int h) -> "triángulo " + b + "x" + h;
        };
    }

    public static void main(String[] args) {
        List<Forma> formas = List.of(new Rect(2, 3), new Rect(4, 4), new Circulo(5), new Tri(6, 2));
        AJson json = new AJson();
        for (Forma f : formas) {
            System.out.println(describir(f) + " -> " + f.aceptar(json));
        }
    }
}
```

```python pestaña
from dataclasses import dataclass
from functools import singledispatch


@dataclass(frozen=True)
class Rect:
    ancho: int
    alto: int


@dataclass(frozen=True)
class Circulo:
    radio: int


@dataclass(frozen=True)
class Tri:
    base: int
    altura: int


type Forma = Rect | Circulo | Tri  # unión cerrada: el verificador avisa si falta un caso


# Coincidencia de patrones estructurales (Python 3.10+)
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


# Despacho por tipo del argumento: una operación nueva sin tocar las clases (como el visitante)
@singledispatch
def a_json(f: object) -> str:
    raise TypeError(f"forma no admitida: {type(f).__name__}")


@a_json.register
def _(f: Rect) -> str:
    return f'{{"rect":[{f.ancho},{f.alto}]}}'


@a_json.register
def _(f: Circulo) -> str:
    return f'{{"circulo":{f.radio}}}'


@a_json.register
def _(f: Tri) -> str:
    return f'{{"tri":[{f.base},{f.altura}]}}'


formas: list[Forma] = [Rect(2, 3), Rect(4, 4), Circulo(5), Tri(6, 2)]
for forma in formas:
    print(f"{describir(forma)} -> {a_json(forma)}")
```

Salida (la misma en los dos lenguajes):

```text
rectángulo 2x3 -> {"rect":[2,3]}
cuadrado de lado 4 -> {"rect":[4,4]}
círculo de radio 5 -> {"circulo":5}
triángulo 6x2 -> {"tri":[6,2]}
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim sh -c "pip install -q mypy && mypy main.py"
```

## Qué observar

1. **La guarda `when`/`if`** distingue el cuadrado del rectángulo dentro del mismo tipo.
2. **Las formas no saben describirse ni exportarse:** las operaciones están fuera, y añadir una nueva no toca las formas.
3. **En Java, cada forma implementa `aceptar` con una línea idéntica:** es el precio del doble despacho.

## Ejercicios

1. Borra un caso del `switch` y del `match` y comprueba los avisos del compilador y de `mypy`.
2. Añade una operación `perimetro` como visitante en Java y como función con `match` en Python. ¿Qué ficheros tocas?
3. Añade una forma `Rombo`. ¿Cuántos sitios tienes que tocar ahora? Compáralo con el ejercicio anterior.

### Preguntas de reflexión

- **¿Cuándo preferirías métodos `area()` en cada forma en lugar de patrones?** Si se añaden formas a menudo y las operaciones son estables.
- **¿Por qué `singledispatch` no necesita `aceptar` en las clases?** Porque despacha por el tipo del argumento directamente; no hace falta el primer despacho en el objeto.
