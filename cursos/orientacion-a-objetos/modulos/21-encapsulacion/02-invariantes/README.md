# Invariantes

## Objetivos de aprendizaje

- **2.1.2** Mantener los invariantes de una clase.

## Qué es un invariante

Un **invariante** es una condición que el estado de un objeto cumple **siempre que se observa desde fuera**:

- El saldo de una cuenta sin descubierto nunca es negativo.
- El stock de un producto nunca es negativo.
- Una fecha de fin nunca es anterior a la de inicio.

Dentro de un método puede incumplirse un instante (por ejemplo, entre dos asignaciones), pero al terminar debe volver a cumplirse.

## Quién lo garantiza

```mermaid
flowchart LR
    C["🏗️ <b>Constructor</b><br/>el objeto nace válido"] --> O["📦 <b>Objeto válido</b>"]
    M["⚙️ <b>Métodos que cambian el estado</b><br/>comprueban antes de cambiar"] --> O
    X["🚫 <b>Acceso directo a atributos</b><br/>lo impide la encapsulación"] -.->|"bloqueado"| O
    class C,M accion
    class O dato
    class X aviso
```

```nodos
C:
  concepto: constructor
  texto: Rechaza datos que romperían el invariante, para que nunca exista un objeto inválido.
O:
  concepto: invariante
M:
  concepto: metodo
  texto: Cada método que cambia el estado comprueba que el resultado sigue siendo válido o rechaza la operación.
X:
  concepto: encapsulacion
  texto: Si los atributos fueran públicos, cualquiera podría romper el invariante sin pasar por las comprobaciones.
```

Tres piezas:

1. **El constructor** rechaza datos inválidos.
2. **Cada método que cambia el estado** comprueba antes de cambiar.
3. **La encapsulación** impide saltarse los dos anteriores.

```java pestaña
Producto(String nombre, int precio, int stock) {
    if (precio < 0 || stock < 0) {
        throw new IllegalArgumentException("precio y stock no pueden ser negativos");
    }
    // ...
}

boolean vender(int unidades) {
    if (unidades <= 0 || unidades > stock) {
        return false;            // la operación no se hace y el invariante se mantiene
    }
    stock -= unidades;
    return true;
}
```

```python pestaña
def __init__(self, nombre: str, precio: int, stock: int) -> None:
    if precio < 0 or stock < 0:
        raise ValueError("precio y stock no pueden ser negativos")
    # ...

def vender(self, unidades: int) -> bool:
    if unidades <= 0 or unidades > self._stock:
        return False             # la operación no se hace y el invariante se mantiene
    self._stock -= unidades
    return True
```

## Rechazar: devolver o lanzar

| Situación | Forma habitual | Ejemplo |
|---|---|---|
| Es un resultado normal del negocio | Devolver un valor que lo indique | `vender` devuelve `false` si no hay stock |
| Es un error de quien llama | Lanzar una excepción | Un precio negativo: `IllegalArgumentException` en Java, `ValueError` en Python |

Las excepciones se tratan a fondo en el nivel Medio. Lo importante aquí es que el objeto **nunca acepta** un estado inválido.

## Puntos clave

- Un invariante es una condición que el objeto cumple siempre que se observa desde fuera.
- El constructor y los métodos que cambian el estado lo comprueban; la encapsulación impide saltárselos.
- Si incumplirlo es un caso normal, el método lo indica con su resultado; si es un error de quien llama, lanza una excepción.
- `IllegalArgumentException` (Java) y `ValueError` (Python) son las excepciones habituales para argumentos inválidos.

## Referencias

- Oracle, [`IllegalArgumentException`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/IllegalArgumentException.html) (Java 25).
- Documentación de Python, [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError).
