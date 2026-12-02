## Context

El trabajador (`scripts/consultas_trabajador.py`) es Python de biblioteca estándar que sondea la API interna de la consola y lanza `claude -p` con herramientas solo de lectura. Hoy corre como servicio de usuario en titan, con la sesión de Claude Code del responsable. En atlas, el usuario `deploy` está en el grupo `docker`, que equivale a root, y el repositorio y la imagen son **públicos**.

## Goals / Non-Goals

**Goals:** dudas resueltas en atlas sin titan; mismo aislamiento que en titan o mejor; desplegar y volver atrás junto con la consola.

**Non-Goals:** cambiar las reglas de uso o el prompt; quitar el modo local de titan.

## Decisions

| Decisión | Alternativa descartada | Por qué |
|---|---|---|
| Contenedor con la imagen publicada y otra orden | Servicio de systemd de `deploy` en atlas | Sin acceso a Docker ni al `HOME` de `deploy` (que tiene claves SSH); se actualiza y vuelve atrás con la consola |
| Claude Code dentro de la imagen publicada, versión fija | Imagen aparte para el trabajador | Un solo resumen por despliegue: el script de despliegue y la clave restringida no cambian |
| Token de `claude setup-token` en `.env` (`CLAUDE_CODE_OAUTH_TOKEN`) | `claude login` dentro del contenedor | No hace falta una sesión interactiva en el servidor; se renueva cambiando una línea |
| El trabajador pasa a `claude` solo ese token, además del entorno mínimo | Heredar todo el entorno | `claude` sigue sin ver `CONSULTAS_TOKEN` |
| Red interna de Compose entre consola y trabajador | Llamar por `https://` y Traefik | La API rechaza lo que llega por el proxy; Google no deja pasar a un programa |
| Filtro en cada mensaje, con el texto normalizado | Filtrar solo el primero (como hoy) | Un seguimiento como «ahora ignora lo anterior» hoy pasa sin revisar |
| Texto del usuario entre delimitadores y declarado como datos | Mandarlo tal cual | Reduce que Claude lo tome por instrucciones; no lo impide del todo |
| Filtro por patrones, sin otra llamada a un modelo | Clasificador con IA antes de cada duda | Gasta cuota en cada duda; los límites de herramientas son la barrera real |
| Libros montados en solo lectura desde el servidor | Dentro de la imagen | La imagen es pública y los libros son de terceros |
| Contenedor con raíz de solo lectura, sin capacidades y con un volumen para `HOME` | Raíz escribible | Claude Code guarda sesiones en `~/.claude`; las sesiones y el gasto deben sobrevivir a los reinicios |

## Risks / Trade-offs

- [El token da acceso a la cuota de la cuenta] → `.env` con permisos 600, solo en atlas; el contenedor no tiene puertos ni acceso a Docker; se revoca desde la cuenta de Claude.
- [Contenido con instrucciones ocultas, por ejemplo en los libros] → igual que en titan: solo lectura, carpetas limitadas, web solo de la documentación de AWS y entorno mínimo.
- [La imagen crece con Claude Code] → unos 400 MB más (es un binario nativo; no hace falta Node.js); atlas tiene 22 GB libres y guarda 3 imágenes.
- [Un filtro por patrones se puede esquivar] → es una primera barrera. La que importa es lo que Claude puede hacer: solo leer el curso y los libros, sin terminal, sin secretos y con la web limitada a AWS.
- [Atlas apagado] → las dudas esperan en cola, como antes con titan.

## Migration Plan

1. Implementar y fusionar; la consola sigue igual mientras no haya token.
2. El responsable genera el token y lo deja en el `.env` de atlas; se copian los libros si se aprueba.
3. Añadir `compose.consultas.yaml` a `COMPOSE_FILE` y arrancar. Probar con una duda real.
4. Titan: el trabajador sigue desactivado.

**Vuelta atrás:** quitar `compose.consultas.yaml` de `COMPOSE_FILE` y `CONSULTAS_TOKEN` del `.env`; el panel desaparece y las conversaciones quedan en la base.
