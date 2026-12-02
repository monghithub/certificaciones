import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class AvisadorTest {
    // Doble de prueba: un canal falso que guarda lo enviado en lugar de enviarlo
    static class CanalFalso implements Canal {
        final List<String> enviados = new ArrayList<>();

        @Override
        public void enviar(String destino, String texto) {
            enviados.add(destino + ": " + texto);
        }
    }

    @Test
    void avisaACadaCliente() {
        CanalFalso canal = new CanalFalso();
        int avisados = new Avisador(canal).avisarRetraso(List.of("ana", "luis"), 2);
        assertEquals(2, avisados);
        assertEquals("ana: Tu pedido llega con 2 días de retraso", canal.enviados.get(0));
    }

    @Test
    void sinClientesNoEnviaNada() {
        CanalFalso canal = new CanalFalso();
        new Avisador(canal).avisarRetraso(List.of(), 2);
        assertTrue(canal.enviados.isEmpty());
    }

    @Test
    void rechazaDiasNoPositivos() {
        Avisador avisador = new Avisador(new CanalFalso());
        assertThrows(IllegalArgumentException.class, () -> avisador.avisarRetraso(List.of("ana"), 0));
    }
}
