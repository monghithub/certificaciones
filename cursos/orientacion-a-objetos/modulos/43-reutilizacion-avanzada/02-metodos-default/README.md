# Métodos default

## Objetivos de aprendizaje

- **4.3.2** Usar métodos por defecto en interfaces de Java y resolver sus conflictos.

## Interfaces con código

Desde Java 8, una interfaz puede incluir **métodos `default`**, con cuerpo. Se añadieron para poder **ampliar interfaces** existentes (como `List.sort` o `Iterable.forEach`) sin romper las miles de clases que ya las implementaban.

```java
interface Registrable {
    default String etiqueta() {
        return "registrable";
    }

    default List<String> registro() {          // usa otro método de la interfaz
        return List.of("registrado como " + etiqueta());
    }
}
```

Una interfaz sigue sin tener **estado de instancia**: los `default` solo pueden usar otros métodos de la interfaz. Eso evita la mayor parte de los problemas del diamante.

## El conflicto y cómo se resuelve

Si una clase implementa dos interfaces con el **mismo método `default`**, Java no elige por ti:

```text
error: types Registrable and Exportable are incompatible;
```

La clase está obligada a sobrescribir el método, y puede reutilizar uno, otro o los dos con `Interfaz.super.metodo()`:

```java
class Informe implements Registrable, Exportable {
    @Override
    public String etiqueta() {
        return Registrable.super.etiqueta() + "+" + Exportable.super.etiqueta();
    }
}
// new Informe().etiqueta() → registrable+exportable
// new Informe().registro() → [registrado como registrable+exportable]
```

Reglas de prioridad cuando no hay conflicto:

1. **Gana la clase:** un método de una superclase (o de la propia clase) tiene prioridad sobre cualquier `default`.
2. **Gana la interfaz más específica:** si una interfaz hereda de otra y las dos definen el método, gana la hija.
3. **Si queda ambigüedad**, la clase debe resolverla.

## Con moderación

Los `default` son útiles para métodos de conveniencia construidos sobre los abstractos (`registro()` sobre `etiqueta()`). Usarlos para convertir interfaces en clases con mucho comportamiento reintroduce la fragilidad de la herencia.

## Puntos clave

- Un método `default` es un método con cuerpo en una interfaz (Java 8+).
- Se crearon para ampliar interfaces sin romper a quien ya las implementaba.
- Las interfaces no tienen estado de instancia; los `default` se apoyan en otros métodos de la interfaz.
- Si una clase hereda el mismo `default` de dos interfaces, debe sobrescribirlo; puede llamar a `Interfaz.super.metodo()`.
- Prioridad: la clase gana a la interfaz y la interfaz más específica gana a la general.

## Referencias

- Oracle, [Default Methods](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html).
- dev.java, [Interfaces](https://dev.java/learn/language/oop/interfaces/).
