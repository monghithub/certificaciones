# Diseñar para poder probar

## Objetivos de aprendizaje

- **3.7.3** Diseñar clases fáciles de probar.

## Si cuesta probar, cuesta usar

Una clase difícil de probar suele tener un problema de diseño: hace demasiado, crea sus dependencias o depende de cosas que no controla. Probar es la primera vez que **otro código** usa tu clase; si le cuesta, también le costará al resto del programa.

```mermaid
flowchart TB
    subgraph DIF["⚠️ <b>Difícil de probar</b>"]
        D1["🏗️ <b>Crea sus dependencias</b><br/>new ClienteSmtp() dentro"]
        D2["🕰️ <b>Lee el reloj o el azar</b><br/>directamente"]
        D3["🌐 <b>Estado global</b><br/>estáticos que cambian"]
    end
    subgraph FAC["✅ <b>Fácil de probar</b>"]
        F1["🔌 <b>Recibe sus dependencias</b><br/>por el constructor"]
        F2["⏱️ <b>Recibe un reloj</b><br/>que la prueba controla"]
        F3["📦 <b>Estado propio</b><br/>en el objeto"]
    end
    D1 --> F1
    D2 --> F2
    D3 --> F3
    class D1,D2,D3 aviso
    class F1,F2,F3 accion
```

```nodos
DIF:
  titulo: Síntomas
  texto: La prueba necesita red, esperar, o preparar estado compartido que otras pruebas cambian.
D1:
  titulo: Crear dependencias dentro
  texto: Si la clase hace new de su colaborador, la prueba no puede sustituirlo.
D2:
  titulo: Reloj y azar
  texto: El resultado cambia con la hora o con el número aleatorio; la prueba no es repetible.
D3:
  titulo: Estado global
  texto: Atributos estáticos que cambian hacen que unas pruebas afecten a otras.
FAC:
  titulo: Remedios
  texto: Las mismas ideas de diseño de este nivel hacen la clase fácil de probar.
F1:
  concepto: inyeccion-de-dependencias
F2:
  titulo: Reloj inyectado
  texto: En Java, java.time.Clock; en Python, una función que devuelve la hora. La prueba pasa un reloj fijo.
F3:
  titulo: Estado en el objeto
  texto: Cada prueba crea sus objetos y no comparte nada con las demás.
```

## Las tres reglas

1. **Recibe tus dependencias** (inyección de dependencias, nivel Básico): el `Avisador` recibe su `Canal`; la prueba le da uno falso.
2. **Separa la lógica de la entrada y salida:** el cálculo de gastos de envío no debería leer ficheros ni escribir en pantalla. Lógica pura en objetos; los bordes (red, disco, reloj), detrás de interfaces.
3. **Evita el estado global:** atributos estáticos que cambian, *singletons* con estado. Cada prueba debería poder crear su mundo.

## El reloj, un caso típico

```java pestaña
class Promocion {
    private final Clock reloj;                         // java.time.Clock
    Promocion(Clock reloj) { this.reloj = reloj; }
    boolean vigente() {
        return LocalDate.now(reloj).getMonthValue() == 12;
    }
}

// En la prueba: un reloj fijo en diciembre
new Promocion(Clock.fixed(Instant.parse("2026-12-03T10:00:00Z"), ZoneOffset.UTC)).vigente();  // true
```

```python pestaña
from collections.abc import Callable
from datetime import date

class Promocion:
    def __init__(self, hoy: Callable[[], date] = date.today) -> None:
        self._hoy = hoy                               # en producción, la fecha real
    def vigente(self) -> bool:
        return self._hoy().month == 12

# En la prueba: una fecha fija
Promocion(hoy=lambda: date(2026, 12, 3)).vigente()   # True
```

## Puntos clave

- Una clase difícil de probar suele tener un problema de diseño.
- Recibe las dependencias desde fuera para poder sustituirlas.
- Separa la lógica de la entrada y salida: lógica en objetos, bordes detrás de interfaces.
- El reloj y el azar son dependencias: inyéctalos para que las pruebas sean repetibles.
- Evita el estado global que cambia.

## Referencias

- Oracle, [`java.time.Clock`](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Clock.html) (Java 25).
- En «Informática Básica»: [TDD y cobertura](/c/informatica-basica/modulo/03-pruebas/05-tdd-y-cobertura).
