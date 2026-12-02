import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

// Anotación propia, disponible al ejecutar para leerla con reflexión
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.FIELD)
@interface Columna {
    String nombre();
}

class Cliente {
    @Columna(nombre = "nombre_completo")
    private final String nombre;
    @Columna(nombre = "ciudad")
    private final String ciudad;
    private final String notasInternas; // sin anotación: no se exporta

    Cliente(String nombre, String ciudad, String notas) {
        this.nombre = nombre;
        this.ciudad = ciudad;
        this.notasInternas = notas;
    }

    public String saludo() {
        return "Hola, " + nombre;
    }
}

public class Main {
    // Exportador genérico: no conoce Cliente, lo inspecciona al ejecutar
    static String aCsv(Object objeto) throws IllegalAccessException {
        List<String> partes = new ArrayList<>();
        Field[] campos = objeto.getClass().getDeclaredFields();
        // La especificación no garantiza el orden de getDeclaredFields: se ordena para una salida estable
        Arrays.sort(campos, Comparator.comparing(Field::getName));
        for (Field campo : campos) {
            Columna c = campo.getAnnotation(Columna.class);
            if (c != null) {
                campo.setAccessible(true); // salta el private: la reflexión rompe la encapsulación
                partes.add(c.nombre() + "=" + campo.get(objeto));
            }
        }
        return String.join(";", partes);
    }

    public static void main(String[] args) throws Exception {
        Cliente ana = new Cliente("Ana Pérez", "Zaragoza", "no llamar los lunes");
        System.out.println(aCsv(ana));
        Method m = Cliente.class.getMethod("saludo"); // llamar a un método por su nombre
        System.out.println(m.invoke(ana));
    }
}
