# Records y clases selladas

## Objetivos de aprendizaje

- **2.1** Modelar datos inmutables con records y validarlos en el constructor compacto.
- **2.2** Restringir una jerarquía con clases selladas.
- **2.3** Combinar records y clases selladas para modelar alternativas.

## Records

Un **record** (JEP 395, Java 16) es una clase para **datos inmutables**. A partir de sus componentes, el compilador genera el constructor, los accesores (`centimos()`, no `getCentimos()`), `equals`, `hashCode` y `toString`:

```java
record Importe(long centimos, String moneda) {
    Importe {                                   // constructor compacto
        if (centimos < 0) throw new IllegalArgumentException("Importe negativo");
        Objects.requireNonNull(moneda);
    }
    Importe sumar(Importe otro) { return new Importe(centimos + otro.centimos, moneda); }
}
```

Al ejecutarlo:

```text
diez.sumar(diez)                                   →  Importe[centimos=2000, moneda=EUR]
diez.equals(new Importe(1000, "EUR"))              →  true
new Importe(-1, "EUR")                             →  IllegalArgumentException: Importe negativo
```

- El **constructor compacto** valida sin repetir las asignaciones: así no existe ningún `Importe` inválido.
- Dos records con los mismos componentes son **iguales**: son objetos valor.
- Sus campos son `final`. Pueden tener métodos, métodos estáticos e implementar interfaces, pero **no** extender otra clase.

Encajan como objetos valor del dominio, mensajes y DTO. No sirven para entidades con estado que cambia, ni como entidades JPA (que exigen constructor vacío y campos modificables).

## Clases selladas

Una clase o interfaz **sellada** (JEP 409, Java 17) declara **quién puede extenderla**:

```java
sealed interface Pago permits Tarjeta, Transferencia, Bizum {}
record Tarjeta(String numero, Importe importe) implements Pago {}
record Transferencia(String iban, Importe importe) implements Pago {}
record Bizum(String telefono, Importe importe) implements Pago {}
```

Si otro tipo intenta implementarla, el compilador lo rechaza:

```text
error: class is not allowed to extend sealed class: Pago (as it is not listed in its 'permits' clause)
```

Las subclases deben ser `final`, `sealed` o `non-sealed` (los records son implícitamente `final`).

## Records + selladas: tipos de datos algebraicos

La combinación modela **«uno de estos casos, cada uno con sus datos»**: un pago es una tarjeta, una transferencia o un Bizum, y nada más. El compilador conoce todos los casos, y eso permite que un `switch` compruebe que se han tratado todos (lección siguiente). Frente a una jerarquía abierta con métodos sobrescritos, es una alternativa clara cuando los casos son fijos y las operaciones se añaden a menudo.

```mermaid
classDiagram
    class Pago {
        <<sealed interface>>
    }
    class Tarjeta {
        <<record>>
        String numero
        Importe importe
    }
    class Transferencia {
        <<record>>
        String iban
        Importe importe
    }
    class Bizum {
        <<record>>
        String telefono
        Importe importe
    }
    class Otro {
        <<rechazado>>
    }
    Tarjeta ..|> Pago
    Transferencia ..|> Pago
    Bizum ..|> Pago
    Otro ..|> Pago : no está en permits
```

```nodos
Pago:
  concepto: sealed
Tarjeta:
  concepto: tipos-utilitarios
Transferencia:
  titulo: Transferencia
  texto: Otro caso con sus propios datos. Los records son implícitamente final.
Bizum:
  titulo: Bizum
  texto: El último caso permitido. Como el compilador conoce todos, un switch puede comprobar que se tratan todos.
  seccion: 05-java-moderno/03-patrones#exhaustividad
Otro:
  titulo: Un tipo no permitido
  texto: "El compilador lo rechaza: class is not allowed to extend sealed class."
```

## Puntos clave

- Un record es una clase de datos inmutable con constructor, accesores, `equals`, `hashCode` y `toString` generados.
- El constructor compacto valida sin repetir asignaciones.
- Records para objetos valor, mensajes y DTO; no para entidades mutables ni JPA.
- Una clase sellada fija la lista de subtipos con `permits`; el compilador rechaza el resto.
- Record + sellada modela un conjunto cerrado de casos con sus datos.

## Referencias

- OpenJDK, [JEP 395: Records](https://openjdk.org/jeps/395).
- OpenJDK, [JEP 409: Sealed Classes](https://openjdk.org/jeps/409).
