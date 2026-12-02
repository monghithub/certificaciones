class Cuenta {
    private final String titular;
    private int saldo; // en céntimos, para no arrastrar errores de redondeo

    Cuenta(String titular, int saldoInicial) {
        this.titular = titular;
        this.saldo = saldoInicial;
    }

    Cuenta(String titular) {
        this(titular, 0); // un constructor llama a otro
    }

    void ingresar(int cantidad) {
        saldo += cantidad;
    }

    boolean retirar(int cantidad) {
        if (cantidad > saldo) {
            return false;
        }
        saldo -= cantidad;
        return true;
    }

    String describir() {
        return titular + " tiene " + saldo + " céntimos";
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta ana = new Cuenta("Ana", 5000);
        Cuenta luis = new Cuenta("Luis");

        ana.ingresar(1500);
        System.out.println("¿Retira 10000? " + (ana.retirar(10000) ? "sí" : "no"));
        System.out.println(ana.describir());
        System.out.println(luis.describir());

        Cuenta otraVariable = ana;   // copia la referencia, no la cuenta
        otraVariable.ingresar(500);
        System.out.println(ana.describir());
        System.out.println("¿Mismo objeto? " + (otraVariable == ana ? "sí" : "no"));

        Cuenta sinCuenta = null;
        try {
            sinCuenta.ingresar(100);
        } catch (NullPointerException e) {
            System.out.println("Error: no hay ninguna cuenta a la que enviar el mensaje");
        }
    }
}
