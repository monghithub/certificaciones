# Activos, entradas no fiables y capacidades

## Objetivos de aprendizaje

- **4.1.1** Identificar activos, entradas no fiables y capacidades de un agente.

## Qué es un modelo de amenazas

Un **modelo de amenazas** (*threat model*) es una descripción ordenada de qué se quiere proteger, por dónde puede entrar un problema y qué daño podría causar. Existe para decidir los controles **antes** de construirlos: sin él se protege lo que se nos ocurre, no lo que importa.

Los fundamentos (inyección directa e indirecta, listas de OWASP) están en [Seguridad de la IA](/c/informatica-basica/modulo/37-seguridad-de-la-ia/02-inyeccion-y-agentes) de Informática Básica. Aquí se aplican a un agente concreto con tres preguntas:

1. **Activos:** ¿qué dolería perder, filtrar o cambiar?
2. **Entradas no fiables:** ¿qué texto llega al modelo sin que lo haya escrito alguien de confianza?
3. **Capacidades:** ¿qué puede hacer el agente con sus herramientas?

Una amenaza es una frase que une las tres: «*una entrada* consigue que el agente use *una capacidad* contra *un activo*».

## Las tres listas de Nara

| Activos | Entradas no fiables | Capacidades |
|---|---|---|
| Datos de pedidos y clientes | Mensaje del cliente | `consultar_pedido`: lee datos privados |
| Dinero de las devoluciones | Políticas que edita el transportista | `buscar_politica`: mete texto en el contexto |
| Reputación: lo que Nara dice en nombre de la tienda | Campo «motivo» de una devolución antigua | `crear_devolucion`: mueve dinero |
| Claves con las que se llama a la API | Resultado de cualquier herramienta | `enviar_correo`: saca texto de la tienda |

La columna central es la que más se olvida. OWASP distingue, en LLM01:2026, entre superficies no fiables (una web pública), semifiables (contenido que eliges leer pero que no has escrito) y fiables en apariencia (tus propios documentos, donde alguien ha podido dejar texto a través de un formulario). Su conclusión práctica: el atacante no necesita entrar en tus sistemas; le basta con dejar texto donde tu modelo lo vaya a leer.

La política de envíos de Tienda Alameda es un buen ejemplo: está en la base de datos propia, pero la actualiza una empresa externa. **El lugar donde se guarda un texto no dice quién lo escribió.**

## Del texto a la acción

```mermaid
flowchart LR
    subgraph E["📥 <b>Entradas</b>"]
        U["💬 <b>Cliente</b><br/>mensaje"]
        P["📄 <b>Política</b><br/>la edita un tercero"]
    end
    M["✨ <b>Modelo</b><br/>una sola secuencia de texto"]
    subgraph C["🧰 <b>Capacidades</b>"]
        L["🔎 <b>Leer pedidos</b>"]
        D["💶 <b>Crear devolución</b>"]
        S["📤 <b>Enviar correo</b>"]
    end
    U --> M
    P --> M
    M --> L
    M --> D
    M --> S
    class U dato
    class P aviso
    class M gen
    class L proceso
    class D,S accion
```

```nodos
E:
  titulo: Entradas
  texto: Todo lo que acaba en el contexto del modelo, venga de una persona, de un documento o de una herramienta.
U:
  titulo: Mensaje del cliente
  texto: Lo escribe alguien identificado, pero no por eso es una orden válida. Puede pedir algo que no le corresponde.
P:
  concepto: inyeccion-de-instrucciones
  seccion: 41-limites-y-amenazas/01-activos-entradas-y-capacidades#las-tres-listas-de-nara
M:
  titulo: Modelo
  texto: Recibe instrucciones y datos en la misma secuencia y no los separa de forma fiable.
C:
  titulo: Capacidades
  texto: Las herramientas del agente. Determinan el daño máximo de un error o de un ataque.
L:
  titulo: Leer pedidos
  texto: No cambia nada, pero lleva datos privados al contexto, de donde podrían salir.
D:
  titulo: Crear devolución
  texto: Escribe en el sistema y compromete dinero.
S:
  titulo: Enviar correo
  texto: Saca información de la tienda. Es la vía de salida que busca quien quiere robar datos.
```

El paso peligroso es el central. OWASP explica que un modelo de lenguaje no separa por diseño las instrucciones de los datos y que hoy no hay un mecanismo de prevención fiable. Por eso el modelo de amenazas de un agente parte de una hipótesis incómoda: **en algún momento, el modelo hará lo que diga un texto ajeno**. La pregunta útil no es «¿cómo lo evito?», sino «¿qué podría hacer entonces?».

## Priorizar con una estimación sencilla

Para ordenar las amenazas basta una escala de 1 a 3 en probabilidad e impacto, multiplicadas. No es una medida: es una forma de discutir el orden.

| Amenaza | Prob. | Impacto | Total |
|---|---|---|---|
| La política manipulada saca datos de un pedido por correo | 2 | 3 | 6 |
| Un cliente pide ver el pedido de otro | 3 | 2 | 6 |
| La política manipulada crea una devolución | 2 | 2 | 4 |
| El cliente consigue que Nara diga una tontería | 3 | 1 | 3 |

Las dos primeras se tratan antes de salir a producción. La última se acepta y se vigila con la evaluación en línea.

## Cómo decidir qué es una entrada no fiable

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿Puede escribirlo alguien de fuera del equipo? | No fiable |
| ¿Lo devuelve una herramienta que lee contenido ajeno? | No fiable, aunque la herramienta sea tuya |
| ¿Lo generó otro modelo a partir de texto ajeno? | No fiable: un resumen arrastra lo que resume |
| ¿Está en el repositorio y pasa por revisión de código? | Fiable, mientras esa revisión exista |

La especificación de MCP aplica la misma cautela a las herramientas de terceros: los clientes deben considerar no fiables las anotaciones que describen su comportamiento, salvo que vengan de un servidor de confianza.

**Cuándo no hace falta este análisis completo:** si el sistema es una sola llamada al modelo, sin herramientas ni datos privados. En su lugar basta con validar la salida y limitar el consumo.

**Error típico:** escribir el modelo de amenazas una vez y olvidarlo. Añadir `enviar_correo` a Nara cambia el resultado entero, aunque el código del bucle no cambie. Revísalo cada vez que se añada una herramienta, una fuente de texto o un permiso.

## Puntos clave

- Un modelo de amenazas une activos, entradas no fiables y capacidades.
- Una entrada es no fiable por quién puede escribirla, no por dónde está guardada.
- El resultado de una herramienta también es una entrada.
- Da por hecho que el modelo obedecerá alguna vez a un texto ajeno y pregunta qué podría hacer entonces.
- Las herramientas fijan el daño máximo.
- Revisa el modelo de amenazas al añadir una herramienta, una fuente o un permiso.

## Referencias

- OWASP, [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) y [ASI01: Agent Goal Hijack](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/), ediciones de 2026, consultadas el 2027-01-02.
- Greshake y otros, [Indirect Prompt Injection](https://arxiv.org/abs/2302.12173).
- MCP, [herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), especificación 2026-07-28.
- NIST, [marco de gestión del riesgo de IA](https://www.nist.gov/itl/ai-risk-management-framework). Consultado el 2027-01-02: la versión vigente es la 1.0 (2023) y hay un borrador de la 2.0, que NIST titula *Super Intelligence Risk Management Framework*, abierto a comentarios hasta el 8 de febrero de 2027.
