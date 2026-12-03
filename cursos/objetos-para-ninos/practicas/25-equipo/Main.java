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
