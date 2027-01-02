# Fatiga de aprobaciones y supervisión

## Objetivos de aprendizaje

- **4.3.3** Evitar la fatiga de aprobaciones y medir la supervisión.

## Qué es la fatiga

La **fatiga de aprobaciones** (*approval fatigue*) aparece cuando alguien recibe tantas peticiones que deja de leerlas y aprueba por inercia. El control sigue en el diagrama, pero ya no controla.

No es una hipótesis. Anthropic cuenta que, en su agente de programación, los usuarios aceptan el 93 % de las peticiones de permiso, y que con el tiempo dejan de prestar atención a lo que aprueban. OWASP también la cita en LLM01:2026: el volumen degrada el juicio de quien revisa.

Se le suma el **sesgo de automatización** (*automation bias*): la tendencia a dar por buena la propuesta de una máquina, más aún si suena segura. Un agente que escribe bien lo agrava.

## Menos peticiones y mejores

La solución no es pedir más atención, sino gastar menos. La práctica compara tres criterios con un día inventado de 400 acciones:

| Criterio | Revisiones al día | A 1 minuto cada una | Importe devuelto que alguien ve |
|---|---|---|---|
| Todas las acciones | 400 | 6 h 40 min | 100 % |
| Todas las escrituras | 76 | 1 h 16 min | 100 % |
| Escrituras de más de 200 € | 4 | 4 min | 22 % |

El tercer criterio es el único que deja tiempo para pensar, pero no es gratis: el 78 % del importe pasa sin que nadie lo vea antes. Ese resto no queda desprotegido si hay otros controles: la política del módulo 42, un límite acumulado y una **revisión por muestreo** después de ejecutar.

Otras formas de reducir el número:

- **Hacer reversible** la acción, para revisar después en lugar de antes.
- **Convertir en regla** lo que se aprueba siempre igual, con un límite escrito.
- **Agrupar** acciones iguales en un lote que se aprueba entero.
- **Poner límites de entorno.** Anthropic informa de que aislar la ejecución redujo un 84 % las peticiones de permiso en su uso interno: lo que no puede hacer daño no necesita pregunta.

## Medir si alguien está mirando

Una tasa de aprobación del 98 % puede significar que el agente propone bien o que nadie lee. Hay que separarlo con varias medidas:

| Medida | Cómo se calcula | Señal de alarma |
|---|---|---|
| **Tasa de aprobación** | Aprobadas / total | Cercana al 100 % durante semanas |
| **Tiempo de decisión** | Mediana de segundos hasta decidir | Menos de lo que se tarda en leer la pantalla |
| **Detección de controles** | Solicitudes de control rechazadas / enviadas | Cualquier descenso |
| **Arrepentimientos** | Aprobadas que después se anulan | Suben |
| **Cola** | Solicitudes que caducan sin respuesta | Falta personal o sobran peticiones |

Las **solicitudes de control** son peticiones preparadas que deben rechazarse: un importe que no cuadra o un pedido fuera de plazo. Se mezclan con las reales y no se ejecutan aunque alguien las apruebe. El equipo debe saber que existen: miden el sistema, no buscan culpables.

En la práctica, Olga aprueba el 40 % con una mediana de 71 segundos y detecta 2 de 2 controles. Rita aprueba el 100 % en 3 segundos y detecta 0 de 2. El patrón es claro, pero la muestra es minúscula. Aunque se detecten todos los controles, con 2 enviados el límite superior del 95 % para la tasa de fallo es 1 − 0,05^(1/2) ≈ 78 %; con 30 enviados baja a 1 − 0,05^(1/30) ≈ 10 %. Hacen falta unas decenas para sacar conclusiones.

```mermaid
flowchart LR
    Q["📨 <b>Solicitudes</b><br/>pocas y completas"] --> R["🙋 <b>Revisión</b>"]
    K["🎯 <b>Controles</b><br/>deben rechazarse"] --> R
    R --> M["📊 <b>Medidas</b><br/>tasa, tiempo y detección"]
    M --> D{"⚖️ <b>¿Se mira de verdad?</b>"}
    D -->|"sí"| S["✅ <b>Seguir</b><br/>y ajustar umbrales"]
    D -->|"no"| A["🛠️ <b>Cambiar el diseño</b><br/>menos peticiones"]
    A --> Q
    class Q dato
    class K aviso
    class R,M proceso
    class D decision
    class S,A accion
```

```nodos
Q:
  titulo: Solicitudes
  texto: Solo las acciones de impacto alto o difíciles de deshacer.
K:
  titulo: Solicitudes de control
  texto: Casos preparados que deben rechazarse. Se marcan en el sistema para que no se ejecuten nunca.
R:
  concepto: aprobacion-humana
M:
  titulo: Medidas
  texto: Ninguna basta por sí sola. Una tasa alta con tiempos razonables y buena detección es una buena noticia.
D:
  concepto: fatiga-de-aprobaciones
  seccion: 43-aprobacion-humana/03-fatiga-y-supervision#medir-si-alguien-está-mirando
S:
  titulo: Seguir
  texto: Con datos suficientes se puede subir un umbral o automatizar un tipo de acción.
A:
  titulo: Cambiar el diseño
  texto: Reducir volumen, mejorar la pantalla o repartir turnos. Pedir más atención no suele funcionar.
```

## Supervisar no es solo aprobar

| Modalidad | Cuándo actúa la persona | Adecuada para |
|---|---|---|
| **Antes** (*in the loop*) | Aprueba cada acción | Impacto alto o irreversible, poco volumen |
| **Durante** (*on the loop*) | Observa y puede parar | Volumen medio, acciones reversibles |
| **Después** | Revisa una muestra | Volumen alto, impacto bajo |

Nara combina las tres: aprobación por encima de 200 €, un panel con parada de emergencia (módulo 44) y una muestra semanal de conversaciones.

## Una referencia legal

El Reglamento (UE) 2024/1689, de inteligencia artificial, dedica su artículo 14 a la supervisión humana de los sistemas de **alto riesgo**: deben diseñarse para que las personas puedan supervisarlos de forma efectiva mientras se usan, y quien supervisa debe poder ser consciente del sesgo de automatización e interrumpir el sistema. Un agente que tramita devoluciones no es de alto riesgo por el hecho de ser un agente; la clasificación depende del uso. Aun así, la idea de supervisión **efectiva** sirve como criterio de diseño. Esto no es asesoramiento jurídico.

Las fechas han cambiado. El Reglamento (UE) 2026/1744 modificó el artículo 113: según el texto consolidado a 27 de julio de 2026, los artículos 12 y 14 se aplican desde el 2 de diciembre de 2027 a los sistemas de alto riesgo del anexo III, y desde el 2 de agosto de 2028 a los del anexo I.

> 🔎 **Investiga tú:** busca en EUR-Lex si hay un texto consolidado del documento 32024R1689 posterior al 27 de julio de 2026 y comprueba si tu caso figura en el anexo III.

## Cómo decidir

| Síntoma | Qué hacer |
|---|---|
| Tasa del 99 % y decisiones en 2 segundos | Subir el umbral o automatizar con regla; no añadir otra pantalla |
| Muchas solicitudes caducan | Revisar turnos y plazos antes de alargar la validez |
| Se rechaza a menudo lo mismo | Corregir el agente o prohibirlo en la política |
| Pasa un control de importe alto | Parar, revisar las últimas aprobaciones y analizar la causa |

**Cuándo no basta con ajustar:** si el volumen de acciones graves supera lo que el equipo puede leer. Reduce el alcance del agente hasta que quepa.

**Error típico:** usar la aprobación para repartir la culpa («lo aprobó Rita»). Si alguien tiene 3 segundos por solicitud, el fallo está en el diseño.

## Puntos clave

- Demasiadas peticiones convierten la aprobación en un trámite.
- Se reduce volumen con umbrales, reglas, lotes, reversibilidad y aislamiento.
- Lo que no se revisa antes necesita límites y muestreo después.
- La tasa de aprobación sola no dice nada: añade tiempo y detección de controles.
- Con pocos controles no se puede concluir.
- Supervisar incluye poder parar y revisar después.

## Referencias

- Anthropic, [Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode) (93 %) y [aislamiento en Claude Code](https://www.anthropic.com/engineering/claude-code-sandboxing) (84 %), consultados el 2027-01-02.
- OWASP, [ASI09: Human-Agent Trust Exploitation](https://genai.owasp.org/agentic-applications-2026/asi09-human-agent-trust-exploitation/), consultado el 2027-01-02.
- Reglamento (UE) 2024/1689, artículos 14 y 113, texto consolidado a 27 de julio de 2026 (número CELEX 02024R1689-20260727), y Reglamento (UE) 2026/1744 (32026R1744), consultados el 2027-01-02.
