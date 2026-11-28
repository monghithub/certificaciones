# Coincidencia de patrones

## Objetivos de aprendizaje

- **3.1** Usar `instanceof` con patrón para comprobar y convertir en un paso.
- **3.2** Escribir expresiones switch con patrones de tipo, de record y guardas.
- **3.3** Aprovechar la exhaustividad con tipos sellados.
- **3.4** Usar `_` para lo que no se necesita.

## instanceof con patrón

Antes había que comprobar el tipo y luego convertir. Con el JEP 394 (Java 16), el patrón declara la variable:

```java
static int longitud(Object o) {
    if (o instanceof String s && !s.isBlank()) return s.length();
    return 0;
}
// longitud("hola") → 4, longitud("   ") → 0, longitud(42) → 0
```

La variable `s` solo existe donde el patrón se cumple, incluso en el resto de la condición con `&&`.

## switch con patrones

Las **expresiones switch** (JEP 361, Java 14) devuelven un valor, usan `case … ->` y no tienen caídas entre casos. Con los **patrones en switch** (JEP 441) y los **patrones de record** (JEP 440), ambos de Java 21, cada caso comprueba el tipo y **descompone** el record:

```java
static String describir(Pago pago) {
    return switch (pago) {
        case Tarjeta(var numero, var importe) when importe.centimos() > 100_000 -> "Tarjeta con importe alto";
        case Tarjeta(var numero, var _) -> "Tarjeta acabada en " + numero.substring(numero.length() - 4);
        case Transferencia t -> "Transferencia a " + t.iban();
        case Bizum(var telefono, var _) -> "Bizum a " + telefono;
    };
}
```

Salida con cuatro pagos de prueba:

```text
Tarjeta acabada en 1111
Tarjeta con importe alto
Transferencia a ES9121000418450200051332
Bizum a 600123123
```

- `when` añade una **guarda**: el caso solo se elige si la condición es cierta. Los casos se prueban **en orden**, así que el más específico va primero.
- `case Transferencia t` es un patrón de tipo; `case Bizum(var telefono, var _)` es un patrón de record.

## Exhaustividad

`Pago` es sellado, así que el compilador sabe que solo hay tres casos y **no hace falta `default`**. Si falta uno, no compila. Al quitar el caso `Bizum`:

```text
error: the switch expression does not cover all possible input values
```

Es una gran ventaja frente a `default`: al añadir un nuevo tipo de pago, el compilador señala **cada switch** que hay que actualizar. Con un `default`, el caso nuevo caería en él sin avisar.

## Variables sin nombre

Con el JEP 456 (Java 22), `_` indica una variable o un componente que **no se usa**: `case Bizum(var telefono, var _)` deja claro que el importe no importa en ese caso. También sirve en `catch (Exception _)` o en lambdas.

## Puntos clave

- `instanceof` con patrón comprueba y convierte en un paso.
- Las expresiones switch devuelven valor, usan `->` y no tienen caídas.
- Los patrones de tipo y de record descomponen los datos; `when` añade guardas y el orden importa.
- Con tipos sellados, el switch es exhaustivo sin `default`, y el compilador avisa de los casos que faltan.
- `_` marca lo que no se usa.

## Referencias

- OpenJDK, [JEP 394: Pattern Matching for instanceof](https://openjdk.org/jeps/394).
- OpenJDK, [JEP 361: Switch Expressions](https://openjdk.org/jeps/361).
- OpenJDK, [JEP 441: Pattern Matching for switch](https://openjdk.org/jeps/441) y [JEP 440: Record Patterns](https://openjdk.org/jeps/440).
- OpenJDK, [JEP 456: Unnamed Variables & Patterns](https://openjdk.org/jeps/456).
