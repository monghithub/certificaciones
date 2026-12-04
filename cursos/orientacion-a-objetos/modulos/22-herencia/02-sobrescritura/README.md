# Sobrescribir métodos

## Objetivos de aprendizaje

- **2.2.2** Sobrescribir métodos y ampliar su comportamiento.

## Cambiar lo heredado

**Sobrescribir** es redefinir en la subclase un método heredado, con el mismo nombre y parámetros, para que haga otra cosa. El sueldo de un responsable incluye un complemento:

```java pestaña
class Empleado {
    int sueldo() {
        return sueldoBase;
    }
}

class Responsable extends Empleado {
    @Override                                  // el compilador comprueba que sobrescribe
    int sueldo() {
        return super.sueldo() + complemento;   // amplía el de la superclase
    }
}
```

```python pestaña
class Empleado:
    def sueldo(self) -> int:
        return self._sueldo_base


class Responsable(Empleado):
    def sueldo(self) -> int:                    # mismo nombre: sobrescribe
        return super().sueldo() + self._complemento
```

## Ampliar en lugar de copiar

`super.sueldo()` (Java) y `super().sueldo()` (Python) llaman a la versión de la superclase. Así la subclase **amplía** el cálculo en lugar de copiarlo: si cambia la forma de calcular el sueldo base, el responsable lo recibe sin tocar su clase.

## `@Override`

En Java, `@Override` es opcional pero muy recomendable: si el método no sobrescribe nada (por ejemplo, porque te equivocaste en el nombre), el compilador da error:

```text
error: method does not override or implement a method from a supertype
```

Sin la anotación, un error tipográfico crea un método nuevo y la subclase sigue usando el heredado sin que nadie se entere. Python no tiene una anotación equivalente en el lenguaje; `typing.override` (desde Python 3.12) lo marca para que lo compruebe un verificador de tipos.

```mermaid
flowchart LR
    R["📞 <b>raul.sueldo()</b>"] --> RS["⚙️ <b>Responsable.sueldo</b><br/>sobrescrito"]
    RS -->|"super"| ES["⚙️ <b>Empleado.sueldo</b><br/>sueldo base"]
    ES -.->|"2000"| RS
    RS -.->|"2000 + 600"| R
    class R accion
    class RS,ES proceso
```

```nodos
R:
  concepto: mensaje
RS:
  concepto: sobrescritura
  texto: La versión de la subclase se ejecuta porque el objeto es un Responsable.
ES:
  concepto: super
  texto: La subclase reutiliza el cálculo de la superclase y le suma el complemento.
```

## Lo que no se puede sobrescribir

- En Java, un método `final` no se puede sobrescribir, y una clase `final` no se puede heredar. `String` es `final`, por ejemplo.
- Los métodos `static` (Java) no se sobrescriben: se ocultan, y cuál se ejecuta lo decide el tipo declarado.
- En Python todo se puede sobrescribir; `typing.final` solo avisa a los verificadores de tipos.

## Puntos clave

- Sobrescribir es redefinir en la subclase un método heredado con el mismo nombre y parámetros.
- `super.metodo()` (Java) y `super().metodo()` (Python) reutilizan la versión de la superclase.
- `@Override` hace que el compilador detecte un método que no sobrescribe nada.
- En Java, `final` impide sobrescribir un método o heredar una clase.
- En Python, `typing.override` y `typing.final` solo los comprueban herramientas aparte.

## Referencias

- Oracle, [Overriding and Hiding Methods](https://docs.oracle.com/javase/tutorial/java/IandI/override.html).
- dev.java, [Overriding and Hiding Methods](https://dev.java/learn/language/oop/inheritance/overriding/).
- Documentación de Python, [`typing.override`](https://docs.python.org/3/library/typing.html#typing.override).
