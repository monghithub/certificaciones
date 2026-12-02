import java.util.List;

// Interfaz: solo el contrato. Cualquier clase puede cumplirlo.
interface Canal {
    String enviar(String destino, String texto);
}

// Clase abstracta: comparte código y deja huecos para las subclases
abstract class CanalConRegistro implements Canal {
    private int enviados = 0;

    @Override
    public final String enviar(String destino, String texto) {
        enviados++;
        return "#" + enviados + " " + entregar(destino, texto);
    }

    protected abstract String entregar(String destino, String texto);
}

class Correo extends CanalConRegistro {
    @Override
    protected String entregar(String destino, String texto) {
        return "correo a " + destino + ": " + texto;
    }
}

class Sms extends CanalConRegistro {
    @Override
    protected String entregar(String destino, String texto) {
        return "SMS a " + destino + ": " + texto.substring(0, Math.min(texto.length(), 12));
    }
}

class Avisador {
    private final List<Canal> canales;

    Avisador(List<Canal> canales) {
        this.canales = canales;
    }

    void avisar(String destino, String texto) {
        for (Canal c : canales) {
            System.out.println(c.enviar(destino, texto)); // no sabe qué canal concreto es
        }
    }
}

public class Main {
    public static void main(String[] args) {
        Avisador avisador = new Avisador(List.of(new Correo(), new Sms()));
        avisador.avisar("ana", "Tu pedido ha salido");
        avisador.avisar("ana", "Entrega mañana");
        // new CanalConRegistro() no compila: la clase es abstracta
        System.out.println("¿Se puede instanciar CanalConRegistro? no (no compila)");
    }
}
