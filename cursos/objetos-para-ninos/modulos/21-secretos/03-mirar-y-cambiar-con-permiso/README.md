# Mirar y cambiar con permiso

## Lo que vas a aprender

- **2.1.3** Dar métodos para mirar y cambiar con permiso.

## La ventanita de la hucha

Algunas huchas tienen una **ventanita**: puedes ver cuántas monedas hay, pero no meter la mano. Con los objetos se hace igual: el atributo sigue en secreto 🔒, pero un método te deja **mirarlo**.

- Un método para mirar se llama *getter*, del inglés *get*, «obtener». En Java se suele llamar `getMonedas()`.
- Un método para cambiar se llama *setter*, del inglés *set*, «poner». En Java se suele llamar `setNombre(...)`.

## Cambiar con permiso

Un setter no es una puerta abierta: **comprueba** que el valor nuevo cumple las reglas antes de guardarlo.

```java pestaña
class Robot {
    private String nombre;

    Robot(String nombre) {
        this.nombre = nombre;
    }

    String getNombre() {
        return nombre;
    }

    void setNombre(String nuevo) {
        if (nuevo.isEmpty()) {
            IO.println("¡Ups! Un robot no puede quedarse sin nombre");
        } else {
            nombre = nuevo;
        }
    }
}

void main() {
    var robot = new Robot("Bip");
    robot.setNombre("");
    robot.setNombre("Bip-2");
    IO.println(robot.getNombre());
}
```

```python pestaña
class Robot:
    def __init__(self, nombre: str) -> None:
        self._nombre = nombre

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo: str) -> None:
        if nuevo == "":
            print("¡Ups! Un robot no puede quedarse sin nombre")
        else:
            self._nombre = nuevo


robot = Robot("Bip")
robot.nombre = ""
robot.nombre = "Bip-2"
print(robot.nombre)
```

```text
¡Ups! Un robot no puede quedarse sin nombre
Bip-2
```

## Las propiedades de Python

En Python ha aparecido algo nuevo: `@property`. Hace que un método se use **como si fuera un atributo**, sin paréntesis: `robot.nombre`. Por dentro, Python llama al método, que puede comprobar lo que quiera.

- `@property` encima de un método lo convierte en la ventanita para **mirar**.
- `@nombre.setter` encima de otro método con el mismo nombre lo convierte en la forma de **cambiar con permiso**.

Si solo pones `@property`, el atributo se puede mirar pero no cambiar. Python se queja si lo intentas:

```text
AttributeError: property 'monedas' of 'Hucha' object has no setter
```

Quiere decir: «la propiedad `monedas` no tiene forma de cambiarse».

## No pongas botones de más

No hace falta un getter y un setter para cada atributo. Pregúntate:

| Pregunta | Si la respuesta es no… |
|---|---|
| ¿Alguien de fuera necesita verlo? | No pongas getter |
| ¿Tiene sentido cambiarlo desde fuera? | No pongas setter |

Por ejemplo, las monedas de la hucha no tienen setter: se cambian con `meter` y `sacar`, que son acciones con sentido. Un `setMonedas(1000)` sería como volver a abrir la tapa.

## Para recordar

- Un getter deja mirar un atributo secreto; un setter deja cambiarlo con permiso.
- El setter comprueba las reglas antes de guardar.
- En Python, `@property` y `@nombre.setter` hacen lo mismo con aspecto de atributo.
- Pon solo los getters y setters que hagan falta; muchas veces es mejor una acción con sentido, como `meter`.

## Para saber más

- Documentación de Python, [property](https://docs.python.org/3/builtins/functions.html#property) (en inglés).
- dev.java, [Defining Methods](https://dev.java/learn/language/oop/classes-objects/defining-methods/) (en inglés).
