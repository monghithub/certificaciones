class Producto {
    private final String nombre;
    private int precio; // en céntimos; invariante: nunca negativo
    private int stock;  // invariante: nunca negativo

    Producto(String nombre, int precio, int stock) {
        if (precio < 0 || stock < 0) {
            throw new IllegalArgumentException("precio y stock no pueden ser negativos");
        }
        this.nombre = nombre;
        this.precio = precio;
        this.stock = stock;
    }

    int getPrecio() {
        return precio;
    }

    void setPrecio(int precio) {
        if (precio < 0) {
            throw new IllegalArgumentException("precio negativo: " + precio);
        }
        this.precio = precio;
    }

    // No hay setStock: el stock solo cambia vendiendo o reponiendo
    boolean vender(int unidades) {
        if (unidades <= 0 || unidades > stock) {
            return false;
        }
        stock -= unidades;
        return true;
    }

    void reponer(int unidades) {
        if (unidades <= 0) {
            throw new IllegalArgumentException("unidades no válidas: " + unidades);
        }
        stock += unidades;
    }

    String describir() {
        return nombre + ": " + precio + " céntimos, " + stock + " en stock";
    }
}

public class Main {
    public static void main(String[] args) {
        Producto taza = new Producto("Taza", 450, 10);
        System.out.println("¿Vende 3? " + (taza.vender(3) ? "sí" : "no"));
        System.out.println("¿Vende 20? " + (taza.vender(20) ? "sí" : "no"));
        taza.setPrecio(500);
        System.out.println(taza.describir());
        try {
            taza.setPrecio(-1);
        } catch (IllegalArgumentException e) {
            System.out.println("Rechazado: " + e.getMessage());
        }
        System.out.println(taza.describir());
    }
}
