# Comprobadas y no comprobadas

## Objetivos de aprendizaje

- **3.4.2** Distinguir excepciones comprobadas y no comprobadas.

## La jerarquía de Java

```mermaid
flowchart BT
    E["📦 <b>Exception</b><br/>comprobada"] --> T["🌳 <b>Throwable</b>"]
    ER["🛑 <b>Error</b><br/>fallos de la JVM"] --> T
    R["⚡ <b>RuntimeException</b><br/>no comprobada"] --> E
    S["💰 <b>SaldoInsuficienteException</b>"] --> E
    I["🚫 <b>IllegalArgumentException</b>"] --> R
    class T dato
    class E,S accion
    class R,I proceso
    class ER aviso
```

```nodos
T:
  titulo: Throwable
  texto: Raíz de todo lo que se puede lanzar en Java.
E:
  concepto: excepcion-comprobada
ER:
  titulo: Error
  texto: Problemas graves de la máquina virtual (sin memoria, desbordamiento de pila). No se capturan normalmente.
R:
  titulo: RuntimeException
  texto: Excepciones no comprobadas. El compilador no obliga a tratarlas. Suelen indicar errores de programación.
S:
  titulo: Excepción propia comprobada
  texto: Quien llama a retirar está obligado a decidir qué hacer si falta saldo.
I:
  titulo: IllegalArgumentException
  texto: Argumento inválido, un error de quien llama. No comprobada.
```

| | Comprobada | No comprobada |
|---|---|---|
| Hereda de | `Exception` (pero no de `RuntimeException`) | `RuntimeException` (o `Error`) |
| El compilador obliga a | Capturarla o declararla con `throws` | Nada |
| Pensada para | Situaciones que quien llama puede y debe tratar | Errores de programación |
| Ejemplos | `IOException`, una excepción de negocio | `IllegalArgumentException`, `NullPointerException` |

Si llamas a un método que declara una comprobada y no la tratas, no compila:

```text
error: unreported exception SaldoInsuficienteException; must be caught or declared to be thrown
```

## El debate

Las excepciones comprobadas obligan a pensar en el fallo, pero también llenan el código de `throws` y de `catch` que solo reenvían. Muchas bibliotecas modernas de Java prefieren no comprobadas, y las lambdas (`stream().map(...)`) no admiten bien las comprobadas. Criterio razonable: **comprobada solo si quien llama puede hacer algo útil** con ella; si no, no comprobada.

## Python no tiene esta distinción

En Python **ninguna** excepción es comprobada: el intérprete no obliga a capturar nada. El contrato se documenta en la *docstring* («Raises: SaldoInsuficienteError si…») y se prueba. Las anotaciones de tipo tampoco expresan excepciones.

## Puntos clave

- En Java, las excepciones comprobadas heredan de `Exception` y el compilador obliga a capturarlas o declararlas con `throws`.
- Las no comprobadas heredan de `RuntimeException`; suelen indicar errores de programación.
- `Error` representa fallos graves de la JVM que no se tratan normalmente.
- Usa comprobadas solo si quien llama puede hacer algo útil con ellas.
- Python no tiene excepciones comprobadas: el contrato se documenta y se prueba.

## Referencias

- dev.java, [Exceptions](https://dev.java/learn/language/annotations-exceptions/exceptions/).
- Oracle, [Unchecked Exceptions — The Controversy](https://docs.oracle.com/javase/tutorial/essential/exceptions/runtime.html).
- Documentación de Python, [Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html).
