# Práctica: una cuenta con excepciones y un registro que se cierra solo

## Objetivos de aprendizaje

- **3.4.1** Lanzar una excepción propia con datos y una estándar para un error de programación.
- **3.4.2** Ver la excepción comprobada de Java frente a Python.
- **3.4.3** Cerrar un recurso aunque haya un error.

## Qué vas a hacer

Una `Cuenta` que lanza `SaldoInsuficienteException`/`SaldoInsuficienteError` si falta saldo e `IllegalArgumentException`/`ValueError` si la cantidad no es válida, y un `Registro` que se abre y se cierra alrededor de las operaciones.

## El código

[//]: # (practica:34-errores)

```java pestaña
// Excepción propia del dominio: comprobada, porque quien retira debe decidir qué hacer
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

class Cuenta {
    private int saldo;

    Cuenta(int saldo) {
        this.saldo = saldo;
    }

    void retirar(int cantidad) throws SaldoInsuficienteException {
        if (cantidad <= 0) {
            throw new IllegalArgumentException("cantidad no válida: " + cantidad); // error de programación
        }
        if (cantidad > saldo) {
            throw new SaldoInsuficienteException(cantidad - saldo);
        }
        saldo -= cantidad;
    }
}

// Recurso que hay que cerrar siempre, haya error o no
class Registro implements AutoCloseable {
    Registro() {
        System.out.println("registro abierto");
    }

    void anotar(String texto) {
        System.out.println("  " + texto);
    }

    @Override
    public void close() {
        System.out.println("registro cerrado");
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta cuenta = new Cuenta(1000);
        try (Registro registro = new Registro()) {
            cuenta.retirar(400);
            registro.anotar("retirados 400");
            cuenta.retirar(900);
            registro.anotar("retirados 900"); // no llega a ejecutarse
        } catch (SaldoInsuficienteException e) {
            System.out.println("Operación rechazada: " + e.getMessage());
        }
        try {
            cuenta.retirar(-5);
        } catch (IllegalArgumentException | SaldoInsuficienteException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

```python pestaña
class SaldoInsuficienteError(Exception):
    """Excepción propia del dominio."""

    def __init__(self, falta: int) -> None:
        super().__init__(f"faltan {falta} céntimos")
        self.falta = falta


class Cuenta:
    def __init__(self, saldo: int) -> None:
        self._saldo = saldo

    def retirar(self, cantidad: int) -> None:
        if cantidad <= 0:
            raise ValueError(f"cantidad no válida: {cantidad}")  # error de programación
        if cantidad > self._saldo:
            raise SaldoInsuficienteError(cantidad - self._saldo)
        self._saldo -= cantidad


class Registro:
    """Recurso que hay que cerrar siempre, haya error o no (gestor de contexto)."""

    def __enter__(self) -> "Registro":
        print("registro abierto")
        return self

    def anotar(self, texto: str) -> None:
        print("  " + texto)

    def __exit__(self, tipo, valor, traza) -> None:
        print("registro cerrado")  # devuelve None: la excepción sigue su camino


cuenta = Cuenta(1000)
try:
    with Registro() as registro:
        cuenta.retirar(400)
        registro.anotar("retirados 400")
        cuenta.retirar(900)
        registro.anotar("retirados 900")  # no llega a ejecutarse
except SaldoInsuficienteError as e:
    print("Operación rechazada:", e)
try:
    cuenta.retirar(-5)
except (ValueError, SaldoInsuficienteError) as e:
    print("Error:", e)
```

Salida (la misma en los dos lenguajes):

```text
registro abierto
  retirados 400
registro cerrado
Operación rechazada: faltan 300 céntimos
Error: cantidad no válida: -5
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **El registro se cierra antes del mensaje de error:** el `close`/`__exit__` se ejecuta al salir del bloque, antes de entrar en el `catch`/`except`.
2. **«retirados 900» no aparece:** la excepción corta el bloque.
3. **En Java, `retirar` declara `throws SaldoInsuficienteException`:** quita el `catch` y lee el error del compilador. En Python no pasaría nada al compilar: el fallo saldría al ejecutar.
4. **El saldo queda en 600:** la retirada fallida no cambió nada, porque se comprueba antes de restar.

## Ejercicios

1. Haz que la excepción propia de Java sea no comprobada (que herede de `RuntimeException`). ¿Qué cambia en el código que la usa?
2. Añade un segundo recurso al `try`/`with` y comprueba el orden de cierre.
3. En Python, haz que `__exit__` devuelva `True` y observa qué pasa con la excepción.

### Preguntas de reflexión

- **¿Por qué el saldo insuficiente es una excepción propia y la cantidad negativa una estándar?** La primera es una situación del negocio que quien llama debe tratar; la segunda, un error de programación.
- **¿Qué pasaría si `close` no se llamara al fallar?** El recurso quedaría abierto: ficheros bloqueados, conexiones agotadas.
