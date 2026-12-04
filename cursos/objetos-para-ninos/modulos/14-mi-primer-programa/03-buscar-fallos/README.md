# Buscar fallos mirando dentro de los objetos

## Lo que vas a aprender

- **1.4.3** Buscar fallos mirando dentro de los objetos.

## Un fallo que no da error

A veces el programa no se queja, pero no hace lo que querías. Mira este robot: le pedimos que se mueva a la derecha, pero sigue en el sitio.

```java pestaña
class Robot {
    String nombre;
    int x = 0;

    Robot(String nombre) {
        this.nombre = nombre;
    }

    void mover(String direccion) {
        if (direccion.equals("derecha")) {
            x = x + 1;
        }
    }
}

void main() {
    var bip = new Robot("Bip");
    bip.mover("Derecha");
    IO.println(bip.nombre + " está en x = " + bip.x);
}
```

```python pestaña
class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.x = 0

    def mover(self, direccion: str) -> None:
        if direccion == "derecha":
            self.x = self.x + 1


bip = Robot("Bip")
bip.mover("Derecha")
print(f"{bip.nombre} está en x = {bip.x}")
```

```text
Bip está en x = 0
```

¿Has visto el fallo? Si no, no pasa nada: vamos a buscarlo como lo hacen los programadores.

## Paso 1: mensajes chivatos

Un **mensaje chivato** es un `println` o un `print` que pones un momento para ver qué pasa por dentro. Ponlo al principio del método sospechoso y muestra lo que recibe y cómo está el objeto:

```java pestaña
class Robot {
    String nombre;
    int x = 0;

    Robot(String nombre) {
        this.nombre = nombre;
    }

    void mover(String direccion) {
        IO.println("[chivato] mover recibe «" + direccion + "», x = " + x);
        if (direccion.equals("derecha")) {
            x = x + 1;
        }
    }
}

void main() {
    var bip = new Robot("Bip");
    bip.mover("Derecha");
    IO.println(bip.nombre + " está en x = " + bip.x);
}
```

```python pestaña
class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.x = 0

    def mover(self, direccion: str) -> None:
        print(f"[chivato] mover recibe «{direccion}», x = {self.x}")
        if direccion == "derecha":
            self.x = self.x + 1


bip = Robot("Bip")
bip.mover("Derecha")
print(f"{bip.nombre} está en x = {bip.x}")
```

```text
[chivato] mover recibe «Derecha», x = 0
Bip está en x = 0
```

¡Ahí está! El método recibe `"Derecha"`, con **D mayúscula**, pero pregunta por `"derecha"`, con minúscula. Para el ordenador son textos distintos, así que el `if` dice que no.

## Paso 2: arreglarlo y quitar el chivato

Hay dos arreglos posibles:

- Escribir bien la orden: `bip.mover("derecha")`.
- Hacer que el robot entienda las dos formas. En Java, `direccion.equalsIgnoreCase("derecha")` compara sin fijarse en mayúsculas. En Python, `direccion.lower() == "derecha"` pasa el texto a minúsculas antes de comparar.

Cuando lo hayas arreglado, **borra el chivato**. Si no, tu programa irá llenando la pantalla de mensajes que ya no necesitas.

## Mirar todo el objeto de una vez

En Python, `vars(bip)` muestra todos los atributos del objeto de golpe:

```python
print(vars(bip))    # {'nombre': 'Bip', 'x': 0}
```

En Java no hay algo tan corto. Lo más fácil es escribir un método `describir()` que muestre todos los atributos. Es lo que hace `donde()` en el robot de la práctica.

## El depurador

Los editores de código tienen una herramienta llamada **depurador** (*debugger*, en inglés). Te deja parar el programa en una línea y mirar dentro de cada objeto sin escribir chivatos. Cuando tengas soltura, pide a un adulto que te enseñe a usar el de tu editor.

## Para recordar

- Hay fallos que no dan error: el programa funciona, pero no hace lo que querías.
- Un mensaje chivato muestra qué recibe un método y cómo está el objeto.
- Para el ordenador, `"Derecha"` y `"derecha"` son textos distintos.
- Cuando encuentres el fallo, arréglalo y borra el chivato.
- `vars(objeto)` en Python muestra todos sus atributos.

## Para saber más

- Documentación de Python, [vars()](https://docs.python.org/3/builtins/functions.html#vars) (en inglés).
- Documentación de Java, [String.equalsIgnoreCase](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html#equalsIgnoreCase(java.lang.String)) (en inglés).
