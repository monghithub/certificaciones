class Hucha {
    private String duena;
    private int monedas = 0;

    Hucha(String duena) {
        this.duena = duena;
    }

    void meter(int cantidad) {
        if (cantidad > 0) {
            monedas = monedas + cantidad;
        } else {
            IO.println("¡Ups! Solo se pueden meter monedas de verdad");
        }
    }

    void sacar(int cantidad) {
        if (cantidad <= monedas) {
            monedas = monedas - cantidad;
        } else {
            IO.println("¡Ups! " + duena + " solo tiene " + monedas + " monedas");
        }
    }

    int getMonedas() {
        return monedas;
    }
}
