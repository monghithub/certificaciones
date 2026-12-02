import java.util.List;

// Jerarquía cerrada: solo estas clases pueden implementar Forma
sealed interface Forma permits Rect, Circulo, Tri {
    <R> R aceptar(Visitante<R> v); // para el patrón visitante
}

record Rect(int ancho, int alto) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); } // 2.º despacho: elige visitar(Rect)
}

record Circulo(int radio) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}

record Tri(int base, int altura) implements Forma {
    public <R> R aceptar(Visitante<R> v) { return v.visitar(this); }
}

// Visitante: una operación nueva sin tocar las formas
interface Visitante<R> {
    R visitar(Rect r);
    R visitar(Circulo c);
    R visitar(Tri t);
}

class AJson implements Visitante<String> {
    public String visitar(Rect r) { return "{\"rect\":[" + r.ancho() + "," + r.alto() + "]}"; }
    public String visitar(Circulo c) { return "{\"circulo\":" + c.radio() + "}"; }
    public String visitar(Tri t) { return "{\"tri\":[" + t.base() + "," + t.altura() + "]}"; }
}

public class Main {
    // Alternativa moderna: switch con patrones; el compilador exige cubrir todas las formas selladas
    static String describir(Forma f) {
        return switch (f) {
            case Rect(int a, int h) when a == h -> "cuadrado de lado " + a;
            case Rect(int a, int h) -> "rectángulo " + a + "x" + h;
            case Circulo(int r) -> "círculo de radio " + r;
            case Tri(int b, int h) -> "triángulo " + b + "x" + h;
        };
    }

    public static void main(String[] args) {
        List<Forma> formas = List.of(new Rect(2, 3), new Rect(4, 4), new Circulo(5), new Tri(6, 2));
        AJson json = new AJson();
        for (Forma f : formas) {
            System.out.println(describir(f) + " -> " + f.aceptar(json));
        }
    }
}
