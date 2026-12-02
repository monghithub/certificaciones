import java.util.HashSet;
import java.util.Objects;
import java.util.Set;

class Dinero {
    private static int creados = 0; // atributo de clase: uno para todas las instancias

    private final int centimos;
    private final String moneda;

    Dinero(int centimos, String moneda) {
        this.centimos = centimos;
        this.moneda = moneda;
        creados++;
    }

    static int creados() { // método de clase: no necesita instancia
        return creados;
    }

    @Override
    public boolean equals(Object otro) {
        if (this == otro) return true;
        if (!(otro instanceof Dinero d)) return false;
        return centimos == d.centimos && moneda.equals(d.moneda);
    }

    @Override
    public int hashCode() { // obligatorio si se redefine equals
        return Objects.hash(centimos, moneda);
    }

    @Override
    public String toString() {
        return "Dinero(" + centimos + ", " + moneda + ")";
    }
}

public class Main {
    public static void main(String[] args) {
        Dinero a = new Dinero(500, "EUR");
        Dinero b = new Dinero(500, "EUR");
        Dinero c = new Dinero(500, "USD");
        System.out.println("a == b: " + (a == b));
        System.out.println("a.equals(b): " + a.equals(b));
        System.out.println("a.equals(c): " + a.equals(c));
        Set<Dinero> distintos = new HashSet<>(Set.of(a, c));
        distintos.add(b);
        System.out.println("Distintos: " + distintos.size());
        System.out.println("Texto: " + a);
        System.out.println("Creados: " + Dinero.creados());
    }
}
