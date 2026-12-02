import java.util.ArrayList;
import java.util.List;

// Métodos default: una interfaz puede traer comportamiento
interface Registrable {
    default String etiqueta() {
        return "registrable";
    }

    default List<String> registro() {
        return List.of("registrado como " + etiqueta());
    }
}

interface Exportable {
    default String etiqueta() {
        return "exportable";
    }
}

// Dos interfaces con el mismo método default: la clase está obligada a resolver el conflicto
class Informe implements Registrable, Exportable {
    @Override
    public String etiqueta() {
        return Registrable.super.etiqueta() + "+" + Exportable.super.etiqueta();
    }
}

// Java no tiene herencia múltiple de clases: se combinan interfaces y composición
class Pila implements Registrable {
    private final List<Integer> elementos = new ArrayList<>();

    void apilar(int x) {
        elementos.add(x);
    }

    @Override
    public String etiqueta() {
        return "pila de " + elementos.size();
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Informe().etiqueta());
        System.out.println(new Informe().registro());
        Pila p = new Pila();
        p.apilar(1);
        p.apilar(2);
        System.out.println(p.registro());
    }
}
