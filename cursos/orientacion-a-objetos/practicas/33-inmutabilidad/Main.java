import java.util.ArrayList;
import java.util.List;

// Objeto de valor inmutable: record genera constructor, accesores, equals, hashCode y toString
record Dinero(int centimos, String moneda) {
    Dinero { // constructor compacto: valida
        if (centimos < 0) {
            throw new IllegalArgumentException("céntimos negativos");
        }
    }

    Dinero sumar(Dinero otro) { // no cambia este objeto: devuelve otro
        if (!moneda.equals(otro.moneda)) {
            throw new IllegalArgumentException("monedas distintas");
        }
        return new Dinero(centimos + otro.centimos, moneda);
    }
}

// Copia defensiva: la cesta no comparte su lista con quien se la pasó
record Cesta(List<String> articulos) {
    Cesta {
        articulos = List.copyOf(articulos);
    }
}

public class Main {
    public static void main(String[] args) {
        Dinero cinco = new Dinero(500, "EUR");
        Dinero total = cinco.sumar(new Dinero(250, "EUR"));
        System.out.println(cinco + " + 250 = " + total);
        System.out.println("¿Iguales por valor? " + total.equals(new Dinero(750, "EUR")));

        List<String> lista = new ArrayList<>(List.of("pan", "leche"));
        Cesta cesta = new Cesta(lista);
        lista.add("huevos"); // cambia la lista original, no la de la cesta
        System.out.println("Cesta: " + cesta.articulos());
        try {
            cesta.articulos().add("café");
        } catch (UnsupportedOperationException e) {
            System.out.println("No se puede cambiar la cesta");
        }
    }
}
