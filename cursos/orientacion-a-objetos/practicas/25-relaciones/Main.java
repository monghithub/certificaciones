import java.util.ArrayList;
import java.util.List;

class Cliente { // asociación: el pedido conoce al cliente, pero el cliente vive por su cuenta
    private final String nombre;

    Cliente(String nombre) {
        this.nombre = nombre;
    }

    String nombre() {
        return nombre;
    }
}

class Linea { // composición: una línea solo existe dentro de su pedido
    private final String articulo;
    private final int unidades, precio;

    Linea(String articulo, int unidades, int precio) {
        this.articulo = articulo;
        this.unidades = unidades;
        this.precio = precio;
    }

    int importe() {
        return unidades * precio;
    }

    String describir() {
        return unidades + " x " + articulo + " = " + importe();
    }
}

class Pedido {
    private final Cliente cliente;                      // asociación
    private final List<Linea> lineas = new ArrayList<>(); // composición

    Pedido(Cliente cliente) {
        this.cliente = cliente;
    }

    void anadir(String articulo, int unidades, int precio) {
        lineas.add(new Linea(articulo, unidades, precio)); // el pedido crea sus líneas
    }

    int total() {
        int t = 0;
        for (Linea l : lineas) {
            t += l.importe();
        }
        return t;
    }

    void mostrar() {
        System.out.println("Pedido de " + cliente.nombre());
        for (Linea l : lineas) {
            System.out.println("  " + l.describir());
        }
        System.out.println("  Total: " + total());
    }
}

class Equipo { // agregación: agrupa personas que existen sin el equipo
    private final List<String> miembros = new ArrayList<>();

    void incorporar(String persona) {
        miembros.add(persona);
    }

    List<String> miembros() {
        return List.copyOf(miembros);
    }
}

public class Main {
    public static void main(String[] args) {
        Cliente ana = new Cliente("Ana");
        Pedido p1 = new Pedido(ana);
        p1.anadir("Taza", 2, 450);
        p1.anadir("Tetera", 1, 2000);
        p1.mostrar();
        Pedido p2 = new Pedido(ana); // el mismo cliente en otro pedido
        p2.anadir("Té", 3, 300);
        p2.mostrar();

        Equipo soporte = new Equipo();
        soporte.incorporar("Luis");
        soporte.incorporar("Marta");
        System.out.println("Soporte: " + String.join(", ", soporte.miembros()));
    }
}
