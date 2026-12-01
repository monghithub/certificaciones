# Medir la plataforma

## Objetivos de aprendizaje

- **4.1** Elegir qué medir en una plataforma.
- **4.2** Definir las cinco métricas DORA.
- **4.3** Interpretarlas con un ejemplo.
- **4.4** Evitar los malos usos de las métricas.

## Qué medir

El libro blanco de la CNCF agrupa la medición en tres categorías:

| Categoría | Ejemplos |
|---|---|
| Satisfacción y productividad | Encuestas, uso activo, retención |
| Eficiencia de la organización | Tiempo desde que se pide algo hasta que se tiene, tiempo del primer cambio de una persona nueva |
| Entrega de producto | Métricas DORA |

## Las métricas DORA

DORA publica hoy **cinco** métricas:

| Métrica | Grupo | Qué mide |
|---|---|---|
| *Change lead time* | Rendimiento | Tiempo desde que se confirma un cambio hasta que está en producción |
| *Deployment frequency* | Rendimiento | Cada cuánto se despliega |
| *Failed deployment recovery time* | Rendimiento | Tiempo en recuperarse de un despliegue fallido |
| *Change fail rate* | Inestabilidad | Proporción de despliegues que exigen intervenir |
| *Deployment rework rate* | Inestabilidad | Proporción de despliegues no planificados por un incidente |

Sustituyen al modelo anterior de cuatro: el tiempo de recuperación se precisó y se añadió la tasa de retrabajo.

**Ejemplo.** En un mes, 40 despliegues: 4 exigieron corrección inmediata y 2 fueron no planificados por un incidente.

- *Change fail rate*: 4 / 40 = **10 %**.
- *Deployment rework rate*: 2 / 40 = **5 %**.
- *Deployment frequency*: 40 al mes, unos **2 por día laborable** (con 20 días).

```mermaid
flowchart LR
    O["<b>Objetivo</b><br/>entregar antes y con menos fallos"]
    M["<b>Métricas</b><br/>rendimiento e inestabilidad"]
    H["<b>Hipótesis</b><br/>qué frena"]
    C["<b>Cambio</b><br/>en la plataforma"]
    O --> M
    M --> H
    H --> C
    C -.-> M
    class O idea
    class M dato
    class H decision
    class C accion
    class M foco
```

```nodos
O:
  titulo: Objetivo
  texto: Se mide para mejorar algo concreto.
M:
  concepto: metricas-dora
H:
  titulo: Hipótesis
  texto: La métrica dice dónde mirar; la causa hay que investigarla con las personas.
C:
  titulo: Cambio
  texto: Se aplica y se vuelve a medir.
```

## Malos usos

- **Comparar equipos** con contextos distintos.
- **Convertir la métrica en objetivo**: se desplegarán cambios vacíos.
- **Evaluar a personas** con ellas.
- **Mirar solo el rendimiento** sin la inestabilidad.

## Puntos clave

- Mide satisfacción, eficiencia y entrega.
- DORA tiene cinco métricas, en dos grupos.
- Rendimiento e inestabilidad se miran juntos.
- Sirven para mejorar el sistema, no para juzgar personas.

## Referencias

- DORA, [métricas](https://dora.dev/guides/dora-metrics/).
- CNCF, [libro blanco de plataformas](https://tag-app-delivery.cncf.io/whitepapers/platforms/).
