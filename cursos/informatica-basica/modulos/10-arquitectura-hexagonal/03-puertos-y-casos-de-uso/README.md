# Puertos y casos de uso

## Objetivos de aprendizaje

- **3.1** Definir puertos de entrada y de salida con el vocabulario del negocio.
- **3.2** Explicar por qué la aplicación define los puertos y la infraestructura los implementa (inversión de dependencias).
- **3.3** Escribir un caso de uso que orquesta sin decidir las reglas.
- **3.4** Elegir la granularidad de los puertos.

## Dónde viven los puertos

Entre el dominio y los adaptadores hay una capa de **aplicación**. Contiene los casos de uso y los puertos. Una estructura de paquetes habitual:

```text
reservas/
├── dominio/                    Sala, Reserva, FranjaHoraria, ReservaRechazada
├── aplicacion/
│   ├── puertos/entrada/        ReservarSala
│   ├── puertos/salida/         Salas, GeneradorDeIds, Notificaciones
│   └── ServicioReservas        implementa ReservarSala
├── infraestructura/            adaptadores: REST, JPA, correo…
└── arranque/                   crea los adaptadores y los conecta
```

## Puerto de entrada

Un **puerto de entrada** describe lo que la aplicación ofrece. Lo usan los adaptadores de entrada y lo implementa un caso de uso:

```java
public interface ReservarSala {
    ReservaId reservar(Solicitud solicitud);

    record Solicitud(String sala, FranjaHoraria franja, String usuario, int asistentes) {}
}
```

La `Solicitud` es un tipo propio del puerto: el adaptador REST convierte su JSON en una `Solicitud`, y un consumidor de cola convierte su mensaje en otra. El caso de uso no ve ni JSON ni mensajes.

## Puertos de salida

Un **puerto de salida** describe lo que la aplicación necesita del exterior. Se nombra con el **lenguaje del negocio, no con el de la tecnología**:

```java
public interface Salas {
    Optional<Sala> buscar(String nombre);
    void guardar(Sala sala);
}

public interface Notificaciones {
    void reservaConfirmada(Reserva reserva);
}
```

| Nombre tecnológico (evitar) | Nombre de negocio (preferir) | Por qué |
|---|---|---|
| `SalaJpaRepository` | `Salas` | El caso de uso no debe saber que hay JPA |
| `EmailSender.send(to, subject, body)` | `Notificaciones.reservaConfirmada(reserva)` | La aplicación expresa qué pasó; el adaptador decide si es un correo, un SMS o un mensaje |
| `KafkaProducer` | `EventosDeReserva` | Cambiar de Kafka a otra cola no debe tocar la aplicación |

## Inversión de dependencias

En una arquitectura en capas clásica, el servicio de negocio **importa** la clase de la capa de datos: la flecha de dependencia va del negocio hacia la base de datos. En hexagonal se **invierte**: la aplicación define la interfaz `Salas` y es el adaptador JPA quien la implementa e importa a la aplicación.

```mermaid
flowchart LR
    subgraph CAPAS["<b>En capas</b>"]
        S1["<b>Servicio</b>"] -->|"importa"| R1["<b>Repositorio JPA</b>"]
    end
    subgraph HEX["<b>Hexagonal</b>"]
        S2["<b>Caso de uso</b>"] -->|"usa"| P2["<b>Puerto Salas</b>"]
        A2["<b>Adaptador JPA</b>"] -->|"implementa"| P2
    end
    class S1,S2 proceso
    class R1,A2 dato
    class P2 componente
    class P2 foco
```

```nodos
CAPAS:
  concepto: arquitectura-en-capas
S1:
  titulo: Servicio de la capa de negocio
  texto: Depende del repositorio concreto; un cambio de persistencia le afecta.
R1:
  titulo: Repositorio JPA
  texto: Clase de la capa de datos que el negocio importa directamente.
HEX:
  concepto: inversion-de-dependencias
S2:
  concepto: caso-de-uso
P2:
  concepto: puerto-de-salida
A2:
  concepto: adaptador-de-salida
```

Así se cumple la **regla de dependencias**: todo apunta hacia dentro. La aplicación compila y se prueba sin la infraestructura; la infraestructura no puede compilar sin la aplicación.

## El caso de uso orquesta, el dominio decide

```java
public class ServicioReservas implements ReservarSala {
    private final Salas salas;
    private final GeneradorDeIds ids;
    private final Notificaciones notificaciones;

    public ServicioReservas(Salas salas, GeneradorDeIds ids, Notificaciones notificaciones) {
        this.salas = salas;
        this.ids = ids;
        this.notificaciones = notificaciones;
    }

    @Override
    public ReservaId reservar(Solicitud s) {
        Sala sala = salas.buscar(s.sala())
                .orElseThrow(() -> new ReservaRechazada("No existe la sala " + s.sala()));
        Reserva reserva = sala.reservar(ids.nuevo(), s.franja(), s.usuario(), s.asistentes());
        salas.guardar(sala);
        notificaciones.reservaConfirmada(reserva);
        return reserva.id();
    }
}
```

El caso de uso sigue siempre el mismo guion: **cargar**, pedir al dominio que **decida**, **guardar** y **publicar** o notificar. No contiene ningún `if` de negocio: las comprobaciones de aforo y solape están en `Sala`. Si mañana la reserva llega por otra vía, las reglas se cumplen igual porque no dependen de quién llama.

La gestión de **transacciones** (que guardar y notificar sean coherentes) es una preocupación del caso de uso, pero su mecanismo (`@Transactional`, una transacción manual) se resuelve en la infraestructura o en la raíz de composición, no en el dominio.

## Granularidad de los puertos

- **Puertos de entrada:** lo más habitual es **un puerto por caso de uso** (`ReservarSala`, `CancelarReserva`, `ConsultarDisponibilidad`). Cada adaptador depende solo de lo que usa y cada caso de uso se prueba por separado. Agruparlos en una interfaz grande (`GestionReservas` con diez métodos) es aceptable en servicios pequeños, pero crece mal.
- **Puertos de salida:** se agrupan por **necesidad de la aplicación**, no por tabla. `Salas` puede guardar la sala con sus reservas aunque en la base de datos sean dos tablas.

## Puntos clave

- La capa de aplicación contiene los casos de uso y los puertos; el dominio queda dentro y los adaptadores fuera.
- Un puerto de entrada describe lo que la aplicación ofrece; uno de salida, lo que necesita.
- Los puertos tienen nombres de negocio (`Salas`, `Notificaciones`), nunca de tecnología.
- La aplicación define los puertos de salida y la infraestructura los implementa: es la inversión de dependencias.
- El caso de uso orquesta (carga, el dominio decide, guarda, notifica) y no contiene reglas de negocio.
- Lo habitual es un puerto de entrada por caso de uso, y puertos de salida agrupados por necesidad.

## Referencias

- Robert C. Martin, [The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) (regla de dependencias).
- Alistair Cockburn, [Hexagonal architecture](https://alistair.cockburn.us/hexagonal-architecture/).

## Errores comunes

### El puerto devuelve tipos de la infraestructura

`Optional<SalaJpa> buscar(...)` o `Page<Sala>` de Spring Data en la firma del puerto atan la aplicación a JPA o a Spring. El puerto devuelve tipos del dominio o tipos propios.

### Un puerto de salida por tabla

Crear `SalaRepository` y `ReservaRepository` porque hay dos tablas obliga al caso de uso a conocer el esquema. Diseña el puerto según lo que necesita la aplicación (`Salas` guarda la sala con sus reservas).

### Reglas de negocio en el caso de uso

Si el caso de uso hace `if (s.asistentes() > sala.aforo())`, la regla ya no está protegida por el dominio y se repetirá en otros casos de uso. Muévela a `Sala`.

### El caso de uso llama a otro caso de uso a través de su adaptador REST

Si dos casos de uso del mismo servicio necesitan compartir lógica, la lógica compartida va al dominio o a un componente de la aplicación. Llamar por HTTP a tu propio servicio añade red y fallos sin necesidad.

### Interfaces para todo

No hace falta una interfaz para cada clase. Los puertos existen en los bordes del hexágono: entre la aplicación y el exterior. El dominio usa clases concretas.
