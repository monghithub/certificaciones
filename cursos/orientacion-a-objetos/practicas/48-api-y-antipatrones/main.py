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
