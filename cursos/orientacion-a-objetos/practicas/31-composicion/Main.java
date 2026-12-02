import java.util.HashMap;
import java.util.Map;
import java.util.TreeMap;

// Herencia: la agenda ES un HashMap y quiere guardar los nombres en minúsculas
class AgendaHeredada extends HashMap<String, String> {
    @Override
    public String put(String nombre, String telefono) {
        return super.put(nombre.toLowerCase(), telefono);
    }
}

// Composición: la agenda TIENE un mapa y decide qué ofrece
class Agenda {
    private final Map<String, String> telefonos = new HashMap<>();

    void guardar(String nombre, String telefono) {
        telefonos.put(nombre.toLowerCase(), telefono);
    }

    void guardarTodos(Map<String, String> otros) {
        otros.forEach(this::guardar); // reutiliza la regla
    }

    String buscar(String nombre) {
        return telefonos.get(nombre.toLowerCase());
    }

    Map<String, String> ordenada() {
        return new TreeMap<>(telefonos);
    }
}

public class Main {
    public static void main(String[] args) {
        AgendaHeredada heredada = new AgendaHeredada();
        heredada.put("Ana", "600111222");
        heredada.putAll(Map.of("LUIS", "600333444")); // putAll no pasa por put
        System.out.println("Heredada: " + new TreeMap<>(heredada));

        Agenda agenda = new Agenda();
        agenda.guardar("Ana", "600111222");
        agenda.guardarTodos(Map.of("LUIS", "600333444"));
        System.out.println("Compuesta: " + agenda.ordenada());
        System.out.println("Buscar Luis: " + agenda.buscar("Luis"));
    }
}
