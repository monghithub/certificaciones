# Sustitución de Liskov

## Objetivos de aprendizaje

- **3.1** Enunciar el principio de sustitución de Liskov y su origen.
- **3.2** Explicar por qué el cuadrado que hereda de rectángulo lo incumple.
- **3.3** Aplicar las reglas de precondiciones y postcondiciones a un subtipo.

## El principio

Barbara Liskov lo presentó en 1987, en la conferencia *Data abstraction and hierarchy*, y lo formalizó con Jeannette Wing en 1994. En palabras sencillas: **si S es un subtipo de T, cualquier propiedad que se pueda demostrar de los objetos de T debe cumplirse también para los de S**. Es decir, un código que funciona con un `T` debe seguir funcionando si recibe un `S`.

Es un principio **de comportamiento**, no de sintaxis. El compilador comprueba que `Cuadrado` tiene los métodos de `Rectangulo`; no comprueba que se comporte como uno.

## El ejemplo clásico: cuadrado y rectángulo

En geometría, un cuadrado **es un** rectángulo. En código:

```java
static class Rectangulo {
    protected int ancho, alto;
    void setAncho(int a) { ancho = a; }
    void setAlto(int a) { alto = a; }
    int area() { return ancho * alto; }
}

static class Cuadrado extends Rectangulo {
    @Override void setAncho(int a) { ancho = a; alto = a; }
    @Override void setAlto(int a) { ancho = a; alto = a; }
}

static int probar(Rectangulo r) {
    r.setAncho(5);
    r.setAlto(4);
    return r.area();
}
```

`probar(new Rectangulo())` devuelve 20, como espera quien escribió `probar`. `probar(new Cuadrado())` devuelve **16**: al fijar el alto, el cuadrado cambia también el ancho. El código cliente asumía algo razonable de un rectángulo («cambiar el alto no cambia el ancho») que el subtipo no respeta. **El subtipo no es sustituible.**

La moraleja no es que la geometría esté mal, sino que **la relación «es un» del mundo real no garantiza un subtipo correcto**. Lo que importa es el comportamiento que esperan los clientes. Soluciones habituales: que ambos implementen una interfaz `Figura` con `area()` sin heredar uno del otro, o hacerlos inmutables (sin *setters*, un cuadrado sí es un rectángulo válido).

## Reglas para un subtipo correcto

| Regla | Qué significa | Ejemplo de incumplimiento |
|---|---|---|
| **Precondiciones no más fuertes** | El subtipo no puede exigir más que el tipo base | La base acepta cualquier importe positivo; el subtipo rechaza los mayores de 1000 |
| **Postcondiciones no más débiles** | El subtipo debe garantizar al menos lo mismo | La base garantiza devolver una lista ordenada; el subtipo la devuelve sin ordenar |
| **Invariantes conservados** | Lo que siempre es cierto en la base sigue siéndolo | El ancho y el alto son independientes en el rectángulo, pero no en el cuadrado |
| **Sin excepciones nuevas inesperadas** | No lanza errores que el cliente de la base no espera | Un subtipo que lanza `UnsupportedOperationException` en un método de la base |

### Un caso real en Java

`List.of(1, 2)` devuelve una lista **inmutable**: llamar a `add` lanza `UnsupportedOperationException`. La documentación de `java.util.List` declara `add` como operación **opcional**, así que el contrato del tipo base ya avisa de que puede fallar: no es una violación formal. Pero muestra el coste del diseño: quien recibe un `List` no sabe si puede añadir elementos sin mirar de dónde viene. Por eso conviene que los contratos digan claramente lo que garantizan.

## Cómo detectarlo

- Comprobaciones de tipo en el cliente: `if (figura instanceof Cuadrado) …`. Si hay que preguntar el tipo concreto, el subtipo no es sustituible.
- Métodos sobrescritos que no hacen nada o lanzan «no soportado».
- Pruebas escritas para el tipo base que fallan con el subtipo.

## Puntos clave

- Liskov lo presentó en 1987 y lo formalizó con Wing en 1994.
- Un subtipo debe poder usarse donde se espera el tipo base sin romper el programa.
- Es un principio de comportamiento: el compilador no lo comprueba.
- «Es un» en el mundo real no basta; importa lo que esperan los clientes.
- Un subtipo no endurece precondiciones, no debilita postcondiciones y conserva los invariantes.
- `instanceof` en el cliente y métodos que lanzan «no soportado» son señales de alarma.

## Referencias

- Wikipedia, [Liskov substitution principle](https://en.wikipedia.org/wiki/Liskov_substitution_principle).
- Documentación de Java, [interfaz `List`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/List.html) (operaciones opcionales y listas inmodificables).
