# Romper la combinación peligrosa

## Objetivos de aprendizaje

- **4.1.2** Romper la combinación de datos privados, contenido no fiable y salida al exterior.

## Las tres piezas

Un agente reúne la **combinación peligrosa** cuando tiene a la vez:

- **A. Contenido no fiable:** lee texto que puede haber escrito un atacante.
- **B. Datos privados:** accede a información que no debe salir.
- **C. Salida o cambio de estado:** puede enviar algo fuera o modificar un sistema.

Con las tres, un texto ajeno (A) puede ordenar que se lea un dato (B) y se envíe (C). Si falta una, ese robo no se completa. La idea ya aparece en [Inyección de instrucciones y agentes](/c/informatica-basica/modulo/37-seguridad-de-la-ia/02-inyeccion-y-agentes); aquí interesa **cómo se quita una pieza sin dejar al agente inútil**.

OWASP recoge dos versiones de esta regla en LLM01:2026: la «trifecta letal» de Simon Willison y la «regla de dos» de Meta AI. Según la segunda, tal como la resume OWASP, un agente con las tres piezas necesita la aprobación de una persona en cada acción, y uno con A y B o con A y C necesita una valoración explícita del riesgo que queda.

## Nara las reúne sin que nadie lo decidiera

La primera versión solo consultaba pedidos (B). Después se añadió `buscar_politica` con textos del transportista (A). Un mes más tarde, `enviar_correo` para mandar justificantes (C). Cada cambio era razonable por separado. La combinación apareció en la suma, y por eso se comprueba sobre **el conjunto** de herramientas y no sobre cada una.

## Qué pieza quitar

| Pieza | Cómo se quita | Qué se pierde | Conviene cuando |
|---|---|---|---|
| **A** | Solo entra texto revisado por el equipo | Contenido externo al día | El contenido cambia poco |
| **B** | El agente ve solo el pedido de la sesión, sin datos de contacto | Respuestas que cruzan información | El usuario ya conoce sus datos |
| **C** | El destino lo fija el código; las escrituras se confirman | Autonomía en esas acciones | Hay pocas acciones con efecto |
| **Separar** | Dos agentes con permisos distintos y un canal estrecho | Sencillez | Las tres piezas son imprescindibles |

Para Nara, la opción barata es C: los justificantes van **siempre a la dirección registrada del cliente**. El modelo redacta el texto, pero no elige el destino. La herramienta puede ni siquiera tener el parámetro `destino`, y eso es mejor que validarlo.

Quitar B del todo no es posible, pero sí reducirla: con los permisos del módulo 42, Nara solo alcanza los pedidos de quien pregunta. Una inyección que aprovecha la sesión de Ana ya no puede robar los datos de Luis.

## Separar: un lector sin permisos

```mermaid
flowchart LR
    subgraph Z1["🚧 <b>Zona expuesta</b><br/>sin datos privados ni acciones"]
        T["📄 <b>Texto ajeno</b>"] --> L["✨ <b>Lector</b><br/>sin herramientas"]
    end
    V{"🛂 <b>Esquema cerrado</b><br/>lo valida el código"}
    subgraph Z2["🔐 <b>Zona con permisos</b>"]
        N["✨ <b>Nara</b><br/>no ve el texto original"] --> H["🧰 <b>Pedidos y devoluciones</b>"]
    end
    L --> V
    V -->|"plazo_min: 2, plazo_max: 4"| N
    class T aviso
    class L,N gen
    class V decision
    class H accion
```

```nodos
Z1:
  titulo: Zona expuesta
  texto: Aquí se supone que el modelo puede estar manipulado. No tiene nada que robar ni nada con lo que actuar.
T:
  titulo: Texto ajeno
  texto: La política que edita el transportista, un correo o una página web.
L:
  titulo: Lector
  texto: Extrae los datos pedidos. Si lo manipulan, lo peor que puede hacer es devolver un dato falso con el formato correcto.
V:
  titulo: Esquema cerrado
  texto: Solo pasan números en un rango o valores de una lista. Un campo de texto libre volvería a abrir el canal.
Z2:
  titulo: Zona con permisos
  texto: El agente que ve datos privados y actúa nunca recibe el texto original.
N:
  concepto: combinacion-peligrosa
  seccion: 41-limites-y-amenazas/02-romper-la-combinacion#las-tres-piezas
H:
  titulo: Pedidos y devoluciones
  texto: Las capacidades que se quieren proteger.
```

El lector recibe el texto del transportista y devuelve `{"plazo_min": 2, "plazo_max": 4}`. El código comprueba que son enteros entre 0 y 60. Aunque el texto traiga órdenes, por ese canal no cabe una orden.

Queda un riesgo: el lector manipulado puede decir que el plazo es de 1 día. Es un error de información, no un robo ni una devolución. **Separar no elimina la inyección: reduce lo que consigue.**

Hay investigación que lleva esta idea más lejos. CaMeL separa el plan, que sale solo de la petición del usuario, de los datos que se leen después, y aplica políticas al llamar a las herramientas. Sus autores declaran que resuelve el 77 % de las tareas de la prueba AgentDojo con seguridad demostrable, frente al 84 % de un sistema sin defensa. La cifra enseña algo general: la seguridad por diseño tiene un precio en utilidad, y se puede medir.

## Las salidas que no parecen salidas

«Salida» no es solo `enviar_correo`. Revisa también:

- **Enlaces e imágenes en la respuesta.** Si el chat carga una imagen de `externo.test/?d=A-1001`, el dato ha salido sin que nadie pulse nada. Muestra solo enlaces a tu dominio.
- **Búsquedas y peticiones web.** Una URL con datos en los parámetros es un envío.
- **Nombres, notas y motivos** que otro sistema publica o reenvía.
- **Registros** que llegan a un proveedor externo.

## Cómo decidir

| Situación | Decisión |
|---|---|
| El agente resume webs públicas | A sin B: puede ir solo, con límites de consumo |
| Consulta datos internos que escribe el equipo | B sin A: vigila quién puede editar la fuente |
| Lee correos de clientes y crea devoluciones | A, B y C: separa, o confirma cada acción |
| Necesita las tres y no admite confirmación | No uses un agente: un flujo fijo, con el modelo limitado a clasificar o extraer |

**Error típico:** «quitar» una pieza en las instrucciones («no envíes datos a desconocidos»). La capacidad sigue ahí. Una pieza está quitada cuando el código no la ofrece.

## Puntos clave

- El peligro está en la suma de contenido no fiable, datos privados y salida o cambio de estado.
- Se revisa el conjunto de herramientas, no cada una por separado.
- Fijar el destino en el código suele ser la forma más barata de quitar la salida.
- Separar un lector sin permisos funciona si lo que pasa al otro lado tiene un esquema cerrado.
- Enlaces, imágenes y parámetros de URL también son salidas.
- Quitar una pieza cuesta utilidad: mide cuánta.

## Referencias

- OWASP, [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), consultado el 2027-01-02.
- Debenedetti y otros, [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) (CaMeL).
- Beurer-Kellner y otros, [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837).
