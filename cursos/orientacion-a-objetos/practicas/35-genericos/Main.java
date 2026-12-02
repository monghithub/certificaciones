import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;

// Clase genérica: una pila de cualquier tipo T, comprobada por el compilador
class Pila<T> {
    private final List<T> elementos = new ArrayList<>();

    void apilar(T elemento) {
        elementos.add(elemento);
    }

    T desapilar() {
        if (elementos.isEmpty()) {
            throw new NoSuchElementException("pila vacía");
        }
        return elementos.remove(elementos.size() - 1);
    }

    int tamano() {
        return elementos.size();
    }
}

public class Main {
    // Método genérico con límite: T debe poder compararse consigo mismo
    static <T extends Comparable<T>> T mayor(List<T> valores) {
        T resultado = valores.get(0);
        for (T v : valores) {
            if (v.compareTo(resultado) > 0) {
                resultado = v;
            }
        }
        return resultado;
    }

    public static void main(String[] args) {
        Pila<String> pila = new Pila<>();
        pila.apilar("a");
        pila.apilar("b");
        String cima = pila.desapilar(); // sin conversiones: el compilador sabe que es String
        System.out.println("Cima: " + cima + ", quedan " + pila.tamano());
        System.out.println("Mayor número: " + mayor(List.of(3, 9, 4)));
        System.out.println("Mayor texto: " + mayor(List.of("pera", "uva", "kiwi")));

        // Borrado de tipos: en ejecución, Pila<String> y Pila<Integer> son la misma clase
        System.out.println("¿Misma clase? " + (new Pila<String>().getClass() == new Pila<Integer>().getClass()));
    }
}
