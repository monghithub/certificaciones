# Práctica: el equipo de robots

## Lo que vas a aprender

- **2.5.1** Programar las tres relaciones: conoce a, tiene y está hecho de.
- **2.5.2** Comparar el programa con su dibujo.

## Qué vas a hacer

Vas a programar el equipo de robots de la lección [Dibujar moldes](/c/objetos-para-ninos/modulo/25-objetos-que-se-conocen/02-dibujar-moldes):

- 🧱 Cada `Robot` **está hecho de** una `Bateria`, que crea al nacer.
- 🤝 El `Equipo` **conoce a** su `Entrenadora`, que se crea fuera.
- El `Equipo` **tiene** una lista de robots: los puede fichar y despedir.

## El código

[//]: # (practica:25-equipo)

```java pestaña
class Bateria {
    int carga = 100;
}

class Robot {
    String nombre;
    Bateria bateria;

    Robot(String nombre) {
        this.nombre = nombre;
        this.bateria = new Bateria();   // está hecho de: el robot crea su batería
    }
}

class Entrenadora {
    String nombre;

    Entrenadora(String nombre) {
        this.nombre = nombre;
    }
}

class Equipo {
    String nombre;
    Entrenadora entrenadora;                 // conoce a
    List<Robot> robots = new ArrayList<>();  // tiene

    Equipo(String nombre, Entrenadora entrenadora) {
        this.nombre = nombre;
        this.entrenadora = entrenadora;
    }

    void fichar(Robot robot) {
        robots.add(robot);
    }

    void despedir(Robot robot) {
        robots.remove(robot);
    }

    void presentar() {
        IO.println("Equipo " + nombre + ", entrena " + entrenadora.nombre);
        for (Robot robot : robots) {
            IO.println("  " + robot.nombre + " (batería " + robot.bateria.carga + ")");
        }
    }
}

void main() {
    var ana = new Entrenadora("Ana");
    var rayos = new Equipo("Rayos", ana);
    var bip = new Robot("Bip");
    var bop = new Robot("Bop");

    rayos.fichar(bip);
    rayos.fichar(bop);
    rayos.presentar();

    rayos.despedir(bop);
    rayos.presentar();
    IO.println(bop.nombre + " sigue existiendo fuera del equipo");
}
```

```python pestaña
class Bateria:
    def __init__(self) -> None:
        self.carga = 100


class Robot:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        self.bateria = Bateria()   # está hecho de: el robot crea su batería


class Entrenadora:
    def __init__(self, nombre: str) -> None:
        self.nombre = nombre


class Equipo:
    def __init__(self, nombre: str, entrenadora: Entrenadora) -> None:
        self.nombre = nombre
        self.entrenadora = entrenadora       # conoce a
        self.robots: list[Robot] = []        # tiene

    def fichar(self, robot: Robot) -> None:
        self.robots.append(robot)

    def despedir(self, robot: Robot) -> None:
        self.robots.remove(robot)

    def presentar(self) -> None:
        print(f"Equipo {self.nombre}, entrena {self.entrenadora.nombre}")
        for robot in self.robots:
            print(f"  {robot.nombre} (batería {robot.bateria.carga})")


ana = Entrenadora("Ana")
rayos = Equipo("Rayos", ana)
bip = Robot("Bip")
bop = Robot("Bop")

rayos.fichar(bip)
rayos.fichar(bop)
rayos.presentar()

rayos.despedir(bop)
rayos.presentar()
print(f"{bop.nombre} sigue existiendo fuera del equipo")
```

Salida (la misma en los dos lenguajes):

```text
Equipo Rayos, entrena Ana
  Bip (batería 100)
  Bop (batería 100)
Equipo Rayos, entrena Ana
  Bip (batería 100)
Bop sigue existiendo fuera del equipo
```

[//]: # (/practica)

## Ejecutarlo

```bash
java Main.java
python main.py
```

## Qué observar

1. **La batería nace con el robot:** nadie de fuera la crea. Cada robot tiene la suya, con carga 100.
2. **La entrenadora viene de fuera:** se crea antes que el equipo y se le pasa al constructor.
3. **Los robots entran y salen:** Bop sale del equipo, pero sigue existiendo. El equipo solo lo tenía en su lista.

## Retos

1. Crea otro equipo, «Truenos», con la misma entrenadora Ana. ¿Cuántas entrenadoras hay ahora?
2. Ficha a Bop en «Truenos» después de despedirlo de «Rayos».
3. Añade a `Robot` un método `trabajar()` que gaste 30 de batería y llámalo antes de presentar el equipo.
4. Dibuja en un papel el programa con tus emojis. Luego intenta dibujarlo en UML con rombos y líneas.

### Preguntas para pensar

1. ¿Por qué la batería la crea el robot y la entrenadora no la crea el equipo? *Porque la batería es parte del robot. La entrenadora existe por su cuenta y puede entrenar a varios equipos.*
2. Si despides a un robot, ¿desaparece? *No. Sale de la lista del equipo, pero la etiqueta `bop` sigue señalándolo.*
