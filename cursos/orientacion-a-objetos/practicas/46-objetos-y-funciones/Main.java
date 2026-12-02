import java.util.List;
import java.util.function.Function;
import java.util.function.IntUnaryOperator;
import java.util.function.Predicate;

record Venta(String producto, int importe, String region) {
}

public class Main {
    // Una lambda captura variables de su entorno (deben ser efectivamente finales): es un cierre
    static IntUnaryOperator conIva(int porcentaje) {
        return importe -> importe + importe * porcentaje / 100;
    }

    public static void main(String[] args) {
        List<Venta> ventas = List.of(
                new Venta("taza", 900, "norte"), new Venta("tetera", 2000, "sur"),
                new Venta("té", 300, "norte"), new Venta("cafetera", 4500, "norte"));

        // Estilo funcional: datos inmutables y una tubería de transformaciones sin estado
        Predicate<Venta> delNorte = v -> v.region().equals("norte");
        IntUnaryOperator iva21 = conIva(21);
        int total = ventas.stream()
                .filter(delNorte)
                .mapToInt(Venta::importe)
                .map(iva21)
                .sum();
        System.out.println("Total norte con IVA: " + total);

        // Las funciones son valores: se guardan, se pasan y se componen
        Function<String, String> mayusculas = String::toUpperCase;
        Function<String, String> conMarca = s -> "*" + s + "*";
        System.out.println(mayusculas.andThen(conMarca).apply("oferta"));

        // Una interfaz funcional es una interfaz con un único método abstracto
        Runnable saludo = () -> System.out.println("Runnable es una interfaz funcional");
        saludo.run();
    }
}
