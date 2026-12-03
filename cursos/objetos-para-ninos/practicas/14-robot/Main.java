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
