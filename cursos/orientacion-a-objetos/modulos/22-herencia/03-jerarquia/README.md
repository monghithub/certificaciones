# La jerarquía hasta la raíz

## Objetivos de aprendizaje

- **2.2.3** Situar una clase en su jerarquía hasta la raíz (`Object`, `object`).

## Todas las clases tienen raíz

Aunque no escribas `extends`, una clase de Java hereda de `java.lang.Object`. En Python, una clase sin superclase hereda de `object`. Por eso cualquier objeto tiene ya algunos métodos:

| Lo que ofrece la raíz | Java (`Object`) | Python (`object`) |
|---|---|---|
| Texto que describe el objeto | `toString()` | `__repr__()` y `__str__()` |
| Igualdad | `equals(Object)` | `__eq__()` |
| Número para tablas hash | `hashCode()` | `__hash__()` |
| Clase del objeto | `getClass()` | `type(objeto)` |

Las versiones heredadas comparan por identidad y describen el objeto con su clase y un identificador interno. El módulo de identidad e igualdad explica cómo redefinirlas.

```mermaid
flowchart BT
    R["👔 <b>Responsable</b>"] --> E["🧑‍💼 <b>Empleado</b>"]
    E --> O["🌳 <b>Object / object</b><br/>raíz de todas las clases"]
    S["🔤 <b>String / str</b>"] --> O
    class R,E,S proceso
    class O dato
```

```nodos
R:
  concepto: superclase
  texto: Subclase de Empleado; hereda también todo lo de la raíz.
E:
  concepto: superclase
  texto: Superclase de Responsable. No declara superclase, así que hereda de la raíz.
O:
  titulo: Raíz de la jerarquía
  texto: java.lang.Object en Java y object en Python. Aporta la representación textual, la igualdad por identidad y el hash.
  enlaces: [{texto: "java.lang.Object (Java 25)", url: "https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html"}]
S:
  titulo: Cadenas
  texto: También las clases del propio lenguaje cuelgan de la raíz.
```

## Preguntar por la jerarquía

Un objeto de una subclase **es también** de su superclase. Se comprueba así:

```java pestaña
Responsable raul = new Responsable("Raúl", 2000, 600);
System.out.println(raul instanceof Empleado);                    // true
System.out.println(Responsable.class.getSuperclass().getSimpleName()); // Empleado
System.out.println(Empleado.class.getSuperclass().getSimpleName());    // Object
```

```python pestaña
raul = Responsable("Raúl", 2000, 600)
print(isinstance(raul, Empleado))          # True
print(Responsable.__base__.__name__)       # Empleado
print(Empleado.__base__.__name__)          # object
print([c.__name__ for c in Responsable.__mro__])  # ['Responsable', 'Empleado', 'object']
```

`__mro__` (*method resolution order*) es la lista de clases en la que Python busca un método, de la más concreta a la raíz. Importa con herencia múltiple, que se ve en el nivel Experto.

## Jerarquías poco profundas

Cada nivel de herencia añade una clase que hay que entender para saber qué hace un método. Las jerarquías largas (`Animal` → `Mamífero` → `Perro` → `PerroDeCaza`…) son difíciles de cambiar: un cambio arriba afecta a todo lo de abajo. Regla práctica: pocos niveles, y solo si la relación «es un» es cierta. El nivel Medio presenta la alternativa: la composición.

## Puntos clave

- Toda clase de Java hereda de `Object`; toda clase de Python, de `object`.
- La raíz aporta representación textual, igualdad por identidad, hash y la clase del objeto.
- `instanceof` (Java) e `isinstance` (Python) comprueban si un objeto pertenece a una clase o a sus subclases.
- `__mro__` muestra el orden en que Python busca los métodos.
- Las jerarquías profundas son frágiles: mejor pocos niveles y solo con «es un» real.

## Referencias

- dev.java, [Object as a Superclass](https://dev.java/learn/language/oop/inheritance/objects/).
- Oracle, [`java.lang.Object`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) (Java 25).
- Documentación de Python, [`isinstance`](https://docs.python.org/3/builtins/functions.html#isinstance) y [The Python 2.3 Method Resolution Order](https://docs.python.org/3/howto/mro.html).
