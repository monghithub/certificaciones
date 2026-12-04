# Genéricos en Java

## Objetivos de aprendizaje

- **3.5.1** Definir clases y métodos genéricos en Java.

## El problema

Una pila que guarda `Object` sirve para todo, pero obliga a convertir al sacar y no impide meter cosas equivocadas: el error aparece al ejecutar, lejos de donde se cometió. Los **genéricos** añaden **parámetros de tipo**: la pila se escribe una vez para cualquier tipo `T` y el compilador comprueba cada uso.

```java
class Pila<T> {                                // T: parámetro de tipo
    private final List<T> elementos = new ArrayList<>();

    void apilar(T elemento) {
        elementos.add(elemento);
    }

    T desapilar() {
        if (elementos.isEmpty()) {
            throw new NoSuchElementException("pila vacía");
        }
        return elementos.remove(elementos.size() - 1);
    }
}

Pila<String> pila = new Pila<>();              // <>: el compilador deduce String
pila.apilar("a");
String cima = pila.desapilar();                // sin conversión
// pila.apilar(3);  no compila
```

## Métodos genéricos

Un método puede declarar sus propios parámetros de tipo, delante del tipo de retorno:

```java
static <T> T primero(List<T> valores) {
    return valores.get(0);
}

String s = primero(List.of("a", "b"));         // T = String, deducido
```

## Reglas que conviene saber

| Regla | Ejemplo | Error real (Java 25) |
|---|---|---|
| Los parámetros de tipo son clases, no primitivos | `List<int>` | `unexpected type`; usa `List<Integer>` (el lenguaje convierte con *autoboxing*) |
| El compilador comprueba cada uso | `List<String> s; s.add(3)` | `no suitable method found for add(int)` |
| No se puede crear un `T` | `new T()` | `unexpected type`; pide una fábrica (`Supplier<T>`) |

Convención de nombres: una letra mayúscula (`T` de tipo, `E` de elemento, `K` y `V` de clave y valor).

## Puntos clave

- Los genéricos añaden parámetros de tipo a clases y métodos: se escriben una vez y el compilador comprueba cada uso.
- `Pila<String>` impide apilar un número y devuelve `String` sin conversiones.
- `<>` (diamante) deja que el compilador deduzca el tipo.
- Los métodos genéricos declaran su parámetro de tipo delante del retorno: `static <T> T primero(List<T>)`.
- No se admiten primitivos (`List<int>`) ni `new T()`.

## Referencias

- dev.java, [Generics](https://dev.java/learn/language/fp/generics/).
