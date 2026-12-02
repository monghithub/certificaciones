# Referencias débiles y limpieza

## Objetivos de aprendizaje

- **4.7.2** Usar referencias débiles y acciones de limpieza.

## Referencias que no retienen

Una **referencia débil** apunta a un objeto **sin impedir** que se libere. Si solo quedan referencias débiles, el recolector puede llevárselo y la referencia pasa a devolver `null` / `None`.

```java pestaña
StringBuilder fuerte = new StringBuilder("datos");
WeakReference<StringBuilder> debil = new WeakReference<>(fuerte);
debil.get();   // "datos" mientras exista la referencia fuerte
// Sin la fuerte, el recolector PUEDE liberarlo; cuándo, no está garantizado
```

```python pestaña
import weakref

class Dato: ...
fuerte = Dato()
debil = weakref.ref(fuerte)
debil()        # el objeto mientras exista la referencia fuerte
del fuerte     # en CPython, se libera al momento: debil() pasa a devolver None
```

Usos típicos:

- **Cachés** que no deben mantener vivos los objetos: `WeakHashMap` en Java, `weakref.WeakValueDictionary` y `WeakKeyDictionary` en Python.
- **Observadores** que no deben impedir que el observado se libere.
- **Datos asociados** a objetos ajenos sin alargar su vida.

## Acciones de limpieza

A veces un objeto envuelve algo que no es memoria (un descriptor de fichero, una conexión nativa). La regla sigue siendo **cerrar explícitamente**, pero conviene una **red de seguridad** por si alguien lo olvida:

| | Java (`java.lang.ref.Cleaner`) | Python (`weakref.finalize`) |
|---|---|---|
| Se registra | `cleaner.register(objeto, accion)` | `weakref.finalize(objeto, funcion, *args)` |
| Se ejecuta | Cuando el objeto se vuelve inalcanzable, o antes con `clean()` | Cuando el objeto se libera, o antes llamándolo |
| Veces | Una como mucho | Una como mucho |
| Cuidado | La acción **no puede referenciar al objeto**, o nunca será inalcanzable | Igual: no pases el propio objeto como argumento |

En la práctica, `close()` llama a la limpieza al momento y la registrada solo actúa si nadie cerró:

```java
private record Estado(String nombre) implements Runnable {   // no referencia a la Conexion
    public void run() { System.out.println("liberada " + nombre); }
}
this.limpieza = LIMPIADOR.register(this, new Estado(nombre));

public void close() {
    limpieza.clean();   // ejecuta la acción una sola vez; un segundo close() no hace nada
}
```

Evita `__del__` en Python para esto: se ejecuta en momentos poco predecibles, las excepciones dentro se ignoran y en ciclos complica la recolección. `weakref.finalize` es la alternativa recomendada por la documentación.

## Puntos clave

- Una referencia débil no impide que el objeto se libere; después devuelve `null`/`None`.
- Sirven para cachés, observadores y datos asociados sin alargar la vida del objeto.
- `Cleaner` (Java) y `weakref.finalize` (Python) son redes de seguridad; lo correcto sigue siendo cerrar explícitamente.
- La acción de limpieza no debe referenciar al propio objeto.
- En Python, prefiere `weakref.finalize` a `__del__`.

## Referencias

- Oracle, [`Cleaner`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ref/Cleaner.html) y [`WeakReference`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ref/WeakReference.html) (Java 25).
- Documentación de Python, [`weakref`](https://docs.python.org/3/library/weakref.html).
