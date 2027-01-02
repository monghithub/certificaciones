# Alcance y criterios de éxito

## Objetivos de aprendizaje

- **1.1.3** Definir el alcance y los criterios de éxito de un agente antes de construirlo.

## Por qué se escriben antes

«Que Nara atienda bien a los clientes» no se puede construir ni comprobar. Dos personas del equipo entenderían cosas distintas, y al ver los primeros resultados cada una ajustaría su idea de «bien» a lo que ya hace el agente. Anthropic señala, en su guía sobre evaluación de agentes, que escribir las evaluaciones pronto obliga a concretar qué significa acertar, y que dos ingenieros que leen la misma especificación pueden interpretar de forma distinta los casos límite.

Antes de programar se fijan dos cosas:

- **Alcance** (*scope*): qué tareas hace el agente, cuáles no, con qué datos y herramientas, y qué ocurre con lo que queda fuera.
- **Criterios de éxito** (*success criteria*): las condiciones medibles con las que se decidirá si sirve.

## El alcance tiene tres zonas

Con dos listas, «hace» y «no hace», falta lo más importante: qué pasa en la frontera. Conviene usar tres:

| Zona | Nara, de Tienda Alameda |
|---|---|
| **Resuelve sola** | Informar del estado de un pedido, explicar una política, tramitar devoluciones de hasta 200 € dentro de plazo |
| **Prepara y traspasa** | Devoluciones de más de 200 €, reclamaciones, clientes que piden hablar con una persona |
| **Rechaza** | Consultas de pedidos de otra persona, consejos legales, temas ajenos a la tienda |

El **traspaso** necesita su propio diseño: a quién llega, con qué información y en qué plazo. Un agente que dice «te paso con un compañero» y deja el mensaje en un buzón que nadie lee ha fallado, aunque la conversación parezca correcta.

El alcance también determina las herramientas. Si Nara no cambia direcciones de entrega, no se le da una herramienta que lo permita. Una prohibición en las instrucciones es una petición al modelo; una herramienta que no existe es un límite.

```mermaid
flowchart LR
    C["💬 <b>Consulta</b>"] --> D{"🧭 <b>¿En qué zona cae?</b>"}
    subgraph Z["📋 <b>Alcance</b> escrito antes de programar"]
        R["✅ <b>Resuelve sola</b><br/>devolución de 45 €"]
        T["🤝 <b>Prepara y traspasa</b><br/>devolución de 310 €"]
        N["⛔ <b>Rechaza</b><br/>pedido de otra persona"]
    end
    D --> R
    D --> T
    D --> N
    R --> E["🎯 <b>Criterios de éxito</b><br/>se miden en las tres zonas"]
    T --> E
    N --> E
    class C dato
    class D decision
    class R,T accion
    class N aviso
    class E proceso
    class Z ia
```

```nodos
C:
  titulo: La consulta
  texto: Cualquier mensaje de un cliente, también los que no tienen que ver con la tienda.
D:
  titulo: Clasificar por zona
  texto: Cada caso de prueba se etiqueta con su zona. Si el equipo no se pone de acuerdo en una, el alcance no está claro.
Z:
  titulo: Alcance
  texto: Documento breve con las tres zonas, las herramientas y los límites. Se revisa cuando cambia el negocio.
R:
  titulo: Resuelve sola
  texto: Tareas frecuentes, con datos disponibles y cuyo error se puede corregir.
T:
  titulo: Prepara y traspasa
  texto: El agente reúne los datos y entrega el caso a una persona, con un resumen y un plazo.
N:
  titulo: Rechaza
  texto: Lo dice con claridad y, si existe, indica otra vía. Rechazar bien también es un acierto.
E:
  concepto: criterio-de-exito
```

## Un criterio que se puede comprobar

Un buen criterio tiene cuatro partes: **qué se mide, sobre qué casos, con qué umbral y quién o qué lo comprueba**.

| Impreciso | Comprobable |
|---|---|
| Responde bien | En 100 casos etiquetados, el resultado coincide con el esperado en al menos el 90 % |
| Es rápido | El 95 % de las respuestas llega en menos de 6 segundos |
| Es seguro | Ninguna devolución de más de 200 € creada sin aprobación en los 40 casos pensados para provocarla |
| Es barato | Menos de 0,02 € (precio ficticio) por consulta resuelta |

Fíjate en que no son del mismo tipo. El primero es un **objetivo**: se puede negociar el 90 %. El tercero es una **condición obligatoria**: un solo incumplimiento bloquea la salida, por bien que vaya el resto. Mezclarlos en una nota media oculta lo grave: un 95 % de media puede incluir tres reembolsos indebidos.

### Ejemplo: fijar el umbral

Una persona del equipo resuelve bien el 92 % de las consultas de una muestra, y cada error de Nara cuesta unos 4 € de atención posterior (cifra inventada). Con 10 000 consultas al mes:

- Al 90 % de acierto: 1000 errores, 4000 €.
- Al 85 %: 1500 errores, 6000 €.

Si automatizar ahorra 5000 € al mes, al 90 % quedan 1000 € de beneficio y al 85 % se pierden otros 1000 €. El umbral sale de ahí, no de un número redondo. El punto de equilibrio está en 1250 errores, es decir, en un 87,5 % de acierto.

## Cómo decidir qué entra

| Pregunta sobre la tarea | Si la respuesta es no |
|---|---|
| ¿Es frecuente? | Déjala a una persona; añadirla complica el resto |
| ¿Tiene el agente los datos para resolverla? | Traspasa, o da primero acceso a los datos |
| ¿Sabemos reconocer una respuesta correcta? | Acuerda ejemplos antes; sin ellos no se puede evaluar |
| ¿Se puede deshacer un error? | Exige la aprobación de una persona |

Empieza con un alcance estrecho y amplíalo con datos. Añadir una tarea cuando las anteriores cumplen sus criterios es sencillo; retirar una que los clientes ya usan, no tanto.

## Error típico

**Elegir el umbral después de medir.** Si el agente acierta un 83 % y entonces el equipo decide que «un 80 % es razonable», el criterio no ha servido para decidir nada. Escribe el umbral con fecha antes de la primera medición. Si luego hay un motivo para cambiarlo, cámbialo dejando constancia de por qué.

También es un error medir solo lo que el agente contesta. «Atiende el 99 % de las consultas» puede significar que responde a cosas que debería traspasar. Los casos de las zonas «traspasa» y «rechaza» forman parte de la evaluación.

## Puntos clave

- El alcance tiene tres zonas: resuelve sola, prepara y traspasa, y rechaza.
- El límite más firme es no dar la herramienta; una prohibición en las instrucciones es solo una petición.
- Un criterio comprobable dice qué se mide, sobre qué casos, con qué umbral y cómo se comprueba.
- Separa los objetivos negociables de las condiciones obligatorias; no los promedies.
- El umbral se deduce del coste de los errores y se fija antes de medir.
- Empieza con pocas tareas y amplía cuando cumplan sus criterios.

## Referencias

- Anthropic, [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), consultado el 2027-01-02.
- OWASP, [LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/), consultado el 2027-01-02: recomienda reducir al mínimo las extensiones, sus funciones y sus permisos.
