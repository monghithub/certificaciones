# Variables: cajas con nombre

## Lo que vas a aprender

- **1.1.2** Guardar datos en variables.

## Una caja con una etiqueta

Imagina una caja con una etiqueta que dice `puntos`. Dentro guardas un número: 0. Cuando ganas una partida, sacas el 0 y metes un 10.

En programación, esa caja se llama **variable**. Tiene un nombre y guarda un dato que puede cambiar.

```java pestaña
void main() {
    int puntos = 0;
    IO.println(puntos);
    puntos = 10;
    IO.println(puntos);
}
```

```python pestaña
puntos = 0
print(puntos)
puntos = 10
print(puntos)
```

```text
0
10
```

El signo `=` no significa «es igual» como en matemáticas. Significa **«guarda esto en la caja»**: `puntos = 10` mete un 10 en la caja `puntos`.

## Tipos de datos

Hay cajas para números enteros, para textos, para decimales y para «sí o no»:

| Qué guarda | Java | Python |
|---|---|---|
| Un número entero: `10` | `int` | `int` |
| Un texto: `"Lía"` | `String` | `str` |
| Un número con decimales: `1.5` | `double` | `float` |
| Sí o no: `true`, `false` | `boolean` | `bool` (`True`, `False`) |

En Java, la primera vez que usas una caja dices qué tipo de dato guarda: `int puntos = 0;`. A partir de ahí, solo admite ese tipo. En Python no hace falta decirlo.

```java pestaña
void main() {
    String nombre = "Lía";
    int edad = 10;
    double altura = 1.38;
    boolean tieneMascota = true;
    IO.println(nombre + " tiene " + edad + " años");
    IO.println("¿Tiene mascota? " + tieneMascota);
}
```

```python pestaña
nombre = "Lía"
edad = 10
altura = 1.38
tiene_mascota = True
print(nombre + " tiene " + str(edad) + " años")
print("¿Tiene mascota? " + str(tiene_mascota))
```

Salida:

```java pestaña
Lía tiene 10 años
¿Tiene mascota? true
```

```python pestaña
Lía tiene 10 años
¿Tiene mascota? True
```

El signo `+` **pega textos**. Java convierte solo el número en texto al pegarlo. Python, no: tienes que pedírselo con `str(edad)`.

## Cuando la caja no admite el dato

Si en Java intentas meter un texto en una caja de números, se queja antes de empezar:

```text
Main.java:2: error: incompatible types: String cannot be converted to int
    int edad = "diez";
               ^
```

*Incompatible types* significa «tipos que no encajan»: la caja `int` es para números y `"diez"` es un texto.

Python se queja si pegas un texto y un número sin convertirlo:

```text
TypeError: can only concatenate str (not "int") to str
```

Quiere decir «solo puedo pegar textos con textos». La solución es `str(edad)`.

## Nombres de variables

- Usa nombres que digan qué guardan: `puntos`, no `p` ni `x2`.
- Sin espacios ni tildes. En Java, las palabras se juntan con mayúscula: `tieneMascota`. En Python, con guion bajo: `tiene_mascota`.
- Las mayúsculas importan: `Puntos` y `puntos` son dos cajas distintas.

## Para recordar

- Una variable es una caja con nombre que guarda un dato que puede cambiar.
- `=` significa «guarda esto en la caja».
- Los tipos básicos son enteros, textos, decimales y sí o no.
- En Java dices el tipo de la caja (`int`, `String`…); en Python no.
- Para pegar un número a un texto en Python, conviértelo con `str()`.

## Para saber más

- dev.java, [Creating Variables and Naming Them](https://dev.java/learn/language/constructs/basics/variables/) (en inglés).
- Documentación de Python, [An Informal Introduction to Python](https://docs.python.org/3/tutorial/introduction.html) (en inglés).
