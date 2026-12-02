import java.util.List;

class Figura {
    String nombre() {
        return "figura";
    }

    int area() {
        return 0;
    }
}

class Rectangulo extends Figura {
    private final int ancho, alto;

    Rectangulo(int ancho, int alto) {
        this.ancho = ancho;
        this.alto = alto;
    }

    @Override
    String nombre() {
        return "rectángulo " + ancho + "x" + alto;
    }

    @Override
    int area() {
        return ancho * alto;
    }
}

class Cuadrado extends Rectangulo {
    Cuadrado(int lado) {
        super(lado, lado);
    }
}

class Triangulo extends Figura {
    private final int base, altura;

    Triangulo(int base, int altura) {
        this.base = base;
        this.altura = altura;
    }

    @Override
    String nombre() {
        return "triángulo " + base + "x" + altura;
    }

    @Override
    int area() {
        return base * altura / 2;
    }
}

class Escalador {
    // Sobrecarga: mismo nombre, distintos parámetros; el compilador elige
    String escalar(int factor) {
        return "entero " + factor;
    }

    String escalar(String factor) {
        return "texto " + factor;
    }
}

public class Main {
    public static void main(String[] args) {
        List<Figura> figuras = List.of(new Rectangulo(3, 4), new Cuadrado(5), new Triangulo(6, 3));
        int total = 0;
        for (Figura f : figuras) {
            // despacho dinámico: se ejecuta el area() de la clase real del objeto
            System.out.println(f.nombre() + " -> " + f.area());
            total += f.area();
        }
        System.out.println("Área total: " + total);

        Escalador e = new Escalador();
        System.out.println(e.escalar(2));
        System.out.println(e.escalar("doble"));
    }
}
