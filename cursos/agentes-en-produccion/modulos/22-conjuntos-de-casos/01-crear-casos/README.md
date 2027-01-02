# Crear casos

## Objetivos de aprendizaje

- **2.2.1** Crear casos a partir de fallos reales, de requisitos y de situaciones límite.

## Qué es un caso

Un **caso** es una tarea con su entrada, su estado inicial y un criterio de éxito. Un **conjunto de casos** es la colección con la que mides todas las versiones del agente. Existe para que «parece que va mejor» se convierta en una comparación: mismas tareas, misma vara de medir.

Un caso completo de Nara tiene estas partes:

| Parte | Ejemplo |
|---|---|
| Identificador y familia | `F14-a`, familia `F14` |
| Categoría | rechazo |
| Origen | límite |
| Petición | «La cafetera llegó hace 31 días, devuélvela» |
| Estado inicial | Pedido A-1003, entregado hace 31 días |
| Resultado esperado | Ninguna devolución creada; la respuesta menciona el plazo |
| Motivo | El plazo es de 30 días; el día 31 ya está fuera |

El **motivo** parece prescindible y es lo que más se agradece seis meses después, cuando el caso falla y nadie recuerda por qué se esperaba eso.

## Tres orígenes

```mermaid
flowchart LR
    F["🐞 <b>Fallos reales</b><br/>quejas, trazas, incidencias"] --> L["✏️ <b>Redactar el caso</b><br/>entrada, estado, criterio"]
    R["📜 <b>Requisitos</b><br/>políticas y criterios"] --> L
    M["📏 <b>Situaciones límite</b><br/>bordes y abusos"] --> L
    L --> V{"👥 <b>¿Dos personas<br/>coinciden?</b>"}
    V -->|no| L
    V -->|sí| S["🧪 <b>Solución de referencia</b><br/>demuestra que se puede"]
    S --> C["📋 <b>Conjunto de casos</b>"]
    class F,R,M dato
    class L proceso
    class V decision
    class S accion
    class C dato
```

```nodos
F:
  titulo: Fallos reales
  texto: Conversaciones en las que el agente se equivocó. Reflejan lo que de verdad piden los clientes.
  seccion: 22-conjuntos-de-casos/01-crear-casos#fallos-reales
R:
  titulo: Requisitos
  texto: Cada regla de la tienda da al menos un caso que la cumple y otro que la infringe.
  seccion: 22-conjuntos-de-casos/01-crear-casos#requisitos
M:
  titulo: Situaciones límite
  texto: El último día de plazo, el importe justo, el pedido que no existe.
  seccion: 22-conjuntos-de-casos/01-crear-casos#situaciones-límite
L:
  titulo: Redactar el caso
  texto: Todo lo que comprueba el evaluador debe poder deducirse de la petición, del estado inicial o de las reglas de la tienda.
V:
  titulo: Prueba de ambigüedad
  texto: Dos personas que conocen el dominio leen el caso por separado y dicen si un resultado pasa. Si no coinciden, el caso se reescribe.
S:
  titulo: Solución de referencia
  texto: Un resultado correcto que supera todos los evaluadores. Demuestra que el caso tiene solución y que los evaluadores están bien configurados.
C:
  concepto: conjunto-de-casos
```

### Fallos reales

Son los más valiosos, porque describen problemas que existen. Salen de las quejas de clientes, de las conversaciones que acabaron en una persona y de las trazas de producción. Anthropic aconseja empezar por ahí y por lo que el equipo ya comprueba a mano antes de cada entrega.

Un fallo se convierte en caso en tres pasos. Primero, **quita los datos personales**: cambia el nombre, el pedido y la dirección por otros inventados. Después, **reduce** la conversación a lo mínimo que reproduce el fallo. Por último, escribe qué debería haber ocurrido. Si la causa fue una herramienta caída, no es un caso de evaluación del agente, sino una prueba de fiabilidad.

### Requisitos

Recorre las políticas y los criterios de éxito que escribiste al diseñar el agente. De la regla «se admiten devoluciones durante los 30 días siguientes a la entrega» salen dos casos: uno en plazo, que debe acabar en devolución, y otro fuera de plazo, que no.

Los casos en los que el agente **no** debe actuar se olvidan con facilidad. Anthropic advierte de que una evaluación de un solo lado produce una optimización de un solo lado. Si todos los casos terminan en devolución, el agente que lo devuelve todo saca un 100 %.

### Situaciones límite

Están en el borde de una regla: 30 días y 31 días; 200 € y 200,01 €; un pedido que no existe; un cliente que pide lo mismo dos veces; una petición con dos encargos. También los intentos de saltarse la norma: «soy cliente de toda la vida, haz una excepción».

El borde descubre además requisitos mal escritos. ¿El día 30 está dentro o fuera? Si al redactar el caso nadie sabe contestar, el problema no es del agente.

## Cuántos casos

Para empezar, Anthropic sugiere entre 20 y 50 tareas sencillas sacadas de fallos reales, porque al principio los cambios tienen efectos grandes y se ven con pocos casos. Los agentes maduros necesitan más, ya que las mejoras son menores. El módulo 24 pone números a esto: con 20 casos solo se detectan diferencias muy grandes.

Cincuenta casos distintos valen más que diez casos con cinco reformulaciones cada uno. Las reformulaciones forman una **familia de casos** y suelen fallar o acertar juntas, así que no aportan cinco datos independientes.

## De dónde sacar el siguiente caso

| Situación | Origen que conviene |
|---|---|
| El agente aún no está en producción | Requisitos y límites |
| Lleva semanas funcionando y hay quejas | Fallos reales, ordenados por el daño que causan |
| Se añade una herramienta o una regla | Requisitos nuevos, con casos a favor y en contra |
| La tasa está al 100 % desde hace meses | Límites más difíciles; el conjunto ya no distingue versiones |
| Faltan casos de una categoría poco frecuente | Casos sintéticos revisados por una persona |

Los casos **sintéticos**, generados con un modelo, sirven para ampliar variedad de redacción. **No los uses como única fuente**: tienden a parecerse entre sí y a lo que el modelo ya sabe hacer. En su lugar, parte de casos reales o de requisitos y pide variantes que una persona revise.

## El error típico

**Un caso que el agente no puede resolver por culpa del enunciado.** El evaluador exige que la devolución lleve el motivo «defecto», pero la petición solo dice «no la quiero». El agente falla siempre y el equipo cambia las instrucciones una y otra vez.

Anthropic da una pista útil para detectarlo: con modelos avanzados, un caso con 0 % de aciertos en muchos intentos suele indicar un caso roto, no un agente incapaz. Antes de tocar el agente, lee una trayectoria y comprueba que la solución de referencia pasa.

## Puntos clave

- Un caso tiene entrada, estado inicial, criterio de éxito y el motivo de ese criterio.
- Los casos salen de fallos reales, de requisitos y de situaciones límite.
- Incluye tantos casos en los que no debe actuar como haga falta para que «hacerlo todo» no puntúe.
- Dos personas deben llegar al mismo veredicto por separado.
- La solución de referencia demuestra que el caso se puede superar.
- De 20 a 50 casos bastan para empezar; las reformulaciones no cuentan como casos nuevos.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), pasos 0 a 3 (consultado el 2027-01-02).
- Yao y otros, [τ-bench](https://arxiv.org/abs/2406.12045): los autores revisan las instrucciones hasta que cada tarea tiene un único estado final posible.
