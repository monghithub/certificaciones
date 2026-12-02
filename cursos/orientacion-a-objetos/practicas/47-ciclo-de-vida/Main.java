import java.lang.ref.Cleaner;
import java.lang.ref.WeakReference;

// Recurso con limpieza de respaldo: close() libera ya; el Cleaner solo actúa si alguien olvida cerrar
class Conexion implements AutoCloseable {
    private static final Cleaner LIMPIADOR = Cleaner.create();

    // El estado a limpiar va en un objeto aparte que NO referencia a la Conexion
    private record Estado(String nombre) implements Runnable {
        public void run() {
            System.out.println("liberada " + nombre);
        }
    }

    private final Cleaner.Cleanable limpieza;

    Conexion(String nombre) {
        System.out.println("abierta " + nombre);
        this.limpieza = LIMPIADOR.register(this, new Estado(nombre));
    }

    @Override
    public void close() {
        limpieza.clean(); // ejecuta la acción una sola vez y la da de baja
    }
}

public class Main {
    public static void main(String[] args) {
        try (Conexion c = new Conexion("bd-1")) {
            System.out.println("usando bd-1");
        }
        Conexion c2 = new Conexion("bd-2");
        c2.close();
        c2.close(); // la segunda llamada no hace nada

        // Referencia débil: no impide que el recolector libere el objeto
        StringBuilder fuerte = new StringBuilder("datos");
        WeakReference<StringBuilder> debil = new WeakReference<>(fuerte);
        System.out.println("Con referencia fuerte: " + debil.get());
        // Sin la referencia fuerte, el recolector PUEDE liberarlo; cuándo, no está garantizado
    }
}
