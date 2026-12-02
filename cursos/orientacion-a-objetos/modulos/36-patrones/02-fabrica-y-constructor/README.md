# Fábrica y constructor

## Objetivos de aprendizaje

- **3.6.2** Aplicar los patrones fábrica y constructor.

## Fábrica

**Problema:** qué clase concreta crear depende de datos (una configuración, el nombre de una campaña), y no quieres repartir `new` y `if` por el código.

**Solución:** un objeto o método que **decide qué crear**. Quien pide el objeto solo conoce la interfaz.

```java pestaña
class FabricaDeDescuentos {
    private static final Map<String, Supplier<Descuento>> CAMPANAS = Map.of(
            "ninguna", SinDescuento::new,
            "rebajas", () -> new Porcentaje(20));

    static Descuento para(String campana) {
        Supplier<Descuento> s = CAMPANAS.get(campana);
        if (s == null) {
            throw new IllegalArgumentException("campaña desconocida: " + campana);
        }
        return s.get();
    }
}
```

```python pestaña
CAMPANAS: dict[str, Callable[[], Descuento]] = {
    "ninguna": SinDescuento,
    "rebajas": lambda: Porcentaje(20),
}

def descuento_para(campana: str) -> Descuento:
    try:
        return CAMPANAS[campana]()
    except KeyError:
        raise ValueError(f"campaña desconocida: {campana}") from None
```

Añadir una campaña es añadir una entrada al mapa. Los métodos estáticos y de clase de fábrica (`Dinero.euros(5)`, nivel Básico) son la versión más sencilla de la misma idea.

## Constructor (*builder*)

**Problema:** un objeto con muchos datos, varios opcionales, se construye con constructores ilegibles: `new Correo("ana@…", "Factura", "", true, false, null)`.

**Solución:** un objeto auxiliar que recibe los datos uno a uno, con nombre, y al final construye el objeto ya validado:

```java pestaña
Correo correo = Correo.para("ana@ejemplo.org")
        .asunto("Factura")
        .urgente()
        .construir();                // valida y crea; el Correo es inmutable
```

```python pestaña
# Python tiene argumentos con nombre y valores por defecto: casi nunca hace falta el patrón
correo = Correo(para="ana@ejemplo.org", asunto="Factura", urgente=True)
```

Las dos versiones, ejecutadas al preparar la lección, imprimen `[URGENTE] ana@ejemplo.org: Factura`. En Java el constructor es una clase anidada con un método por dato que devuelve `this` (para encadenar) y un `construir()` que valida. En Python, los **argumentos con nombre** resuelven el mismo problema sin patrón; una `dataclass(frozen=True)` con valores por defecto es lo idiomático.

## Puntos clave

- Fábrica: aparta la decisión de qué clase crear; quien pide el objeto solo conoce la interfaz.
- Un mapa de nombres a constructores es una fábrica sencilla y fácil de ampliar.
- Constructor (*builder*): datos uno a uno, con nombre, y un `construir()` que valida y crea un objeto inmutable.
- En Python, los argumentos con nombre y los valores por defecto hacen innecesario el constructor casi siempre.

## Referencias

- En «Informática Básica»: [Patrones creacionales](/c/informatica-basica/modulo/02-patrones-de-diseno/02-creacionales).
- Oracle, [`java.util.function.Supplier`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Supplier.html) (Java 25).
- Documentación de Python, [Keyword Arguments](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments).
