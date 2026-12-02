class Empleado {
    private final String nombre;
    protected final int sueldoBase; // visible para las subclases

    Empleado(String nombre, int sueldoBase) {
        this.nombre = nombre;
        this.sueldoBase = sueldoBase;
    }

    int sueldo() {
        return sueldoBase;
    }

    String nombre() {
        return nombre;
    }

    @Override
    public String toString() {
        return nombre + " cobra " + sueldo();
    }
}

class Responsable extends Empleado {
    private final int complemento;

    Responsable(String nombre, int sueldoBase, int complemento) {
        super(nombre, sueldoBase); // primero se construye la parte de Empleado
        this.complemento = complemento;
    }

    @Override
    int sueldo() {
        return super.sueldo() + complemento; // reutiliza el cálculo de la superclase
    }
}

public class Main {
    public static void main(String[] args) {
        Empleado eva = new Empleado("Eva", 2000);
        Responsable raul = new Responsable("Raúl", 2000, 600);
        System.out.println(eva);
        System.out.println(raul);
        System.out.println("¿Raúl es un Empleado? " + (raul instanceof Empleado ? "sí" : "no"));
        System.out.println("Superclase de Responsable: " + Responsable.class.getSuperclass().getSimpleName());
        System.out.println("Superclase de Empleado: " + Empleado.class.getSuperclass().getSimpleName());
    }
}
