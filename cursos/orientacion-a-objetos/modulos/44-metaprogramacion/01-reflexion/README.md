# Reflexión en Java

## Objetivos de aprendizaje

- **4.4.1** Usar la reflexión de Java y valorar sus riesgos.

## El programa se mira a sí mismo

La **reflexión** permite inspeccionar y usar **al ejecutar** las clases, campos, métodos y constructores de un programa, sin conocerlos al compilar. Es la base de muchos marcos: inyección de dependencias, serialización a JSON, mapeo a bases de datos y las propias herramientas de pruebas (JUnit encuentra los métodos `@Test` por reflexión).

```java
static String aCsv(Object objeto) throws IllegalAccessException {
    List<String> partes = new ArrayList<>();
    Field[] campos = objeto.getClass().getDeclaredFields();
    Arrays.sort(campos, Comparator.comparing(Field::getName));
    for (Field campo : campos) {
        Columna c = campo.getAnnotation(Columna.class);
        if (c != null) {
            campo.setAccessible(true);                 // salta el private
            partes.add(c.nombre() + "=" + campo.get(objeto));
        }
    }
    return String.join(";", partes);
}

Method m = Cliente.class.getMethod("saludo");        // un método por su nombre
m.invoke(ana);                                       // "Hola, Ana Pérez"
```

| Clase de `java.lang.reflect` | Para |
|---|---|
| `Class<?>` (`objeto.getClass()`, `Cliente.class`) | Punto de entrada: nombre, superclase, interfaces, miembros |
| `Field` | Leer y escribir campos |
| `Method` | Llamar a métodos |
| `Constructor` | Crear instancias |

## Riesgos

- **Rompe la encapsulación:** `setAccessible(true)` lee campos `private`. El código depende de detalles internos que nadie prometió.
- **Sin comprobación de tipos:** los errores (nombre mal escrito, tipo equivocado) aparecen al ejecutar, como excepciones.
- **Orden no garantizado:** la documentación de `getDeclaredFields` dice que el resultado no está ordenado; por eso la práctica ordena los campos.
- **Más lenta** que una llamada directa y opaca para las herramientas: un renombrado automático no encuentra `getMethod("saludo")`.
- **Límites del sistema de módulos:** desde Java 17 no se pueden abrir los internos del JDK. Comprobado en Java 25: `String.class.getDeclaredField("value").setAccessible(true)` lanza `InaccessibleObjectException`.

## Cuándo sí

Para escribir **código genérico** que trabaja con clases que no conoce: un marco, una biblioteca de serialización, una herramienta. En el código de aplicación, si conoces la clase, llama a sus métodos.

## Puntos clave

- La reflexión inspecciona y usa al ejecutar clases, campos y métodos que no se conocen al compilar.
- Es la base de marcos de inyección, serialización y pruebas.
- Rompe la encapsulación, pierde la comprobación de tipos y es más lenta.
- El orden de `getDeclaredFields` no está garantizado.
- Desde Java 17, los internos del JDK están cerrados a la reflexión.

## Referencias

- Oracle, [`java.lang.reflect`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/package-summary.html) (Java 25).
- OpenJDK, [JEP 403: Strongly Encapsulate JDK Internals](https://openjdk.org/jeps/403).
