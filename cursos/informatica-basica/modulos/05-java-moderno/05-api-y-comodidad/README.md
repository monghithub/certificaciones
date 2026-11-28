# API y comodidad

## Objetivos de aprendizaje

- **5.1** Usar `var` y bloques de texto con criterio.
- **5.2** Usar las colecciones secuenciadas.
- **5.3** Agrupar elementos de un stream con gatherers.
- **5.4** Validar argumentos antes de llamar al constructor de la superclase.

## var

`var` (JEP 286, Java 10) deduce el tipo de una variable local a partir de su valor inicial: `var pagos = new ArrayList<Pago>();`. Úsalo cuando el tipo es evidente en la misma línea; evítalo cuando oculta información (`var x = servicio.procesar();` no dice qué es `x`). Solo vale para variables locales, no para campos ni parámetros.

## Bloques de texto

Un **bloque de texto** (JEP 378, Java 15) escribe cadenas de varias líneas sin concatenaciones ni `\n`:

```java
String json = """
        {"pedido": 42,
         "estado": "PAGADO"}
        """;
```

La sangría común se elimina, según la posición de las comillas de cierre. Útil para JSON, SQL o HTML en pruebas y consultas.

## Colecciones secuenciadas

Antes, obtener el último elemento dependía del tipo: `lista.get(lista.size() - 1)`, `deque.getLast()`, `sortedSet.last()`. Las **colecciones secuenciadas** (JEP 431, Java 21) unifican el acceso a las colecciones con orden:

```java
List<String> etapas = new ArrayList<>(List.of("creado", "pagado", "enviado"));
etapas.getFirst();   // "creado"
etapas.getLast();    // "enviado"
etapas.reversed();   // [enviado, pagado, creado]  (una vista, no una copia)
```

También ofrecen `addFirst`, `addLast`, `removeFirst` y `removeLast`, en `List`, `Deque`, `LinkedHashSet` o `LinkedHashMap` (en los mapas, `firstEntry` y similares).

## Stream gatherers

Los **gatherers** (JEP 485, Java 24) añaden operaciones intermedias personalizadas a los streams. `Gatherers` trae algunas ya hechas:

```java
IntStream.rangeClosed(1, 7).boxed()
        .gather(Gatherers.windowFixed(3))
        .toList();   // [[1, 2, 3], [4, 5, 6], [7]]
```

`windowFixed` agrupa en bloques de tamaño fijo (el último puede ser menor): útil para procesar por lotes. Hay otros, como `windowSliding` (ventanas que se solapan) o `scan` (acumulados).

## Cuerpos de constructor flexibles

Antes, `super(...)` tenía que ser la **primera** sentencia del constructor, así que validar un argumento antes exigía trucos con métodos estáticos. Con el JEP 513 (Java 25) se pueden poner sentencias antes, siempre que no usen `this`:

```java
static class Cliente extends Base {
    Cliente(String nombre) {
        if (nombre == null || nombre.isBlank()) throw new IllegalArgumentException("Nombre vacío");
        super(nombre.strip());
    }
}
// new Cliente("  Ana ").nombre → "Ana"; new Cliente(" ") → IllegalArgumentException
```

## Importar un módulo entero

El JEP 511 (Java 25) permite `import module java.base;` para importar de golpe todos los paquetes que exporta un módulo. Es cómodo en *scripts* y ejemplos; en una aplicación, las importaciones explícitas siguen dejando más claro qué se usa.

## Puntos clave

- `var` cuando el tipo es evidente; nunca cuando lo oculta.
- Los bloques de texto escriben JSON o SQL de varias líneas sin concatenar.
- `getFirst`, `getLast` y `reversed` funcionan igual en las colecciones con orden (Java 21).
- `Gatherers.windowFixed` agrupa un stream en lotes (Java 24).
- En Java 25 se puede validar antes de `super(...)` e importar módulos completos.

## Referencias

- OpenJDK, [JEP 286](https://openjdk.org/jeps/286), [JEP 378](https://openjdk.org/jeps/378), [JEP 431](https://openjdk.org/jeps/431).
- OpenJDK, [JEP 485: Stream Gatherers](https://openjdk.org/jeps/485).
- OpenJDK, [JEP 513: Flexible Constructor Bodies](https://openjdk.org/jeps/513) y [JEP 511: Module Import Declarations](https://openjdk.org/jeps/511).
