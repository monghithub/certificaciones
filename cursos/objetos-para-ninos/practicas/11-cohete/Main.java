void saludar(String nombre) {
    IO.println("¡Hola, " + nombre + "! Despegamos.");
}

void main() {
    saludar("Lía");

    int cuenta = 3;
    while (cuenta > 0) {
        IO.println("Cuenta atrás: " + cuenta);
        cuenta = cuenta - 1;
    }

    for (int planeta = 1; planeta <= 3; planeta++) {
        if (planeta == 2) {
            IO.println("Planeta " + planeta + ": ¡aquí hay agua!");
        } else {
            IO.println("Planeta " + planeta + ": solo rocas");
        }
    }
    IO.println("¡Misión cumplida!");
}
