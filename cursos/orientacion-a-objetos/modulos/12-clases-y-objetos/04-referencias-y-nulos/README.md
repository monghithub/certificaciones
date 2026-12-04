# Referencias, alias y la ausencia de objeto

## Objetivos de aprendizaje

- **1.2.4** Razonar sobre referencias, alias y la ausencia de objeto (`null`, `None`).

## Una variable no contiene el objeto

Cuando escribes `Cuenta ana = new Cuenta("Ana", 5000)`, la variable `ana` no contiene la cuenta: guarda una **referencia**, una forma de llegar al objeto. Es como la dirección de una casa escrita en un papel. Copiar el papel no construye otra casa.

```java pestaña
Cuenta ana = new Cuenta("Ana", 5000);
Cuenta otraVariable = ana;       // copia la referencia, no la cuenta
otraVariable.ingresar(500);
System.out.println(ana.describir());       // Ana tiene 5500 céntimos
System.out.println(otraVariable == ana);   // true: el mismo objeto
```

```python pestaña
ana = Cuenta("Ana", 5000)
otra_variable = ana              # copia la referencia, no la cuenta
otra_variable.ingresar(500)
print(ana.describir())           # Ana tiene 5500 céntimos
print(otra_variable is ana)      # True: el mismo objeto
```

Las dos variables son **alias** del mismo objeto: lo que se hace a través de una se ve desde la otra.

```mermaid
flowchart LR
    V1["🏷️ <b>ana</b><br/>variable"] --> C["💳 <b>Cuenta de Ana</b><br/>saldo 5500"]
    V2["🏷️ <b>otraVariable</b><br/>variable"] --> C
    V3["🏷️ <b>sinCuenta</b><br/>null / None"] --> N["🚫 <b>Ningún objeto</b>"]
    class V1,V2,V3 dato
    class C dato
    class N aviso
```

```nodos
V1:
  concepto: referencia
V2:
  concepto: alias-de-referencias
C:
  concepto: objeto
  texto: Un único objeto en memoria, al que llegan dos variables.
V3:
  concepto: null-none
N:
  titulo: Sin objeto
  texto: La variable no apunta a nada. Enviarle un mensaje es un error en tiempo de ejecución.
```

## Por qué importa

- **Pasar un objeto a un método** pasa la referencia. Si el método cambia el objeto, el que lo llamó ve el cambio.
- **Guardar un objeto en otro** (el interruptor guarda su lámpara) guarda la referencia: los dos hablan del mismo objeto.
- **Copiar de verdad** exige crear otro objeto con los mismos datos. Cómo hacerlo bien se ve en el nivel Medio.

En Java, los tipos primitivos (`int`, `boolean`, `double`…) no son objetos y sí se copian al asignarlos. En Python todo valor es un objeto, pero los números y las cadenas no se pueden modificar, así que en la práctica se comportan como si se copiaran.

## La ausencia de objeto: `null` y `None`

Una variable puede no apuntar a ningún objeto: vale `null` en Java y `None` en Python. Enviarle un mensaje es un error:

| Lenguaje | Error | Mensaje real (Java 25 y Python 3.15) |
|---|---|---|
| Java | `NullPointerException` | `Cannot invoke "Cuenta.ingresar(int)" because "sinCuenta" is null` |
| Python | `AttributeError` | `'NoneType' object has no attribute 'ingresar'` |

Java nombra la variable en el mensaje cuando el código se compila con información de depuración (`javac -g`). Al ejecutar un fichero fuente directamente (`java Main.java`), el mensaje muestra `"<local1>"` en su lugar. Lo comprobamos al preparar este curso.

Formas de evitarlo, de más a menos recomendable en este nivel:

1. **No dejar objetos a medias:** si un dato es obligatorio, pídelo en el constructor.
2. **Comprobar antes de usar** cuando la ausencia es un caso normal: `if (cuenta != null)` / `if cuenta is not None:`.
3. Herramientas más avanzadas (`Optional` en Java, anotaciones `X | None` en Python) se ven en los niveles siguientes.

## Puntos clave

- Una variable de tipo objeto guarda una referencia, no el objeto.
- Asignar una variable a otra crea un alias: los dos nombres llegan al mismo objeto.
- Pasar un objeto a un método o guardarlo en otro objeto también comparte la referencia.
- `null` (Java) y `None` (Python) indican que no hay objeto; enviarles un mensaje lanza `NullPointerException` o `AttributeError`.
- La mejor defensa es que el constructor exija los datos obligatorios.

## Referencias

- dev.java, [Creating Objects](https://dev.java/learn/language/oop/classes-objects/creating-objects/).
- Documentación de Python, [A Word About Names and Objects](https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects).
- Oracle, [`NullPointerException`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/NullPointerException.html) (Java 25) y [JEP 358: Helpful NullPointerExceptions](https://openjdk.org/jeps/358).
