class Lampara {
    private final String lugar;
    private boolean encendida = false;

    Lampara(String lugar) {
        this.lugar = lugar;
    }

    void encender() {
        encendida = true;
    }

    void apagar() {
        encendida = false;
    }

    boolean estaEncendida() {
        return encendida;
    }

    String describir() {
        return lugar + ": " + (encendida ? "encendida" : "apagada");
    }
}

class Interruptor {
    private final Lampara lampara;

    Interruptor(Lampara lampara) {
        this.lampara = lampara;
    }

    void pulsar() {
        if (lampara.estaEncendida()) {
            lampara.apagar();
        } else {
            lampara.encender();
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Lampara cocina = new Lampara("cocina");
        Lampara salon = new Lampara("salón");
        Interruptor interruptor = new Interruptor(cocina);

        interruptor.pulsar();
        System.out.println(cocina.describir());
        System.out.println(salon.describir());
        interruptor.pulsar();
        System.out.println(cocina.describir());
    }
}
