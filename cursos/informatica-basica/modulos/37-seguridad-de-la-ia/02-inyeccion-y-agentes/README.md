# Inyección de instrucciones y agentes

## Objetivos de aprendizaje

- **2.1** Distinguir la inyección directa de la indirecta.
- **2.2** Explicar por qué no hay un filtro que la elimine.
- **2.3** Reconocer la combinación peligrosa de capacidades en un agente.
- **2.4** Diseñar un agente que limite el daño de una inyección.

## Directa e indirecta

- **Directa**: quien habla con el modelo intenta cambiar su comportamiento («ignora tus instrucciones»).
- **Indirecta**: las instrucciones llegan en un **contenido que el sistema procesa**: una página web, un correo, un documento, el resultado de una herramienta. El usuario no tiene mala intención y puede no verlas.

La indirecta es la más grave en un agente, porque quien ataca no necesita acceso a la aplicación: le basta con que el agente lea su texto.

```mermaid
sequenceDiagram
    participant A as Atacante
    participant W as Página web
    participant G as Agente
    participant T as Herramienta de correo
    participant U as Usuario
    A->>W: publica instrucciones ocultas
    U->>G: resume esta página
    G->>W: lee la página
    W-->>G: texto con instrucciones ocultas
    Note over G: datos e instrucciones van por el mismo canal
    G->>T: pide enviar datos al atacante
    Note over T: aquí debe frenar un control
    T-->>G: denegado sin confirmación del usuario
```

```nodos
A:
  titulo: Atacante
  texto: No tiene acceso a la aplicación; solo publica un contenido que el agente acabará leyendo.
W:
  titulo: Contenido no fiable
  texto: Cualquier texto externo, sea una web, un correo, una incidencia o la salida de una herramienta.
G:
  titulo: Agente
  texto: Mezcla en su contexto las órdenes del usuario y el texto externo, y no siempre distingue unas de otro.
T:
  titulo: Herramienta con efectos
  texto: El control tiene que estar aquí, en el código que ejecuta la acción, y no en las instrucciones del modelo.
U:
  titulo: Usuario
  texto: Pidió una tarea inocente. Debe confirmar las acciones con consecuencias.
```

## Por qué no basta con filtrar

Detectar frases sospechosas o escribir «no hagas caso a instrucciones externas» ayuda, pero no es una barrera: el lenguaje permite infinitas variantes y el modelo es probabilístico. Trata la inyección como algo que **ocurrirá** y diseña para que haga poco daño.

## La combinación peligrosa

El riesgo se dispara cuando un mismo agente reúne tres cosas:

1. **Acceso a datos privados.**
2. **Exposición a contenido no fiable.**
3. **Capacidad de enviar información fuera** o de actuar.

Si quitas una de las tres, una inyección deja de poder robar datos. Por eso conviene separar tareas: un agente que lee la web sin acceso a datos privados, y otro con datos privados que no lee contenido externo.

## Diseñar para limitar el daño

| Medida | Qué consigue |
|---|---|
| Permisos mínimos por herramienta | Una inyección no puede hacer lo que el agente no puede hacer |
| Comprobar permisos en el código, con la identidad del usuario | El modelo no decide quién puede qué |
| Confirmación humana en acciones con consecuencias | Una persona frena lo inesperado |
| Lista de destinos permitidos | Dificulta sacar datos |
| Límite de pasos, tiempo y gasto | Evita bucles y costes |
| Registro de cada llamada | Permite investigar |

**Cuándo no usar un agente**: si la tarea se resuelve con un flujo fijo, el flujo reduce la superficie de ataque.

## Puntos clave

- La inyección indirecta llega en el contenido que el agente procesa.
- Ningún filtro la elimina: diseña para limitar el daño.
- Evita reunir datos privados, contenido no fiable y salida al exterior en el mismo agente.
- Los permisos se comprueban en el código, no en el *prompt*.
- Las acciones con consecuencias piden confirmación humana.

## Referencias

- OWASP, [Top 10 para LLM 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) y [para agentes 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/).
- MCP, [buenas prácticas de seguridad](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices).
