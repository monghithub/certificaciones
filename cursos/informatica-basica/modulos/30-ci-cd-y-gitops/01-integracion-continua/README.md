# Integración continua

## Objetivos de aprendizaje

- **1.1** Explicar qué es la integración continua y qué prácticas exige.
- **1.2** Diseñar una tubería de CI rápida y fiable.
- **1.3** Medir la entrega de software con las métricas DORA.

## Qué es

**Integración continua** (CI) no es «tener un servidor que compila». Es la práctica de que todo el equipo **integre su trabajo en la rama principal al menos una vez al día**, con una compilación y unas pruebas automáticas que avisan **en minutos** si algo se ha roto. Martin Fowler la resume en prácticas como:

- Todo en un repositorio de control de versiones, incluida la configuración de la compilación.
- Compilación automática y **pruebas automáticas** dentro de ella.
- Integrar en la rama principal **a diario**; ramas de vida corta.
- Cada integración se verifica; si la rama principal se rompe, **arreglarla es lo primero**.
- La compilación debe ser **rápida**.

Lo contrario, ramas que viven semanas, termina en integraciones dolorosas con conflictos y errores que nadie sabe de dónde vienen. El **desarrollo basado en el tronco** (*trunk-based development*) lleva la idea al extremo: ramas de horas o pocos días y, si hace falta esconder algo a medio hacer, **interruptores de funcionalidad** (lección 4).

## La tubería

Una tubería típica de CI, de lo más barato a lo más caro, para que falle lo antes posible:

1. **Comprobaciones estáticas**: formato, linter, tipos (segundos).
2. **Pruebas unitarias** (segundos a pocos minutos).
3. **Compilación** del artefacto: el JAR, la imagen de contenedor.
4. **Pruebas de integración** con dependencias reales (Testcontainers).
5. **Análisis de seguridad**: dependencias vulnerables, secretos filtrados.

```mermaid
flowchart LR
    C["<b>Commit</b>"]
    E["<b>1. Estáticas</b><br/>formato, linter, tipos"]
    U["<b>2. Unitarias</b>"]
    B["<b>3. Compilación</b><br/>JAR, imagen"]
    I["<b>4. Integración</b><br/>Testcontainers"]
    S["<b>5. Seguridad</b><br/>dependencias, secretos"]
    C --> E --> U --> B --> I --> S
    class C actor
    class E,U,I,S proceso
    class B dato
    class E foco
```

```nodos
C:
  concepto: integracion-continua
E:
  titulo: Comprobaciones estáticas
  texto: Lo más barato va primero, para que la tubería falle lo antes posible. Tardan segundos.
U:
  titulo: Pruebas unitarias
  texto: De segundos a pocos minutos.
B:
  concepto: artefacto-inmutable
I:
  titulo: Pruebas de integración
  texto: Con dependencias reales en contenedores. Más lentas, por eso van después.
S:
  titulo: Análisis de seguridad
  texto: Dependencias vulnerables y secretos filtrados.
```

El repositorio de esta biblioteca hace eso: markdownlint, validación de los ejercicios, pytest, comprobación de enlaces y construcción de la imagen, en menos de un minuto.

Reglas que mantienen la tubería útil:

- **Rápida**: si tarda 40 minutos, la gente deja de esperar el resultado. Paraleliza, usa caché y separa lo lento.
- **Fiable**: una prueba que falla a veces (*flaky*) enseña a ignorar los fallos. Arréglala o quítala.
- **Igual para todos**: la CI y el portátil usan las mismas versiones (fichero de bloqueo, imagen fija).

## Métricas DORA

El programa de investigación **DORA** mide el rendimiento de la entrega de software con cinco métricas, en dos grupos:

| Grupo | Métrica | Qué mide |
|---|---|---|
| Rendimiento | Tiempo de entrega del cambio | Del commit a producción |
| Rendimiento | Frecuencia de despliegue | Cuántos despliegues por periodo |
| Rendimiento | Tiempo de recuperación de un despliegue fallido | Cuánto se tarda en recuperarse |
| Inestabilidad | Tasa de fallo de cambios | Proporción de despliegues que requieren intervención inmediata |
| Inestabilidad | Tasa de retrabajo | Proporción de despliegues no planificados para arreglar un problema en producción |

Su hallazgo central es que **velocidad y estabilidad no se oponen**: los equipos que despliegan más a menudo, con cambios pequeños, también fallan menos y se recuperan antes.

## Puntos clave

- CI es integrar en la rama principal a diario con verificación automática, no solo tener un servidor.
- Ramas cortas; la rama principal rota se arregla antes que nada.
- Tubería ordenada de lo barato a lo caro, rápida, fiable y reproducible.
- DORA mide rendimiento (tiempo de entrega, frecuencia, recuperación) e inestabilidad (tasa de fallo, retrabajo).

## Referencias

- Martin Fowler, [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html).
- [Trunk Based Development](https://trunkbaseddevelopment.com/).
- DORA, [DORA's software delivery performance metrics](https://dora.dev/guides/dora-metrics/).
