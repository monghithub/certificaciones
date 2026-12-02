# Práctica: una agenda difícil de usar mal

## Objetivos de aprendizaje

- **4.8.1** Ver los problemas de un modelo anémico con datos expuestos.
- **4.8.2** Diseñar una API pequeña que no admite estados inválidos.

## Qué vas a hacer

Dos agendas de citas. La anémica expone su lista y acepta citas duplicadas y fuera de horario. La bien diseñada ofrece tres operaciones con nombres de negocio, rechaza los errores con mensajes claros y devuelve copias.

## El código

[//]: # (practica:48-api-y-antipatrones)

```java pestaña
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
```

```python pestaña
from dataclasses import dataclass


class AgendaAnemica:
    """Antipatrón: datos públicos y sin reglas; cada quien que la usa debe acordarse de validar."""

    def __init__(self) -> None:
        self.horas_ocupadas: list[int] = []


@dataclass(frozen=True)
class Cita:
    hora: int
    cliente: str


class Agenda:
    """API pensada para otros: pocas operaciones, con nombre de negocio, que no dejan crear estados inválidos."""

    APERTURA, CIERRE = 9, 14

    def __init__(self) -> None:
        self._citas: list[Cita] = []

    def reservar(self, hora: int, cliente: str) -> Cita:
        """Reserva la hora indicada. Lanza ValueError si está fuera de horario y RuntimeError si está ocupada."""
        if not Agenda.APERTURA <= hora < Agenda.CIERRE:
            raise ValueError(f"fuera de horario: {hora}")
        if not self.libre(hora):
            raise RuntimeError(f"hora ocupada: {hora}")
        cita = Cita(hora, cliente)
        self._citas.append(cita)
        return cita

    def libre(self, hora: int) -> bool:  # consulta: no cambia nada
        return all(c.hora != hora for c in self._citas)

    def huecos(self) -> tuple[int, ...]:  # devuelve una tupla nueva, no el estado interno
        return tuple(h for h in range(Agenda.APERTURA, Agenda.CIERRE) if self.libre(h))


mala = AgendaAnemica()
mala.horas_ocupadas.append(10)
mala.horas_ocupadas.append(10)  # nada lo impide: dos citas a la misma hora
mala.horas_ocupadas.append(23)  # ni fuera de horario
print("Anémica:", mala.horas_ocupadas)

agenda = Agenda()
agenda.reservar(10, "Ana")
for hora in (10, 23):
    try:
        agenda.reservar(hora, "Luis")
    except (ValueError, RuntimeError) as e:
        print("Rechazado:", e)
print("Huecos:", list(agenda.huecos()))
```

Salida (la misma en los dos lenguajes):

```text
Anémica: [10, 10, 23]
Rechazado: hora ocupada: 10
Rechazado: fuera de horario: 23
Huecos: [9, 11, 12, 13]
```

[//]: # (/practica)

## Ejecutarlo

```bash
docker run --rm -v "$PWD:/p" -w /p eclipse-temurin:25.0.5.1_2-jdk java Main.java
docker run --rm -v "$PWD:/p" -w /p python:3.15.2-slim python main.py
```

## Qué observar

1. **La anémica acepta `[10, 10, 23]`:** nadie garantiza nada.
2. **La agenda rechaza los dos errores** con un mensaje que dice qué pasa.
3. **`huecos()` devuelve una copia:** modificarla no cambia la agenda.
4. **`Agenda` es `final` en Java:** no se diseñó para heredar.

## Ejercicios

1. Añade `cancelar(Cita)`. ¿Qué debe pasar si la cita no existe? Decide y documenta.
2. Cambia `int hora` por un objeto de valor `Hora` que valide el rango. ¿Qué comprobaciones salen de `Agenda`?
3. Escribe primero tres pruebas de uso de una operación nueva (`reservarPrimerHueco(cliente)`) y después impleméntala.

### Preguntas de reflexión

- **¿Por qué `libre` no reserva la hora si está libre?** Porque mezclaría consulta y orden: quien solo quiere preguntar cambiaría el estado sin querer.
- **¿Qué romperías si cambiaras `reservar` para que devolviera `boolean` en lugar de lanzar?** A todos los que capturan las excepciones: cambiar el contrato de una API publicada rompe a quien la usa.
