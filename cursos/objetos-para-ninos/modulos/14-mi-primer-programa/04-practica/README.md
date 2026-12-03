# Práctica: el robot recogedor de estrellas

## Lo que vas a aprender

- **1.4.1** Convertir la historia del robot en moldes, atributos y métodos.
- **1.4.2** Leer el programa completo en Java y en Python.
- **1.4.3** Comprobar el estado de los objetos mientras el programa avanza.

## Qué vas a hacer

Vas a ejecutar el juego de la lección [De la historia al código](/c/objetos-para-ninos/modulo/14-mi-primer-programa/01-de-la-historia-al-codigo): el robot Bip se mueve por un tablero y recoge una estrella.

- 🍪 `Estrella` sabe en qué casilla está y si ya la han recogido.
- 🍪 `Robot` sabe su nombre, su posición y cuántas estrellas lleva. Sabe moverse, recoger y decir dónde está.

## El código

[//]: # (practica:14-robot)

```java pestaña
class Estrella {
    int x;
    int y;
    boolean recogida = false;

    Estrella(int x, int y) {
        this.x = x;
        this.y = y;
    }
}

class Robot {
    String nombre;
    int x = 0;
    int y = 0;
    int estrellas = 0;

    Robot(String nombre) {
        this.nombre = nombre;
    }

    void mover(String direccion) {
        if (direccion.equals("derecha")) {
            x = x + 1;
        } else if (direccion.equals("arriba")) {
            y = y + 1;
        }
    }

    void recoger(Estrella estrella) {
        if (estrella.x == x && estrella.y == y && !estrella.recogida) {
            estrella.recogida = true;
            estrellas = estrellas + 1;
            IO.println(nombre + " recoge una estrella. Lleva " + estrellas);
        } else {
            IO.println(nombre + " no ve ninguna estrella aquí");
        }
    }

    String donde() {
        return nombre + " está en (" + x + ", " + y + ")";
    }
}

void main() {
    var bip = new Robot("Bip");
    var estrella = new Estrella(2, 1);

    bip.mover("derecha");
    bip.recoger(estrella);
    bip.mover("derecha");
    bip.mover("arriba");
    IO.println(bip.donde());
    bip.recoger(estrella);
    bip.recoger(estrella);
}
```

```python pestaña
class Estrella:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.recogida = False


class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.x = 0
        self.y = 0
        self.estrellas = 0

    def mover(self, direccion: str) -> None:
        if direccion == "derecha":
            self.x = self.x + 1
        elif direccion == "arriba":
            self.y = self.y + 1

    def recoger(self, estrella: Estrella) -> None:
        if estrella.x == self.x and estrella.y == self.y and not estrella.recogida:
            estrella.recogida = True
            self.estrellas = self.estrellas + 1
            print(f"{self.nombre} recoge una estrella. Lleva {self.estrellas}")
        else:
            print(f"{self.nombre} no ve ninguna estrella aquí")

    def donde(self) -> str:
        return f"{self.nombre} está en ({self.x}, {self.y})"


bip = Robot("Bip")
estrella = Estrella(2, 1)

bip.mover("derecha")
bip.recoger(estrella)
bip.mover("derecha")
bip.mover("arriba")
print(bip.donde())
bip.recoger(estrella)
bip.recoger(estrella)
```

Salida (la misma en los dos lenguajes):

```text
Bip no ve ninguna estrella aquí
Bip está en (2, 1)
Bip recoge una estrella. Lleva 1
Bip no ve ninguna estrella aquí
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **Primer intento:** Bip está en (1, 0) y la estrella en (2, 1). No coinciden, así que no la ve.
2. **`donde()` como chivato:** muestra la posición de Bip justo antes de recoger. Así sabes que ya está en la casilla buena.
3. **La regla de la estrella:** el tercer intento falla porque la estrella ya está `recogida`. No se puede recoger dos veces.
4. **`else if` y `elif`:** sirven para preguntar otra cosa si la primera pregunta dijo que no. Java escribe `else if` y Python, `elif`.
5. **`&&` y `and`:** en `recoger` se piden tres cosas a la vez: misma `x`, misma `y` y que no esté recogida.

## Retos

1. Añade una segunda estrella en (3, 2) y haz que Bip la recoja.
2. Añade las direcciones `"izquierda"` y `"abajo"`. Pista: restan 1 en lugar de sumar.
3. Crea un segundo robot, Bop, que empiece en (0, 0). ¿Puede recoger una estrella que ya ha recogido Bip?
4. Llama a `bip.mover("Arriba")`, con mayúscula. ¿Se mueve? Usa un mensaje chivato para comprobarlo y arréglalo.

### Preguntas para pensar

1. ¿Por qué `recoger` está en el molde Robot y no en Estrella? *Porque en la historia es el robot quien recoge, y cambia las estrellas que lleva el robot.*
2. ¿Por qué no hay un molde Tablero? *Porque en este juego el tablero no tiene datos ni acciones propias. Basta con las posiciones `x` e `y`.*
