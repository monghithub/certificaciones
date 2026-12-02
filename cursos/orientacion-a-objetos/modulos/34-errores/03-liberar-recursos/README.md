# Liberar recursos

## Objetivos de aprendizaje

- **3.4.3** Liberar recursos con `try-with-resources` y `with`.

## Cerrar siempre

Un fichero, una conexión o un bloqueo hay que **cerrarlo siempre**, también si hay un error a mitad. Con `try`/`finally` funciona, pero es fácil olvidarlo. Los dos lenguajes tienen una construcción para ello:

```java pestaña
class Registro implements AutoCloseable {     // se puede usar en try-with-resources
    Registro() { System.out.println("registro abierto"); }

    @Override
    public void close() { System.out.println("registro cerrado"); }
}

try (Registro registro = new Registro()) {
    cuenta.retirar(900);                      // si lanza, close() se ejecuta igual
} catch (SaldoInsuficienteException e) {
    System.out.println("Operación rechazada: " + e.getMessage());
}
```

```python pestaña
class Registro:                               # gestor de contexto
    def __enter__(self) -> "Registro":
        print("registro abierto")
        return self

    def __exit__(self, tipo, valor, traza) -> None:
        print("registro cerrado")             # devuelve None: la excepción sigue

try:
    with Registro() as registro:
        cuenta.retirar(900)                   # si lanza, __exit__ se ejecuta igual
except SaldoInsuficienteError as e:
    print("Operación rechazada:", e)
```

En la práctica, la salida es la misma en los dos: «registro abierto», la anotación, «registro cerrado» y **después** el mensaje de la excepción. El recurso se cierra antes de llegar al `catch`/`except`.

## Detalles

| | Java | Python |
|---|---|---|
| Qué necesita la clase | Implementar `AutoCloseable` (método `close()`) | Métodos `__enter__` y `__exit__` |
| Varios recursos | `try (A a = ...; B b = ...)`: se cierran en orden inverso | `with A() as a, B() as b:`: igual, en orden inverso |
| Suprimir la excepción | No: `close()` no puede tragársela | Si `__exit__` devuelve `True`, la excepción se suprime |
| Si `close()` también falla | La excepción de `close` queda como suprimida (`getSuppressed()`) dentro de la principal | Depende de lo que haga `__exit__` |
| Forma corta | — | `contextlib.contextmanager` con un generador |

Comprobado en Java 25: con `try (R x = new R("a"); R y = new R("b"))`, se abre a, b y se cierra b, a.

## Diseñar clases que reservan recursos

- Si tu clase abre algo, ofrece `close()`/`AutoCloseable` o un gestor de contexto, y documenta que hay que usarla así.
- No confíes en la recolección de basura para cerrar: no se sabe cuándo pasará (nivel Experto).
- Haz que cerrar dos veces no falle.

## Puntos clave

- Los recursos se cierran siempre, haya error o no.
- Java: `try-with-resources` con clases que implementan `AutoCloseable`. Python: `with` con un gestor de contexto (`__enter__`/`__exit__`).
- Varios recursos se cierran en orden inverso al de apertura.
- En Python, `__exit__` puede suprimir la excepción devolviendo `True`; en Java, `close` no.
- Si tu clase reserva recursos, ofrécele a quien la usa una de estas dos formas de cerrarla.

## Referencias

- Oracle, [The try-with-resources Statement](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html).
- Documentación de Python, [With Statement Context Managers](https://docs.python.org/3/reference/datamodel.html#context-managers) y [`contextlib`](https://docs.python.org/3/library/contextlib.html).
