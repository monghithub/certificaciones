# Que el objeto se presente

## Lo que vas a aprender

- **2.6.2** Hacer que un objeto se presente con un texto útil (`toString`, `__str__`).

## ¿Quién eres?

Si muestras un objeto con `IO.println(bip)` o `print(bip)`, ¿qué sale? Algo así:

```java pestaña
Main$Robot@130f889
```

```python pestaña
<__main__.Robot object at 0x747ce61c0980>
```

Es el nombre del molde y un número raro, que puede cambiar de una ejecución a otra. No dice nada útil: ni su nombre ni su batería.

Ese texto viene de la antepasada `Object` u `object`. Ella regala a todos los objetos una forma de convertirse en texto. Pero no sabe qué es importante de **tu** robot.

## Enseñar al objeto a presentarse

Para que el objeto se presente bien, sobrescribe el método que lo convierte en texto:

- **En Java** se llama `toString()`, «a texto». Lleva `public` y `@Override`, porque sobrescribe el de `Object`.
- **En Python** se llama `__str__`, con dos guiones bajos a cada lado.

```java pestaña
class Robot {
    String nombre;
    int bateria = 100;

    Robot(String nombre) {
        this.nombre = nombre;
    }

    @Override
    public String toString() {
        return "Robot " + nombre + " (batería " + bateria + ")";
    }
}

void main() {
    var bip = new Robot("Bip");
    IO.println(bip);
    IO.println("Hoy juega: " + bip);
}
```

```python pestaña
class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.bateria = 100

    def __str__(self) -> str:
        return f"Robot {self.nombre} (batería {self.bateria})"


bip = Robot("Bip")
print(bip)
print(f"Hoy juega: {bip}")
```

```text
Robot Bip (batería 100)
Hoy juega: Robot Bip (batería 100)
```

Ya no hace falta llamar al método: `println`, `print` y los textos con `+` o `f"…"` lo usan solos cuando necesitan convertir el objeto en texto.

## Los moldes de datos ya se presentan

`record` y `@dataclass` ya traen su propia forma de presentarse, con todos sus datos:

```java pestaña
record Cromo(String dinosaurio, int numero) {
}

void main() {
    IO.println(new Cromo("Diplodocus", 12));
}
```

```python pestaña
from dataclasses import dataclass


@dataclass
class Cromo:
    dinosaurio: str
    numero: int


print(Cromo("Diplodocus", 12))
```

Salida:

```java pestaña
Cromo[dinosaurio=Diplodocus, numero=12]
```

```python pestaña
Cromo(dinosaurio='Diplodocus', numero=12)
```

Cada lenguaje lo escribe a su manera, pero los dos muestran todo lo que sabe el cromo.

## Un buen texto

Un buen texto de presentación es **corto** y dice **lo importante** para reconocer al objeto: su nombre, su estado principal. Te ayudará mucho a buscar fallos, porque un mensaje chivato con `println(bip)` te lo enseña todo de golpe.

## Para recordar

- Sin hacer nada, un objeto se muestra con un texto poco útil, heredado de `Object` u `object`.
- Sobrescribe `toString()` (Java) o `__str__` (Python) para que se presente bien.
- `println`, `print` y los textos con `+` o `f"…"` lo usan solos.
- `record` y `@dataclass` ya se presentan con todos sus datos.

## Para saber más

- Documentación de Java, [Object.toString](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html#toString()) (en inglés).
- Documentación de Python, [object.\_\_str\_\_](https://docs.python.org/3/reference/datamodel.html#object.__str__) (en inglés).
