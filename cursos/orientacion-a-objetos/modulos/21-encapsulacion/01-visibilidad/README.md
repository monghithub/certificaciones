# Visibilidad en Java y en Python

## Objetivos de aprendizaje

- **2.1.1** Aplicar los niveles de visibilidad de Java y las convenciones de Python.

## Para qué ocultar

La **encapsulación** consiste en que solo el propio objeto cambie su estado. Si cualquier parte del programa puede escribir `cuenta.saldo = -500`, la cuenta no puede garantizar nada. Ocultar los atributos obliga a pasar por los métodos, que son los que conocen las reglas.

## Java: modificadores de acceso

Java tiene cuatro niveles, comprobados por el compilador:

| Modificador | La propia clase | Mismo paquete | Subclases (otro paquete) | Cualquiera |
|---|---|---|---|---|
| `private` | Sí | No | No | No |
| (ninguno) | Sí | Sí | No | No |
| `protected` | Sí | Sí | Sí | No |
| `public` | Sí | Sí | Sí | Sí |

Regla práctica: **atributos `private`**, métodos con la menor visibilidad que funcione. Abrir es fácil; cerrar algo que otros ya usan rompe su código.

```java pestaña
public class Cuenta {
    private int saldo;               // solo Cuenta lo toca

    public void ingresar(int cantidad) {
        saldo += cantidad;
    }
}

// En otra clase:
// cuenta.saldo = -500;   error: saldo has private access in Cuenta
```

```python pestaña
class Cuenta:
    def __init__(self) -> None:
        self._saldo = 0              # convención: uso interno

    def ingresar(self, cantidad: int) -> None:
        self._saldo += cantidad

# En otro módulo:
# cuenta._saldo = -500   Python lo permite; el guion bajo solo avisa
```

## Python: convenciones

Python no tiene modificadores. Confía en acuerdos entre programadores:

| Forma | Significado | ¿Lo impide el lenguaje? |
|---|---|---|
| `saldo` | Público | No |
| `_saldo` | Interno: no lo uses desde fuera | No; herramientas y editores avisan |
| `__saldo` | Interno y renombrado a `_Cuenta__saldo` (*name mangling*) para evitar choques con subclases | No; sigue accesible con el nombre largo |

El doble guion bajo no es «privado»: existe para que una subclase no pise por accidente un atributo de su superclase con el mismo nombre. Para ocultar, basta con uno.

```mermaid
flowchart LR
    subgraph J["☕ <b>Java</b>"]
        JP["🔒 <b>private</b><br/>lo impone el compilador"]
    end
    subgraph P["🐍 <b>Python</b>"]
        PU["🏷️ <b>_nombre</b><br/>convención"]
        PM["🔀 <b>__nombre</b><br/>renombrado, no ocultado"]
    end
    class JP aviso
    class PU,PM proceso
```

```nodos
J:
  titulo: Java
  texto: La visibilidad es parte del lenguaje y el compilador la comprueba.
JP:
  concepto: modificador-de-acceso
P:
  titulo: Python
  texto: Todo es accesible; las convenciones dicen qué es interno.
PU:
  titulo: Un guion bajo
  texto: Indica uso interno. Es la forma habitual de ocultar en Python.
PM:
  concepto: name-mangling
```

## Puntos clave

- Encapsular es que solo el objeto cambie su estado, a través de sus métodos.
- Java tiene `private`, sin modificador (paquete), `protected` y `public`, y el compilador los impone.
- En Java, los atributos van `private` y los métodos con la menor visibilidad posible.
- Python usa convenciones: `_nombre` es interno; `__nombre` se renombra para evitar choques, pero no se oculta.
- En Python, la encapsulación se sostiene en el acuerdo del equipo y en las herramientas que avisan.

## Referencias

- Oracle, [Controlling Access to Members of a Class](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html).
- Documentación de Python, [Private Variables](https://docs.python.org/3/tutorial/classes.html#private-variables).
