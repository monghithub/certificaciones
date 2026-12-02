# Diseñar la API de una clase

## Objetivos de aprendizaje

- **4.8.2** Diseñar la API pública de una clase.

## Una API es un compromiso

Los métodos públicos de una clase son su **API**: lo que otros pueden usar y, por tanto, lo que no podrás cambiar sin romperles el código. Diseñarla es decidir **qué prometes**.

## Principios

| Principio | Cómo se aplica | En la `Agenda` de la práctica |
|---|---|---|
| **Pequeña** | Lo mínimo que resuelve los casos de uso; se amplía fácil, se recorta difícil | Tres operaciones: `reservar`, `libre`, `huecos` |
| **Con nombres del negocio** | Verbos y sustantivos del dominio, no de la implementación | `reservar(hora, cliente)`, no `addToList` |
| **Difícil de usar mal** | Que no se puedan crear estados inválidos | Rechaza horas fuera de horario y ocupadas |
| **Falla pronto y con claridad** | Excepciones con mensajes que dicen qué y por qué | `fuera de horario: 23`, `hora ocupada: 10` |
| **Separa consultas y órdenes** | Un método o cambia el estado o responde, no las dos cosas | `libre(hora)` solo consulta; `reservar` cambia |
| **No expone el estado interno** | Devuelve copias o valores inmutables | `huecos()` devuelve una lista nueva |
| **Tipos que ayudan** | Objetos de valor e inmutables en las entradas y salidas | `Cita` es un `record`/`dataclass(frozen=True)` |
| **Documentada** | Qué hace, qué exige, qué lanza | Javadoc y *docstring* de `reservar` |

```java pestaña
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
```

```python pestaña
def reservar(self, hora: int, cliente: str) -> Cita:
    """Reserva la hora indicada. Lanza ValueError si está fuera de horario y RuntimeError si está ocupada."""
    if not Agenda.APERTURA <= hora < Agenda.CIERRE:
        raise ValueError(f"fuera de horario: {hora}")
    if not self.libre(hora):
        raise RuntimeError(f"hora ocupada: {hora}")
    cita = Cita(hora, cliente)
    self._citas.append(cita)
    return cita
```

## Pensar en quien la usa

- **Escribe primero el código que la usa** (o sus pruebas): si es incómodo, la API está mal.
- **Cierra la herencia** si no la has diseñado para ella: `final` en Java (la `Agenda` lo es); en Python, documentarlo o `typing.final`.
- **Evoluciona sin romper:** añadir métodos u opciones con valor por defecto no rompe a nadie; quitar o cambiar firmas, sí. Marca lo que vaya a desaparecer como obsoleto antes (`@Deprecated`, `warnings.warn(..., DeprecationWarning)`).

## Puntos clave

- La API pública de una clase es un compromiso con quien la usa.
- Pequeña, con nombres del negocio y difícil de usar mal.
- Falla pronto con mensajes claros y separa consultas de órdenes.
- No expongas el estado interno; usa objetos de valor e inmutables en entradas y salidas.
- Cierra la herencia que no diseñaste y evoluciona añadiendo, marcando como obsoleto antes de quitar.

## Referencias

- Oracle, [Controlling Access to Members of a Class](https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html) y [`@Deprecated`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Deprecated.html) (Java 25).
- Documentación de Python, [`warnings`](https://docs.python.org/3/library/warnings.html) y [`typing.final`](https://docs.python.org/3/library/typing.html#typing.final).
