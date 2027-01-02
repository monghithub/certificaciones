# Salida a la red y secretos

## Objetivos de aprendizaje

- **4.4.2** Controlar la salida a la red y los secretos.

## Qué es el control de salida

El **control de salida** (*egress control*) decide a qué destinos puede conectarse un proceso. Casi todo el mundo filtra lo que entra a sus servidores; en un agente interesa al menos tanto lo que **sale**, porque es la vía por la que se pierde un dato.

La forma segura es una **lista de destinos permitidos** (*allowlist*) con todo lo demás cerrado. Una lista de prohibidos siempre va por detrás: nadie puede enumerar los servidores de un atacante.

Anthropic, al describir el aislamiento de su agente de programación, insiste en que hacen falta a la vez el aislamiento de ficheros y el de red: sin el segundo, un agente manipulado puede sacar lo que lee; sin el primero, puede escapar del entorno y recuperar la red.

## Dónde se aplica

```mermaid
flowchart LR
    subgraph I["🔒 <b>Red interna</b><br/>sin ruta al exterior"]
        A["🤖 <b>Agente</b><br/>sin claves"] --> X{"🚦 <b>Proxy de salida</b><br/>lista de destinos"}
    end
    K["🗝️ <b>Almacén de secretos</b>"] --> X
    X -->|"api.alameda.test + clave"| P["📦 <b>API de pedidos</b>"]
    X -.->|"cualquier otro destino"| N["⛔ <b>Rechazado</b><br/>y registrado"]
    class A ia
    class X decision
    class K dato
    class P servicio
    class N aviso
```

```nodos
I:
  titulo: Red interna
  texto: Una red de Docker creada con --internal. Los contenedores hablan entre sí, pero no con otras redes.
A:
  titulo: Agente
  texto: Hace peticiones sin credenciales. Si lo manipulan, no tiene ninguna clave que revelar.
X:
  concepto: control-de-salida
  seccion: 44-aislamiento-y-auditoria/02-red-y-secretos#dónde-se-aplica
K:
  titulo: Almacén de secretos
  texto: Solo lo lee el proxy. Las claves se pueden cambiar sin tocar el agente.
P:
  titulo: API de pedidos
  texto: Recibe la petición con una credencial limitada a esta operación.
N:
  titulo: Rechazado
  texto: Un intento hacia un destino desconocido merece una alerta. Puede ser un error o una inyección.
```

| Capa | Qué sabe | Limitación |
|---|---|---|
| **Sin red** (`--network none`) | Nada sale | No sirve si necesita una API |
| **Red interna** de Docker (`--internal`) | Sin ruta hacia otras redes | El anfitrión sigue siendo alcanzable por la dirección de la pasarela, según la documentación |
| **Proxy de salida** | Nombre del destino y, si termina la conexión cifrada, la ruta y el contenido | Hay que mantenerlo |
| **Comprobación en la herramienta** | La acción completa y su contexto | No cubre a otros procesos |

Se combinan. La comprobación en la herramienta da mensajes útiles; la red impide lo que se escape.

## Comparar destinos sin equivocarse

La comprobación parece trivial y es una fuente habitual de fallos:

```python
def permitido(url: str) -> bool:
    u = urlsplit(url)
    return u.scheme == "https" and u.hostname in DESTINOS and u.username is None and u.port in (None, 443)
```

| Esquema | Resto de la URL | ¿Contiene `api.alameda.test`? | `permitido` |
|---|---|---|---|
| `https` | `api.alameda.test/pedidos` | Sí | Sí |
| `https` | `api.alameda.test.externo.test/` | Sí | **No**: es otro servidor |
| `https` | `api.alameda.test@externo.test/` | Sí | **No**: lo anterior a `@` es un usuario |
| `https` | `externo.test\@api.alameda.test/` | Sí | **No**: lleva usuario y es ambigua |
| `http` | `api.alameda.test/` | Sí | **No**: sin cifrar |

Las cinco contienen el texto correcto y solo una es válida. Se analiza la URL y se compara el nombre **completo**.

La cuarta fila es la más traicionera. `urlsplit` entiende que el servidor es `api.alameda.test`, pero un navegador trata `\` como `/` y se conecta a `externo.test`. Si quien comprueba y quien conecta leen la URL de forma distinta, el control se esquiva. Por eso se rechaza toda URL con usuario; mejor aún, construye la URL en el código y deja que el modelo elija solo el código del pedido. La documentación de Python avisa de que `urlsplit` no valida sus entradas.

Quedan dos huecos que esta función no cubre. Una **redirección** puede llevar de un destino permitido a otro que no lo está: no las sigas de forma automática, o comprueba cada salto. Y un **destino permitido puede servir de salida**: si se autoriza un servicio donde cualquiera crea una cuenta, un atacante recogerá allí los datos. Permitir un dominio significa confiar en todo lo que se puede hacer en él.

## Secretos: que el modelo no los vea

Un **secreto** es una clave, un *token* o una contraseña. La regla para un agente es corta: **lo que entra en el contexto puede salir en una respuesta**. Por tanto, ningún secreto pasa por el modelo.

| Sitio | ¿Sirve? | Por qué |
|---|---|---|
| Instrucciones del sistema | No | Se pueden extraer |
| Argumentos de una herramienta | No | Los escribe el modelo y quedan en la traza |
| Variable de entorno del agente | Mejorable | La documentación de Docker avisa de que suele estar al alcance de todos los procesos y puede acabar en los registros |
| Fichero montado (`/run/secrets/…`) | Sí, para el proceso que lo usa | Permisos de fichero y acceso por servicio |
| Proxy que añade la credencial | Lo mejor para código generado | El entorno aislado no la tiene nunca |

La última fila es el diseño que Anthropic describe para su entorno en la nube: las credenciales de Git no están en el entorno aislado. Un *proxy* valida la operación y añade el *token* real.

Para Nara: la herramienta `consultar_pedido` se ejecuta en el servicio, que lee la clave de un fichero montado. El modelo pide la consulta y recibe el resultado, sin saber que existe una clave. El contenedor que ejecuta código generado no recibe ninguna.

## Cuando un secreto se escapa

Pasará: un cliente pega su contraseña en el chat o un error incluye una cabecera. Dos medidas:

1. **Censurar al registrar.** La práctica sustituye lo que tenga forma de clave por `[secreto]` antes de guardar. Solo reconoce los formatos previstos, así que es una red de seguridad y no el control principal.
2. **Poder cambiarlo rápido.** Una clave de corta duración y limitada a una operación convierte una fuga grave en una molestia. Borrar el mensaje no basta: una clave vista se da por perdida y se sustituye.

## Cómo decidir

| Necesidad | Diseño |
|---|---|
| Ejecutar cálculos | Sin red y sin secretos |
| Llamar a una API propia | Red interna y *proxy* con un destino |
| Navegar por webs que elige el usuario | Agente separado, sin datos privados ni claves |
| Instalar paquetes al ejecutar código | Imagen preparada de antemano; no abras la red |

**Cuándo no montar un *proxy*:** si el agente solo usa herramientas propias que se ejecutan en tu servicio y nunca código generado. Basta con que cada herramienta tenga su destino fijo y con las reglas de red de la plataforma.

**Error típico:** probar solo que lo permitido funciona. Añade a la integración continua una prueba que intente salir a un destino prohibido y que **falle si lo consigue**.

## Puntos clave

- Controla la salida con una lista de permitidos y todo lo demás cerrado.
- Red y ficheros se aíslan juntos.
- Se compara el nombre completo del servidor, no un fragmento de la URL.
- Las redirecciones y los servicios abiertos a terceros son salidas.
- Ningún secreto pasa por el contexto del modelo.
- El *proxy* puede añadir la credencial para que el entorno aislado no la tenga.
- Un secreto visto se sustituye.

## Referencias

- Docker, [red interna](https://docs.docker.com/reference/cli/docker/network/create/), [red `none`](https://docs.docker.com/engine/network/drivers/none/) y [secretos en Compose](https://docs.docker.com/compose/how-tos/use-secrets/), consultados el 2027-01-02.
- Anthropic, [aislamiento en Claude Code](https://www.anthropic.com/engineering/claude-code-sandboxing), consultado el 2027-01-02.
- OWASP, [ASI02: Tool Misuse and Exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/).
- Documentación de Python, [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html).
