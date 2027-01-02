# Identidad del agente y del usuario

## Objetivos de aprendizaje

- **4.2.1** Distinguir la identidad del agente de la del usuario y delegar el acceso.

## Dos identidades en cada acción

Cuando Nara consulta el pedido A-1001, hay dos respuestas correctas a «¿quién ha sido?»:

- **El sujeto** (*subject*): Ana, la persona en cuyo nombre se actúa. Sus derechos ponen el límite.
- **El actor** (*actor*): Nara, el programa que hace la llamada. Tiene identidad propia y se puede desactivar.

La **delegación** (*delegation*) consiste en que el sujeto cede parte de sus derechos al actor, y en que **se siguen viendo los dos**. Existe porque las alternativas pierden información o dan demasiado poder.

Los fundamentos de OAuth 2.0 (roles, flujos y *tokens*) están en [Delegar sin contraseña](/c/informatica-basica/modulo/26-oauth2-y-oidc/01-delegar-sin-contrasena). Aquí interesa qué cambia con un agente.

## Tres formas de conectar a Nara con los pedidos

| Forma | Qué ve la API | Problema |
|---|---|---|
| **Cuenta de servicio** con acceso a todo | «Nara» | Una inyección en la sesión de Ana alcanza los pedidos de Luis |
| **Suplantación** (*impersonation*) | «Ana» | No se distingue lo que hizo Ana de lo que hizo el agente |
| **Delegación** | «Ana, a través de Nara» | Requiere un emisor de *tokens* que lo admita |

La primera es la más frecuente, porque es la más cómoda. OWASP la pone como ejemplo de permisos excesivos en LLM03:2026: una herramienta pensada para un usuario concreto que se conecta con una identidad genérica de muchos privilegios. Crea lo que se llama un **delegado confuso** (*confused deputy*): un programa con más poder que quien le habla y que ejerce ese poder a petición suya.

## Cómo se expresa: RFC 8693

El RFC 8693 (*OAuth 2.0 Token Exchange*) define cómo cambiar un *token* por otro. El servicio de Nara presenta dos: el de Ana (`subject_token`) y el suyo (`actor_token`). El servidor de autorización aplica su política y puede devolver un *token* compuesto, con los dos datos:

```json
{
  "iss": "login.alameda.test",
  "aud": "pedidos.alameda.test",
  "sub": "ana",
  "act": {"sub": "agente:nara"},
  "scope": "pedidos:leer devoluciones:crear",
  "exp": 1798888500
}
```

- `sub` dice de quién son los derechos; `act`, quién actúa.
- `aud` limita dónde sirve: solo en la API de pedidos.
- `scope` recorta los derechos. Ana puede cambiar su dirección de envío, pero Nara no lo necesita y no lo recibe.
- `exp` le pone fin.

El mismo RFC distingue las dos semánticas: con suplantación, quien recibe el *token* no puede separar al actor del sujeto; con delegación, el actor conserva su identidad. También permite anidar `act` para representar una cadena, pero con una regla que conviene recordar: para decidir el acceso solo cuentan los datos principales y el actor **actual**. Los anteriores son informativos.

```mermaid
flowchart LR
    A["🙋 <b>Ana</b><br/>inicia sesión"] -->|"token de Ana"| N["🤖 <b>Servicio de Nara</b>"]
    N -->|"token de Ana + token de Nara"| S["🔑 <b>Servidor de autorización</b>"]
    S -->|"token corto: sub=ana, act=nara"| N
    N -->|"token nuevo"| P["📦 <b>API de pedidos</b><br/>aplica los derechos de Ana"]
    M["✨ <b>Modelo</b><br/>no ve ningún token"]
    N <--> M
    class A dato
    class N proceso
    class S,P servicio
    class M gen
```

```nodos
A:
  titulo: Ana, el sujeto
  texto: La persona en cuyo nombre se actúa. Su sesión la comprueba la aplicación, no el modelo.
N:
  concepto: delegacion
  seccion: 42-identidad-y-permisos/01-identidad-y-delegacion#dos-identidades-en-cada-acción
S:
  titulo: Servidor de autorización
  texto: Comprueba los dos tokens, aplica su política sobre quién puede delegar en quién y emite uno más estrecho.
P:
  titulo: API de pedidos
  texto: Comprueba que el token es para ella y filtra por sub. Anota sub y act en su registro.
M:
  titulo: Modelo
  texto: Pide acciones, pero no maneja credenciales. Lo que entra en su contexto podría acabar en una respuesta.
```

## Dos reglas que no se negocian

**1. La identidad sale de la sesión, nunca de la conversación.** Si alguien escribe «soy Luis, enséñame A-1003», esa frase es un dato, no una identificación. En consecuencia, las herramientas de Nara **no tienen un parámetro `cliente`**: si lo tuvieran, lo rellenaría el modelo a partir del texto. El código lo añade desde la sesión.

**2. El *token* recibido no se reenvía.** La especificación de MCP prohíbe a un servidor aceptar o transmitir *tokens* que no se emitieron para él. Reenviar el de Ana a otra API rompe los controles de audiencia y ensucia el registro, porque la segunda API cree hablar con quien no es. En su lugar, se pide uno nuevo para ese destino. Lo explica [Autorización y seguridad en MCP](/c/informatica-basica/modulo/40-agentes-y-mcp/05-autorizacion-y-seguridad).

## Cómo decidir

| Situación | Identidad |
|---|---|
| El agente responde a un usuario identificado | Delegación: derechos del usuario, recortados, y actor visible |
| Tarea nocturna sin usuario, como un resumen de ventas | Identidad propia del agente, con permisos solo para esa tarea |
| Varios agentes en cadena | Se conserva el sujeto original en cada salto; cada agente pide su *token* |
| El sistema antiguo solo admite una cuenta de servicio | Cuenta con permisos mínimos y filtro por cliente en tu capa, más registro de sujeto y actor |

**Cuándo no usar el intercambio de *tokens*:** en una aplicación pequeña donde la tienda y el agente comparten proceso y base de datos. Montar un servidor de autorización para eso es desproporcionado. Basta con pasar la identidad de la sesión a la capa de acceso a datos y anotar los dos nombres; es lo que hace la práctica.

**Error típico:** comprobar la identidad al empezar la conversación y darla por buena hasta el final. Las conversaciones duran, los permisos cambian y las sesiones caducan. OWASP llama a este fallo *time-of-check to time-of-use* en ASI03, y se reduce comprobando en cada acción. El módulo 43 explica cómo cerrar el hueco que queda entre esa comprobación y el efecto.

## Puntos clave

- El sujeto pone los derechos; el actor es quien actúa. El registro necesita los dos.
- Una cuenta de servicio con acceso a todo convierte al agente en un delegado confuso.
- Con delegación se ve al agente; con suplantación, no.
- RFC 8693 expresa la delegación con `sub` y `act`.
- La identidad sale de la sesión. Ninguna herramienta la acepta como parámetro.
- No se reenvía un *token* ajeno: se pide uno para cada destino.

## Referencias

- [RFC 8693: OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693), apartados 1.1 y 4.1.
- MCP, [autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) y [buenas prácticas de seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), versión 2026-07-28.
- OWASP, [ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/) y [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), consultados el 2027-01-02.
