import java.util.ArrayList;
import java.util.List;

class Rectangulo {
    protected int ancho, alto;

    Rectangulo(int ancho, int alto) {
        this.ancho = ancho;
        this.alto = alto;
    }

    void setAncho(int ancho) {
        this.ancho = ancho;
    }

    int area() {
        return ancho * alto;
    }
}

// Viola Liskov: cambia lo que promete setAncho (que el alto no cambia)
class Cuadrado extends Rectangulo {
    Cuadrado(int lado) {
        super(lado, lado);
    }

    @Override
    void setAncho(int ancho) {
        this.ancho = ancho;
        this.alto = ancho;
    }
}

public class Main {
    // Quien usa un Rectangulo confía en que cambiar el ancho no toca el alto
    static String duplicarAncho(Rectangulo r) {
        int antes = r.area();
        r.setAncho(r.ancho * 2);
        return antes + " -> " + r.area() + (r.area() == antes * 2 ? " (lo esperado)" : " (¡sorpresa!)");
    }

    // Covarianza: se puede leer de una lista de cualquier subtipo de Number
    static double sumar(List<? extends Number> numeros) {
        double total = 0;
        for (Number n : numeros) {
            total += n.doubleValue();
        }
        return total;
    }

    // Contravarianza: se puede escribir Integer en una lista de Integer o de cualquier supertipo
    static void anadirUnoDosTres(List<? super Integer> destino) {
        destino.add(1);
        destino.add(2);
        destino.add(3);
    }

    public static void main(String[] args) {
        System.out.println("Rectángulo: " + duplicarAncho(new Rectangulo(2, 3)));
        System.out.println("Cuadrado: " + duplicarAncho(new Cuadrado(3)));

        System.out.println("Suma de enteros: " + sumar(List.of(1, 2, 3)));
        System.out.println("Suma de decimales: " + sumar(List.of(1.5, 2.5)));

        List<Number> numeros = new ArrayList<>();
        anadirUnoDosTres(numeros);
        List<Object> objetos = new ArrayList<>();
        anadirUnoDosTres(objetos);
        System.out.println("Números: " + numeros + ", objetos: " + objetos);
    }
}
