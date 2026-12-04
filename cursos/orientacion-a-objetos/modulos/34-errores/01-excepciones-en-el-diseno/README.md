# Excepciones en el diseño de clases

## Objetivos de aprendizaje

- **3.4.1** Diseñar las excepciones de una clase.

## Las excepciones son parte del contrato

Una clase dice qué hace con sus métodos y **qué puede fallar** con sus excepciones. Diseñarlas bien es tan importante como elegir los nombres de los métodos.

| Tipo de fallo | Ejemplo | Qué lanzar |
|---|---|---|
| Error de programación de quien llama | Retirar una cantidad negativa | Excepción estándar: `IllegalArgumentException` / `ValueError`, `IllegalStateException` / `RuntimeError` |
| Situación del negocio que quien llama debe tratar | Saldo insuficiente | Excepción **propia** del dominio: `SaldoInsuficienteException` / `SaldoInsuficienteError` |
| Fallo del entorno | El fichero no existe, la red cae | La de la biblioteca (`IOException`, `OSError`) o una propia que la envuelva |

## Excepciones propias

Una excepción propia da **nombre** al problema y puede llevar **datos** para tratarlo:

```java pestaña
class SaldoInsuficienteException extends Exception {
    private final int falta;

    SaldoInsuficienteException(int falta) {
        super("faltan " + falta + " céntimos");
        this.falta = falta;
    }

    int falta() {
        return falta;
    }
}
```

```python pestaña
class SaldoInsuficienteError(Exception):
    def __init__(self, falta: int) -> None:
        super().__init__(f"faltan {falta} céntimos")
        self.falta = falta
```

Convenciones de nombres: en Java terminan en `Exception`; en Python, en `Error` (PEP 8). Heredan de `Exception` (o de una excepción propia base del módulo, para poder capturarlas todas juntas).

## No perder la causa

Al traducir una excepción de bajo nivel a una del dominio, conserva la original como **causa**:

```java pestaña
try {
    Integer.parseInt(texto);
} catch (NumberFormatException e) {
    throw new DatosInvalidosException("fichero mal formado", e);   // e queda como causa
}
```

```python pestaña
try:
    int(texto)
except ValueError as e:
    raise ErrorDatos("fichero mal formado") from e   # e queda en __cause__
```

Comprobado en Python 3.15: `__cause__` de la nueva excepción es el `ValueError` original. La traza muestra las dos.

## Lo que no hay que hacer

- **Tragarse la excepción:** `catch (Exception e) {}` o `except: pass` oculta errores y deja el objeto en un estado desconocido.
- **Usar excepciones para el flujo normal:** si «no encontrado» es un resultado habitual, devuelve un valor vacío (`Optional`, `None`).
- **Capturar demasiado:** `catch (Exception e)` o `except Exception` atrapa también los errores de programación.
- **Dejar el objeto a medias:** comprueba antes de cambiar el estado, para que si lanzas, el objeto siga válido.

## Puntos clave

- Las excepciones forman parte del contrato de una clase.
- Errores de programación: excepciones estándar. Situaciones del negocio: excepciones propias con nombre y datos.
- En Java se nombran con `Exception`; en Python, con `Error`.
- Al traducir una excepción, conserva la causa (`new X(msg, e)`, `raise X from e`).
- No te tragues excepciones, no las uses para el flujo normal y valida antes de cambiar el estado.

## Referencias

- dev.java, [Exceptions](https://dev.java/learn/language/annotations-exceptions/exceptions/).
- Documentación de Python, [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html) y PEP 8, [Exception Names](https://peps.python.org/pep-0008/#exception-names).
