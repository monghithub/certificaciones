# Copias defensivas

## Objetivos de aprendizaje

- **3.3.2** Proteger el estado con copias defensivas.

## El agujero de las referencias compartidas

Un `record` o una `dataclass(frozen=True)` con una lista dentro es inmutable solo por fuera. Si guarda la **misma** lista que le pasaron, quien se la pasó puede cambiarla después:

```java
List<String> base = new ArrayList<>(List.of("x"));
record R(List<String> l) {}
R r = new R(base);
base.add("z");
System.out.println(r.l());          // [x, z]: el record ha «cambiado»
```

Lo mismo en Python con una `dataclass(frozen=True)` que guarda una lista: `c.l.append(2)` funciona. Son salidas reales con Java 25 y Python 3.15.

## Copiar al recibir y al devolver

Una **copia defensiva** rompe la referencia compartida:

```java pestaña
record Cesta(List<String> articulos) {
    Cesta {
        articulos = List.copyOf(articulos);   // copia inmodificable al recibir
    }
}
```

```python pestaña
@dataclass(frozen=True)
class Cesta:
    articulos: tuple[str, ...]                # tupla: inmutable

    def __init__(self, articulos: list[str]) -> None:
        object.__setattr__(self, "articulos", tuple(articulos))
```

- **Al recibir:** copia lo mutable que te pasan (`List.copyOf`, `tuple(...)`, `frozenset(...)`).
- **Al devolver:** no entregues tu colección interna; devuelve una copia o una versión inmodificable.
- **Mejor aún:** guarda directamente tipos inmutables. Entonces ni hace falta copiar al devolver.

## Copia o vista

En Java hay dos formas de «inmodificable» que no son lo mismo:

| | `List.copyOf(lista)` | `Collections.unmodifiableList(lista)` |
|---|---|---|
| Qué es | Una **copia** inmodificable | Una **vista** inmodificable de la original |
| Si cambia la original | No cambia | **Sí cambia** |

Comprobado: tras añadir `"y"` a la original, la vista muestra `[x, y]` y la copia sigue en `[x]`. Para proteger el estado, la copia.

```mermaid
flowchart LR
    O["📝 <b>Lista original</b><br/>de quien llama"] -->|"List.copyOf"| C["🔒 <b>Copia</b><br/>independiente"]
    O -->|"unmodifiableList"| V["👁️ <b>Vista</b><br/>refleja los cambios"]
    class O dato
    class C accion
    class V aviso
```

```nodos
O:
  titulo: Lista original
  texto: La lista que pasa quien llama. Puede seguir cambiándola después.
C:
  concepto: copia-defensiva
  texto: Copia independiente e inmodificable. Lo que haga quien llama con su lista no le afecta.
V:
  titulo: Vista inmodificable
  texto: Impide modificar a través de ella, pero muestra los cambios hechos en la original. No protege el estado.
```

## Puntos clave

- Un objeto inmutable que guarda una referencia a algo mutable puede «cambiar» por fuera.
- Copia lo mutable al recibirlo y no entregues tus colecciones internas.
- Guarda tipos inmutables (`List.copyOf`, tuplas, `frozenset`) siempre que puedas.
- En Java, `List.copyOf` copia; `Collections.unmodifiableList` solo es una vista que refleja los cambios.

## Referencias

- Oracle, [`List.copyOf`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html) y [`Collections`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html) (Java 25).
- Documentación de Python, [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) y [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple).
