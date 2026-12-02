import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.function.Supplier;

// Estrategia: el cálculo del descuento es intercambiable
interface Descuento {
    int aplicar(int importe);
}

class SinDescuento implements Descuento {
    public int aplicar(int importe) {
        return importe;
    }
}

class Porcentaje implements Descuento {
    private final int porcentaje;

    Porcentaje(int porcentaje) {
        this.porcentaje = porcentaje;
    }

    public int aplicar(int importe) {
        return importe - importe * porcentaje / 100;
    }
}

// Fábrica: crea el descuento a partir del nombre de la campaña
class FabricaDeDescuentos {
    private static final Map<String, Supplier<Descuento>> CAMPANAS = Map.of(
            "ninguna", SinDescuento::new,
            "rebajas", () -> new Porcentaje(20));

    static Descuento para(String campana) {
        Supplier<Descuento> s = CAMPANAS.get(campana);
        if (s == null) {
            throw new IllegalArgumentException("campaña desconocida: " + campana);
        }
        return s.get();
    }
}

// Observador: la caja avisa a quien se suscriba, sin conocerlos
interface Suscriptor {
    void cobrado(int importe);
}

class Caja {
    private final List<Suscriptor> suscriptores = new ArrayList<>();

    void suscribir(Suscriptor s) {
        suscriptores.add(s);
    }

    void cobrar(int importe, Descuento descuento) {
        int total = descuento.aplicar(importe);
        suscriptores.forEach(s -> s.cobrado(total));
    }
}

// Decorador: añade comportamiento envolviendo a otro objeto del mismo tipo
class DescuentoConTope implements Descuento {
    private final Descuento envuelto;
    private final int tope;

    DescuentoConTope(Descuento envuelto, int tope) {
        this.envuelto = envuelto;
        this.tope = tope;
    }

    public int aplicar(int importe) {
        int conDescuento = envuelto.aplicar(importe);
        return Math.max(conDescuento, importe - tope); // nunca descuenta más del tope
    }
}

public class Main {
    public static void main(String[] args) {
        Caja caja = new Caja();
        caja.suscribir(total -> System.out.println("Contabilidad: " + total));
        caja.suscribir(total -> System.out.println("Fidelización: " + total / 100 + " puntos"));

        caja.cobrar(10000, FabricaDeDescuentos.para("ninguna"));
        caja.cobrar(10000, FabricaDeDescuentos.para("rebajas"));
        caja.cobrar(10000, new DescuentoConTope(FabricaDeDescuentos.para("rebajas"), 1000));
    }
}
