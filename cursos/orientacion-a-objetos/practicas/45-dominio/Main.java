import java.util.ArrayList;
import java.util.List;

record Dinero(int centimos) {
    Dinero {
        if (centimos < 0) throw new IllegalArgumentException("importe negativo");
    }

    Dinero mas(Dinero otro) {
        return new Dinero(centimos + otro.centimos);
    }

    Dinero por(int n) {
        return new Dinero(centimos * n);
    }
}

// Entidad interna del agregado: solo se crea y cambia a través del pedido
class Linea {
    private final String articulo;
    private int unidades;
    private final Dinero precio;

    Linea(String articulo, int unidades, Dinero precio) {
        this.articulo = articulo;
        this.unidades = unidades;
        this.precio = precio;
    }

    Dinero importe() {
        return precio.por(unidades);
    }

    String articulo() {
        return articulo;
    }

    void sumar(int mas) {
        unidades += mas;
    }
}

// Raíz del agregado: protege los invariantes de todo el conjunto
class Pedido {
    enum Estado { ABIERTO, CONFIRMADO }

    private static final Dinero LIMITE = new Dinero(50000);
    private final String id;
    private final List<Linea> lineas = new ArrayList<>();
    private Estado estado = Estado.ABIERTO;

    Pedido(String id) {
        this.id = id;
    }

    void anadir(String articulo, int unidades, Dinero precio) {
        if (estado != Estado.ABIERTO) throw new IllegalStateException("el pedido " + id + " ya está confirmado");
        if (unidades <= 0) throw new IllegalArgumentException("unidades no válidas");
        if (total().mas(precio.por(unidades)).centimos() > LIMITE.centimos()) {
            throw new IllegalStateException("superaría el límite de " + LIMITE.centimos());
        }
        for (Linea l : lineas) {
            if (l.articulo().equals(articulo)) { // mismo artículo: se suma a su línea
                l.sumar(unidades);
                return;
            }
        }
        lineas.add(new Linea(articulo, unidades, precio));
    }

    void confirmar() {
        if (lineas.isEmpty()) throw new IllegalStateException("no se puede confirmar un pedido vacío");
        estado = Estado.CONFIRMADO;
    }

    Dinero total() {
        Dinero t = new Dinero(0);
        for (Linea l : lineas) t = t.mas(l.importe());
        return t;
    }

    String resumen() {
        return id + " " + estado + ": " + lineas.size() + " líneas, total " + total().centimos();
    }
}

public class Main {
    static void intentar(Runnable accion) {
        try {
            accion.run();
        } catch (IllegalStateException | IllegalArgumentException e) {
            System.out.println("Rechazado: " + e.getMessage());
        }
    }

    public static void main(String[] args) {
        Pedido p = new Pedido("P-1");
        intentar(p::confirmar);
        p.anadir("taza", 2, new Dinero(450));
        p.anadir("taza", 1, new Dinero(450));
        intentar(() -> p.anadir("cafetera", 1, new Dinero(49000)));
        p.confirmar();
        intentar(() -> p.anadir("té", 1, new Dinero(300)));
        System.out.println(p.resumen());
    }
}
