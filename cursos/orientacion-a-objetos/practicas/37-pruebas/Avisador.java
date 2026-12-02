import java.util.List;

interface Canal {
    void enviar(String destino, String texto);
}

class Avisador {
    private final Canal canal;

    Avisador(Canal canal) { // la dependencia llega desde fuera: en las pruebas, un canal falso
        this.canal = canal;
    }

    int avisarRetraso(List<String> clientes, int dias) {
        if (dias <= 0) {
            throw new IllegalArgumentException("días no válidos: " + dias);
        }
        for (String c : clientes) {
            canal.enviar(c, "Tu pedido llega con " + dias + " días de retraso");
        }
        return clientes.size();
    }
}
