class Mascota {
    String nombre;
    int hambre = 5;

    Mascota(String nombre) {
        this.nombre = nombre;
    }

    void comer() {
        hambre = hambre - 3;
        if (hambre < 0) {
            hambre = 0;
        }
    }

    void jugar() {
        hambre = hambre + 2;
    }

    String comoEstas() {
        if (hambre > 4) {
            return nombre + " tiene mucha hambre (hambre " + hambre + ")";
        }
        return nombre + " está feliz (hambre " + hambre + ")";
    }
}

void main() {
    var luna = new Mascota("Luna");
    var coco = new Mascota("Coco");

    IO.println(luna.comoEstas());
    luna.comer();
    IO.println(luna.comoEstas());
    IO.println(coco.comoEstas());

    luna.jugar();
    luna.jugar();
    IO.println(luna.comoEstas());
}
