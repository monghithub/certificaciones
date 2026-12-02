import java.util.ArrayList;
import java.util.List;

class Tarea {
    private final String titulo;
    private boolean hecha = false;

    Tarea(String titulo) {
        this.titulo = titulo;
    }

    void completar() {
        hecha = true;
    }

    boolean estaHecha() {
        return hecha;
    }

    String describir() {
        return (hecha ? "[x] " : "[ ] ") + titulo;
    }
}

class ListaDeTareas {
    private final String nombre;
    private final List<Tarea> tareas = new ArrayList<>();

    ListaDeTareas(String nombre) {
        this.nombre = nombre;
    }

    Tarea anadir(String titulo) {
        Tarea tarea = new Tarea(titulo);
        tareas.add(tarea);
        return tarea;
    }

    int pendientes() {
        int n = 0;
        for (Tarea t : tareas) {
            if (!t.estaHecha()) {
                n++;
            }
        }
        return n;
    }

    void mostrar() {
        System.out.println(nombre + " (" + pendientes() + " pendientes)");
        for (Tarea t : tareas) {
            System.out.println("  " + t.describir());
        }
    }
}

public class Main {
    public static void main(String[] args) {
        ListaDeTareas casa = new ListaDeTareas("Casa");
        Tarea compra = casa.anadir("Hacer la compra");
        casa.anadir("Regar las plantas");
        casa.anadir("Pagar la luz");

        compra.completar();
        casa.mostrar();
    }
}
