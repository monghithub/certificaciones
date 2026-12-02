// Excepción propia del dominio: comprobada, porque quien retira debe decidir qué hacer
class SaldoInsuficienteException extends Exception {
    private final int falta;

    SaldoInsuficienteException(int falta) {
        super("faltan " + falta + " céntimos");
        this.falta = falta;
    }

    int falta() {
        return falta;
    }
}

class Cuenta {
    private int saldo;

    Cuenta(int saldo) {
        this.saldo = saldo;
    }

    void retirar(int cantidad) throws SaldoInsuficienteException {
        if (cantidad <= 0) {
            throw new IllegalArgumentException("cantidad no válida: " + cantidad); // error de programación
        }
        if (cantidad > saldo) {
            throw new SaldoInsuficienteException(cantidad - saldo);
        }
        saldo -= cantidad;
    }
}

// Recurso que hay que cerrar siempre, haya error o no
class Registro implements AutoCloseable {
    Registro() {
        System.out.println("registro abierto");
    }

    void anotar(String texto) {
        System.out.println("  " + texto);
    }

    @Override
    public void close() {
        System.out.println("registro cerrado");
    }
}

public class Main {
    public static void main(String[] args) {
        Cuenta cuenta = new Cuenta(1000);
        try (Registro registro = new Registro()) {
            cuenta.retirar(400);
            registro.anotar("retirados 400");
            cuenta.retirar(900);
            registro.anotar("retirados 900"); // no llega a ejecutarse
        } catch (SaldoInsuficienteException e) {
            System.out.println("Operación rechazada: " + e.getMessage());
        }
        try {
            cuenta.retirar(-5);
        } catch (IllegalArgumentException | SaldoInsuficienteException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
