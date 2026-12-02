import java.util.ArrayList;
import java.util.List;
import java.util.TreeSet;

// Antipatrón: modelo anémico con getters y setters de todo; las reglas quedan fuera y nadie las garantiza
class AgendaAnemica {
    private List<Integer> horasOcupadas = new ArrayList<>();

    List<Integer> getHorasOcupadas() {
        return horasOcupadas;
    }

    void setHorasOcupadas(List<Integer> horas) {
        this.horasOcupadas = horas;
    }
}

// API pensada para otros: pocas operaciones, con nombre de negocio, que no dejan crear estados inválidos
record Cita(int hora, String cliente) {
}

final class Agenda {
    private static final int APERTURA = 9, CIERRE = 14;
    private final List<Cita> citas = new ArrayList<>();

    /** Reserva la hora indicada. Falla si está fuera de horario u ocupada. */
    Cita reservar(int hora, String cliente) {
        if (hora < APERTURA || hora >= CIERRE) {
            throw new IllegalArgumentException("fuera de horario: " + hora);
        }
        if (!libre(hora)) {
            throw new IllegalStateException("hora ocupada: " + hora);
        }
        Cita cita = new Cita(hora, cliente);
        citas.add(cita);
        return cita;
    }

    boolean libre(int hora) { // consulta: no cambia nada
        return citas.stream().noneMatch(c -> c.hora() == hora);
    }

    List<Integer> huecos() { // devuelve una copia ordenada, no el estado interno
        TreeSet<Integer> libres = new TreeSet<>();
        for (int h = APERTURA; h < CIERRE; h++) {
            if (libre(h)) libres.add(h);
        }
        return List.copyOf(libres);
    }
}

public class Main {
    public static void main(String[] args) {
        AgendaAnemica mala = new AgendaAnemica();
        mala.getHorasOcupadas().add(10);
        mala.getHorasOcupadas().add(10); // nada lo impide: dos citas a la misma hora
        mala.getHorasOcupadas().add(23); // ni fuera de horario
        System.out.println("Anémica: " + mala.getHorasOcupadas());

        Agenda agenda = new Agenda();
        agenda.reservar(10, "Ana");
        for (int hora : new int[] {10, 23}) {
            try {
                agenda.reservar(hora, "Luis");
            } catch (IllegalArgumentException | IllegalStateException e) {
                System.out.println("Rechazado: " + e.getMessage());
            }
        }
        System.out.println("Huecos: " + agenda.huecos());
    }
}
