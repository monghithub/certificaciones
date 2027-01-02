# Mínimo privilegio

## Objetivos de aprendizaje

- **4.2.2** Aplicar el mínimo privilegio por herramienta, recurso y tiempo.

## Qué es

El **mínimo privilegio** (*least privilege*) consiste en dar solo el acceso que la tarea necesita, sobre los datos que necesita y durante el tiempo que lo necesita. Existe porque el permiso concedido es el daño posible: si el modelo se equivoca o lo manipulan, llegará hasta donde lleguen sus permisos.

En un agente pesa más que en un programa clásico. Un programa usa los permisos que sus líneas de código piden; un agente puede combinar **todos** los que tiene, en un orden que nadie previó.

OWASP separa tres excesos en LLM03:2026, y cada uno se corrige en un sitio:

| Exceso | Ejemplo en Nara | Corrección |
|---|---|---|
| **De funcionalidad** | Una herramienta que lee pedidos y también los borra | Quitarla o partirla |
| **De permisos** | La lectura de pedidos usa una cuenta que puede escribir | Cuenta o ámbito de solo lectura |
| **De autonomía** | Devuelve 310 € sin que nadie lo vea | Aprobación humana (módulo 43) |

## Las tres dimensiones

```mermaid
flowchart TB
    subgraph H["🧰 <b>Herramienta</b>: qué puede hacer"]
        subgraph R["📦 <b>Recurso</b>: sobre qué"]
            subgraph T["⏳ <b>Tiempo</b>: hasta cuándo"]
                A["✅ <b>Acción permitida</b><br/>leer A-1001, 15 minutos"]
            end
        end
    end
    class A accion
```

```nodos
H:
  titulo: Herramienta
  texto: El conjunto de operaciones que se ofrecen al modelo en esta conversación. La que no se ofrece no se puede pedir.
R:
  titulo: Recurso
  texto: Los datos concretos. Los pedidos del cliente de la sesión, hasta un importe.
T:
  titulo: Tiempo
  texto: La concesión caduca y no se renueva sola.
A:
  concepto: minimo-privilegio
  seccion: 42-identidad-y-permisos/02-minimo-privilegio#las-tres-dimensiones
```

### Por herramienta

- **Ofrece solo las que la tarea requiere.** Si la conversación es una consulta de estado, `crear_devolucion` no tiene por qué estar en la lista.
- **Herramientas estrechas.** `consultar_pedido(codigo)` en lugar de `consulta_sql(texto)`. OWASP desaconseja las herramientas abiertas, como ejecutar una orden de sistema o pedir una URL cualquiera, cuando hay una alternativa concreta.
- **Los permisos reales van debajo.** Si la herramienta de lectura se conecta a la base de datos con un usuario de solo lectura, un fallo en tu código no se convierte en una escritura.

### Por recurso

«Leer pedidos» no es un permiso mínimo: falta decir **cuáles**. El filtro debe estar en la consulta o en la política, y no en una instrucción al modelo. Un límite de importe también es una condición sobre el recurso.

En la práctica, la política recibe 36 combinaciones de tres clientes, tres acciones y cuatro pedidos. Permite **7**: cada cliente lee los suyos (4) y puede devolver los suyos de hasta 200 € (3). Ninguna afecta a pedidos ajenos. Con una cuenta de servicio sin política se habrían permitido las 24 de lectura y devolución.

### Por tiempo

Un permiso permanente está disponible también el día en que algo sale mal. Dos medidas:

- **Caducidad corta.** Un *token* de 15 minutos robado sirve, como mucho, 15 minutos. Uno de 24 horas da 96 veces más margen (24 × 60 / 15 = 96).
- **Concesión en el momento** (*just in time*). Nara empieza con lectura. Cuando el cliente pide devolver, la aplicación amplía la concesión para esa acción.

MCP define un mecanismo para esto en sus servidores HTTP: si falta un permiso, el servidor responde `403` con `insufficient_scope` e indica los ámbitos necesarios, y el cliente solicita la ampliación. Su guía de seguridad recomienda empezar con un conjunto mínimo de operaciones de lectura y bajo riesgo.

## De la tarea al permiso

Se hace al revés de como apetece: primero las tareas y después los permisos.

| Tarea de Nara | Herramienta | Recurso | Tiempo |
|---|---|---|---|
| Decir el estado de un pedido | `consultar_pedido` | Pedidos del cliente | La sesión, 15 min |
| Explicar una política | `buscar_politica` | Políticas públicas | La sesión |
| Tramitar una devolución | `crear_devolucion` | Pedidos del cliente, hasta 200 € | 15 min |
| Devolución de más de 200 € | `crear_devolucion` | Ese pedido y ese motivo | Una vez, tras aprobación |
| Cambiar precios | Ninguna | — | — |

La última fila importa. Dejar por escrito lo que **no** hará evita que alguien lo añada «ya que estamos».

## Cómo decidir la granularidad

| Señal | Ajuste |
|---|---|
| Un permiso no se ha usado en un mes | Retíralo; si hacía falta, el rechazo quedará en el registro |
| Muchos rechazos legítimos de la misma regla | La regla está mal definida: amplíala solo para ese caso |
| Dos tareas con riesgo muy distinto comparten agente | Separa los agentes o las concesiones |
| Cada acción necesita pedir un permiso nuevo | Demasiado fino: agrupa por tarea |

El primer ajuste sale del registro de la política: compara los ámbitos concedidos con los usados. Si en 1000 sesiones se concedió `devoluciones:crear` a todas y solo 60 lo usaron, 940 sesiones (el 94 %) llevaron un permiso de escritura que no necesitaban.

**Cuándo no afinar más:** en un entorno de pruebas con datos ficticios y sin salida a la red. Ahí el aislamiento (módulo 44) da una protección más barata que una política detallada.

**Errores típicos:**

- **Permisos que se acumulan.** Se añade uno para resolver una incidencia y se queda. Pon fecha de revisión a las excepciones.
- **Confiar en que el modelo no usará una herramienta** porque su descripción dice «solo para administradores». La descripción orienta; no impide.
- **Guardar credenciales en la memoria del agente.** OWASP advierte en ASI03 que pueden reutilizarse en otra sesión menos segura. Las credenciales viven en la aplicación.

## Puntos clave

- El permiso concedido es el daño posible.
- Se recorta por herramienta, por recurso y por tiempo.
- «Leer pedidos» no basta: hay que decir de quién.
- Una caducidad corta limita el valor de una credencial robada.
- Se parte de las tareas y se escribe también lo que el agente no hará.
- El registro de concesiones y usos dice qué permisos sobran.

## Referencias

- OWASP, [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) y [ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/), consultados el 2027-01-02.
- MCP, [minimización de ámbitos](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) y [ampliación de permisos](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
- [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693), apartado 5: recomienda limitar el ámbito y la duración de lo delegado.
