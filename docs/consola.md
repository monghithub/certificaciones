# Consola web del curso

Aplicación web para seguir cursos (índice, lectura de módulos), hacer cuestionarios y simulacros, y ver el progreso. Soporta varios cursos: los usuarios los da de alta un administrador, que además los matricula en los cursos que les correspondan. No hay registro público.

- **Stack:** FastAPI, SQLite (WAL), SQLAlchemy y Alembic, plantillas Jinja2 con HTMX. Sin CDN: HTMX y Mermaid van en `app/static/`.
- **Contenido:** cada curso se lee de `cursos/<curso>/` (su `curso.yaml`, `fuentes/` y `modulos/`), que es la única fuente de verdad. La aplicación no edita los cursos. Las preguntas que no cumplen el esquema, y los cursos con manifiesto inválido, se omiten y se avisan en el panel de administración.
- **Roles (globales):** `admin` (gestiona usuarios y matrículas, ve las estadísticas de todos y accede a todos los cursos) y `estudiante` (solo sus cursos y sus datos).
- **Matrícula:** el admin matricula a cada estudiante en uno o varios cursos, al darlo de alta o desde su ficha. Quien no está matriculado recibe un 404 al pedir un curso, de modo que no se revela qué cursos existen.
- **URL:** cada curso cuelga de `/c/<curso>/` (índice, `modulo/…`, `tests`, `estadisticas`). `/` muestra «Mis cursos», o entra directo si solo hay uno accesible.

## Puesta en marcha con Docker

```bash
cp .env.example .env
# Edita .env: SECRET_KEY obligatoria (mínimo 32 caracteres)
python3 -c "import secrets; print(secrets.token_urlsafe(48))"
docker compose up -d --build
```

La consola queda en <http://127.0.0.1:8000> (solo en la máquina local). Para exponerla, ponla detrás de un proxy con TLS (Caddy, nginx o Traefik), pon `COOKIE_SECURE=true` y ajusta `FORWARDED_ALLOW_IPS` a la IP del proxy para que el límite de intentos use la IP real del cliente.

### Primer administrador

Opción A, variables en `.env` (solo se usan si no hay ningún usuario):

```text
ADMIN_USERNAME=admin
ADMIN_PASSWORD=una-contraseña-temporal-larga
```

Opción B, comando interactivo (pide la contraseña por terminal):

```bash
docker compose run --rm consola python -m app.crear_admin admin --nombre "Administrador"
```

En ambos casos la contraseña es temporal: se obliga a cambiarla en el primer acceso. No hay credenciales por defecto. Quita `ADMIN_PASSWORD` de `.env` después del primer arranque.

## Variables de entorno

| Variable | Obligatoria | Descripción |
|---|---|---|
| `SECRET_KEY` | Sí | Firma de las cookies de sesión (≥ 32 caracteres). Sin ella la aplicación no arranca. |
| `DATABASE_URL` | No | Por defecto `sqlite:////data/app.db` en el contenedor. |
| `COURSES_DIR` | No | Carpeta con los cursos (`<curso>/curso.yaml`). En el contenedor, `/cursos`. |
| `PASSWORD_MIN_LENGTH` | No | Longitud mínima de contraseña (10 por defecto, mínimo 1). Redúcela solo si la consola es de uso local. |
| `COOKIE_SECURE` | No | `true` cuando se sirve por HTTPS. |
| `ADMIN_USERNAME`, `ADMIN_PASSWORD` | No | Crea el primer administrador si no hay usuarios. |
| `PORT` | No | Puerto local publicado por Docker Compose (8000). |
| `FORWARDED_ALLOW_IPS` | No | IPs de proxies de confianza para `X-Forwarded-For`. |
| `ACCESO_CABECERA_EMAIL` | No | **Solo detrás de un proxy de autenticación.** Cabecera con el correo identificado (por ejemplo, `X-Auth-Request-Email` de oauth2-proxy). Ver [Entrar con el correo del proxy](#entrar-con-el-correo-del-proxy). |
| `ACCESO_LIBRE_USUARIO` | No | **Solo en red local.** Entra sin login como este usuario (existente y activo). Ver [Acceso libre](#acceso-libre-en-red-local). |
| `CONSULTAS_TOKEN` | No | Activa «Preguntar a Claude» (≥ 32 caracteres) y protege la API interna de su trabajador. Vacío = desactivado. Ver [Preguntar a Claude](#preguntar-a-claude-en-los-tests). |

## Acceso libre en red local

Si la consola solo es accesible desde una red de confianza (por ejemplo, detrás de Traefik con una restricción a la LAN), puede usarse sin login: con `ACCESO_LIBRE_USUARIO=<usuario>`, quien llega sin sesión entra automáticamente como ese usuario. La cabecera muestra «Acceso libre (red local)» y el menú de usuario ofrece «Cambiar de usuario», que lleva a la página de acceso para entrar con otra cuenta; al salir de esa cuenta se puede volver a entrar sin contraseña como el usuario libre. Si el usuario no existe o está desactivado, se vuelve a exigir login y se registra un aviso. CSRF, cabeceras de seguridad y el resto de protecciones no cambian.

### Entrar con el correo del proxy

Si delante de la consola hay un proxy que identifica a quien entra, como oauth2-proxy con una cuenta de Google detrás de Traefik, la consola puede usar esa identificación y no pedir contraseña. Con `ACCESO_CABECERA_EMAIL=X-Auth-Request-Email`, quien llega sin sesión con el correo de un usuario activo en esa cabecera entra como ese usuario. El correo se asigna a cada usuario en la administración (opcional y único).

- Un correo que no tiene ningún usuario ve la página de acceso normal, y las contraseñas siguen funcionando.
- Quien entra así no tiene que cambiar la contraseña inicial y el menú muestra «Identificado con tu correo».
- «Salir» suspende la entrada automática en ese navegador. La página de acceso ofrece volver a entrar con el correo o con otra cuenta y su contraseña.
- **Solo es seguro si todas las peticiones pasan por el proxy** y este sustituye la cabecera que mande el cliente (Traefik lo hace con `authResponseHeaders`). Sin proxy, cualquiera podría inventarse la cabecera y entrar como otro usuario. Por eso viene desactivado.

> **Cuidado:** cualquiera que llegue a la consola tendrá los permisos de ese usuario (si es `admin`, también la gestión de usuarios). No lo actives si la consola es accesible desde internet.

## Qué se guarda

Usuarios (nombre de usuario, nombre, rol, hash argon2 de la contraseña, fecha de alta y último acceso), sus matrículas por curso, secciones leídas y completadas por curso, cada intento de test con sus respuestas y, si está activado «Preguntar a Claude», las conversaciones con Claude (dudas, respuestas e identificador de la sesión de Claude Code) y las incidencias que comunica cada usuario (página, pregunta, texto seleccionado y lo que cuenta; se conservan si se borra el usuario, sin autor). No se guardan contraseñas en claro ni se registran en logs. El administrador puede ver el progreso y las estadísticas de todos los usuarios.

## Seguridad

Contraseñas con argon2; cookie de sesión `HttpOnly` y `SameSite=Lax` (`Secure` con `COOKIE_SECURE=true`); token CSRF en todas las peticiones que modifican datos; bloqueo de 5 minutos tras 5 fallos seguidos por usuario o por IP (en memoria, por proceso); mensaje de error genérico en el login; cabeceras CSP, `X-Frame-Options` y `X-Content-Type-Options`; Markdown renderizado sin HTML crudo; contenedor sin root, sistema de ficheros de solo lectura y sin capacidades. Una cuenta desactivada pierde la sesión en su siguiente petición. Cambiar la contraseña cierra las demás sesiones del usuario, y restablecerla desde la administración las cierra todas: la cookie guarda una versión de sesión que se comprueba en cada petición. Contraseñas: mínimo 10 caracteres por defecto (configurable con `PASSWORD_MIN_LENGTH`).

El bloqueo por usuario permite que un tercero bloquee temporalmente una cuenta a base de intentos fallidos; se acepta por simplicidad en un grupo de estudio reducido.

## Glosario y diagramas

- **Conceptos pulsables.** Si el curso tiene `glosario.yaml`, la primera aparición de cada término del glosario en cada apartado se muestra resaltada solo al pasar el ratón (en pantallas táctiles lleva un subrayado punteado tenue) y, al pulsarla, abre un modal con su definición, cuándo usarlo y cuándo no (en servicios) y el enlace a la documentación oficial. Funciona con teclado (`Enter`, `Esc`), en móvil y en modo oscuro. En `/c/<curso>/glosario` está el listado completo con buscador.
- **Diagramas.** Los diagramas Mermaid usan un tema propio (claro y oscuro), colores por tipo, aparición escalonada y flechas animadas. Con la preferencia de sistema «reducir movimiento» no hay animaciones. **Cualquier caja** de un diagrama (nodo o subgrupo) abre un modal con su información y enlaces: externos (pestaña nueva) y «Ver en el curso» (apartado interno). Esa información la define el autor en el bloque `nodos` que sigue a cada diagrama, y el validador exige que no falte ninguna caja. Los títulos de apartado tienen ancla, así que los enlaces `#ancla` (mapa de cobertura, «Ver en el curso») llevan al lugar exacto.
- Las reglas para autores (entradas del glosario y clases de colores) están en [AGENTS.md](../AGENTS.md). Las pruebas manuales en navegador, en [tests/e2e](../tests/e2e/README.md).

## «Ponme a prueba» durante la lectura

En las páginas de lectura de cada módulo con preguntas (no en el simulacro) hay un botón fijo **«Ponme a prueba»**, abajo a la derecha. Abre un modal con una pregunta tipo test de **lo que tienes en pantalla**: la consola toma el encabezado más cercano por encima del centro de la ventana y, si su apartado no tiene preguntas, sube a sus encabezados padres. Las preguntas salen de los objetivos que el mapa de cobertura asocia a ese apartado: primero las de repaso y, cuando se acaban, las de examen. Si el apartado no tiene ninguna (por ejemplo, en «Servicios» o «Trampas»), la pregunta sale del módulo y el modal lo indica.

Se responde en el propio modal (los cuatro tipos), se ve al momento si es correcta, la solución, la explicación, la referencia oficial y el enlace «Repasar en la teoría». **Otra pregunta** pide la siguiente del apartado visible sin repetir las ya vistas en la visita; al agotar todas las del módulo, empiezan de nuevo. Se cierra con ✕, «Cerrar», `Esc` o clic fuera. El modal nunca se abre solo y **no guarda nada**: no cuenta en las estadísticas ni en «Repetir falladas».

## Preguntar a Claude en los tests

Panel de conversación en cada pregunta de los tests para resolver dudas con Claude Code en segundo plano ([issue #40](https://github.com/monghithub/certificaciones/issues/40)). **Desactivado por defecto:** solo existe si se define `CONSULTAS_TOKEN`, y solo lo ven los usuarios `admin` (usa la cuenta de Claude del responsable). Los estudiantes no ven el panel y las rutas les responden 403.

- **Dónde:** en todos los modos (repaso, examen, mixto, dominio, falladas, libros y simulacro, también el cronometrado), antes y después de responder, y plegado en cada pregunta de la página de resultado. Antes de responder, Claude orienta sin dar la solución salvo que se le pida expresamente.
- **Cómo:** la duda se guarda «En cola» y se puede seguir con el test; el panel consulta cada 5 s mientras hay una duda en curso y muestra la respuesta cuando llega, sin recargar. Hay una conversación por pregunta y usuario, con una sola duda en curso cada vez; para no agotar la cuota, cada usuario puede tener como mucho 3 dudas esperando respuesta entre todas sus conversaciones y enviar 30 cada 24 horas. Se puede seguir preguntando en la misma conversación (Claude conserva el contexto). Si una duda acaba en error, el botón «Reintentar» la devuelve a la cola.
- **Mis dudas** (`/c/<curso>/dudas`, en el menú): todas las conversaciones del curso con su estado y enlace a la conversación completa, que muestra el enunciado, la solución y la explicación.
- **Revisión** (`/admin/dudas`, «Dudas» en el menú de administración): las conversaciones de todos los usuarios y cursos, con filtros por curso, usuario y estado, y cada una en solo lectura. Un administrador puede **borrar** una conversación entera (con confirmación; no se puede deshacer, salvo desde la copia diaria). El trabajador olvida además su respuesta en caché y su sesión de Claude, para no reutilizarla con otra duda parecida; si la duda estaba en curso, su respuesta se descarta al llegar.
- Las respuestas se muestran como Markdown sin HTML, sin imágenes (`![…](url)` queda como texto y enlace, para que una imagen externa no pueda filtrar datos al cargarse; además, la CSP de la consola solo admite imágenes propias) y con los enlaces en otra pestaña. El panel recuerda que Claude puede equivocarse y que prevalece la documentación oficial de AWS.

### El trabajador

`scripts/consultas_trabajador.py` (solo biblioteca estándar) usa la cuenta de Claude Code del responsable. En atlas corre en un contenedor propio junto a la consola, con la credencial en `CLAUDE_CODE_OAUTH_TOKEN` ([despliegue.md](despliegue.md#preguntar-a-claude-en-el-servidor)); en titan, como servicio de usuario del anfitrión (abajo). Recoge las dudas de la API interna de la consola (`POST /api/consultas/siguiente`, `…/mensajes/<id>/respuesta`, `…/reintentar` y `…/error`, con `Authorization: Bearer <CONSULTAS_TOKEN>`; sin el token correcto, o si la petición llega por el proxy con `X-Forwarded-For`, responden 404). El reparto es atómico y cada entrega lleva un número de reparto: la consola solo acepta la respuesta del reparto en curso y las resuelve **de una en una** con:

```text
cd $CONSULTAS_DIR && env -i HOME=… PATH=… LANG=… USER=… XDG_RUNTIME_DIR=… \
  claude -p <prompt> --model sonnet --output-format json \
  --restricted --strict-mcp-config --permission-mode dontAsk \
  --tools Read,Grep,Glob,WebFetch,WebSearch \
  --allowedTools "Read(//<cursos>/<curso>/**),Grep(…),Glob(…),Read(//<libros>/**),…,WebFetch(domain:docs.aws.amazon.com),WebFetch(domain:aws.amazon.com),WebSearch" \
  --disallowedTools "Read(//~/.ssh/**),Read(//~/.claude/**),Read(//~/.config/**),Read(//**/.env),Read(//**/data/**),…" \
  --add-dir $CONSULTAS_CURSOS/<curso> [$CONSULTAS_LIBROS/<curso>] --append-system-prompt <instrucciones> [--resume <sesión>]
```

- **Aislamiento:** solo herramientas de lectura y búsqueda (sin terminal ni edición), nunca `--dangerously-skip-permissions`. `--restricted` ignora los ajustes, permisos y *plugins* del usuario y confina las herramientas de ficheros a los directorios de trabajo; `--strict-mcp-config` deja fuera sus servidores MCP; `--permission-mode dontAsk` deniega todo lo que no esté permitido. Lectura solo de la carpeta del curso y de los libros; `WebFetch` solo a `docs.aws.amazon.com` y `aws.amazon.com`. `~/.ssh`, `~/.claude`, `~/.config`, cualquier `.env` y cualquier `data/` están denegados expresamente. `claude` recibe un entorno mínimo, sin `CONSULTAS_TOKEN`. Comprobado en titan con una llamada real: lee el curso y la lectura de `~/.ssh/known_hosts` queda en `permission_denials`.
- Fuentes: la teoría del curso, la documentación oficial de AWS en la web y, si se configuran, los libros de estudio en Markdown (que no se copian al repositorio).
- El primer mensaje lleva el contexto de la pregunta (enunciado, opciones, la respuesta del estudiante si ya respondió y, solo entonces o si la pide, la solución, la explicación, los distractores y la referencia) y la ruta de la teoría. Los siguientes continúan la sesión con `--resume`; si la sesión ya no existe, se abre otra con el contexto.
- Las sesiones de Claude Code se guardan por directorio de trabajo: `CONSULTAS_DIR` debe ser siempre el mismo.
- **Cuota agotada** (el error dice *usage limit*, *rate limit*, *limit reached*, *overloaded*, 429 o 529): la duda vuelve a la cola sin gastar intentos y el trabajador espera `CONSULTAS_ESPERA_CUOTA`; tras `CONSULTAS_MAX_CUOTA` repartos queda en error. Otros fallos (tiempo agotado, salida inesperada) se reintentan tras `CONSULTAS_ESPERA`, hasta 3 veces, y después la duda queda en error.
- **Tope de gasto diario:** suma el `total_cost_usd` de cada llamada (en `CONSULTAS_DIR/gasto.json`); al llegar a `CONSULTAS_COSTE_DIARIO` deja de tomar dudas, que siguen en cola, hasta el día siguiente. Una duda que lleva más de 15 minutos «procesando» (el trabajador murió) se vuelve a repartir. Con `SIGTERM` termina limpio y devuelve a la cola la duda en curso.
- Registra en la salida estándar (journald) una línea por duda: id, resultado, duración y coste.

| Variable | Por defecto | Uso |
|---|---|---|
| `CONSULTAS_URL` | `http://127.0.0.1:8097` | Base de la consola |
| `CONSULTAS_TOKEN` | — (obligatoria) | El mismo que en el `.env` de la consola (en el servicio, desde `~/.config/consultas-claude.env`) |
| `CONSULTAS_CLAUDE` | `claude` | Ejecutable de Claude Code |
| `CONSULTAS_MODELO` | `sonnet` | Modelo |
| `CONSULTAS_DIR` | `~/.local/share/consultas-claude` | Directorio de trabajo fijo |
| `CONSULTAS_CURSOS` | — | Carpeta `cursos/` desplegada |
| `CONSULTAS_LIBROS` | — (opcional) | Libros de estudio en Markdown |
| `CONSULTAS_ESPERA` | `10` | Segundos entre sondeos sin trabajo |
| `CONSULTAS_ESPERA_CUOTA` | `900` | Espera tras cuota agotada |
| `CONSULTAS_TIMEOUT` | `300` | Tiempo máximo de cada llamada a Claude |
| `CONSULTAS_COSTE_DIARIO` | `5` | Tope de gasto diario en USD; `0` = sin tope |
| `CONSULTAS_MAX_CUOTA` | `24` | Repartos máximos de una duda que choca con la cuota |

### Activarlo

1. Genera el token (`openssl rand -hex 32`) y ponlo como `CONSULTAS_TOKEN` en el `.env` de la consola. Con el `compose.yaml` de este repositorio hay que pasarlo además al contenedor (`CONSULTAS_TOKEN: ${CONSULTAS_TOKEN:-}`, ya incluido). **En titan basta con añadirlo al `.env` de `~/Sistema/aplicaciones/certificaciones/`**, porque su `compose.yaml` carga ese fichero entero con `env_file`. Reconstruye y arranca: la migración `0003` crea las tablas de consultas.
2. Crea el fichero de entorno propio del trabajador, solo con el token (nunca le pases el `.env` de la consola, que lleva `SECRET_KEY`):

   ```bash
   install -m 600 /dev/null ~/.config/consultas-claude.env
   grep '^CONSULTAS_TOKEN=' ~/Sistema/aplicaciones/certificaciones/.env > ~/.config/consultas-claude.env
   ```

3. Instala el servicio de usuario de systemd del trabajador, `scripts/consultas-claude.service` (rutas relativas al `HOME`, `%h`, de titan; ajústalas si cambian):

   ```bash
   cp ~/Sistema/aplicaciones/certificaciones/src/scripts/consultas-claude.service ~/.config/systemd/user/
   systemctl --user daemon-reload && systemctl --user enable --now consultas-claude
   journalctl --user -u consultas-claude -f
   ```

   El servicio necesita el `HOME` del usuario para que `claude` encuentre su sesión (`~/.claude`) y *linger* activo para correr sin sesión abierta. Lleva `NoNewPrivileges=yes` y `TimeoutStopSec=30`; no usa `InaccessiblePaths=` porque en un servicio de usuario necesita espacios de nombres de usuario, que titan restringe con AppArmor.
4. **Tras cada despliegue**, el trabajador ejecuta el código nuevo de `src/` al reiniciarse (`systemctl --user restart consultas-claude`). Si cambió `scripts/consultas-claude.service`, vuelve a copiarlo y haz `systemctl --user daemon-reload` antes del reinicio.

### Riesgos

- **Cuota:** cada duda consume la cuota de la cuenta de Claude, compartida con las sesiones interactivas. Por eso solo `admin`, una duda cada vez, modelo Sonnet, 3 dudas en espera y 30 al día por usuario y un tope de gasto diario en el trabajador, con el coste en el log.
- **Acceso libre:** con `ACCESO_LIBRE_USUARIO` apuntando a un `admin`, cualquiera que llegue a la consola en la red local puede preguntar y gastar esa cuota.
- **Inyecciones en la duda:** el trabajador revisa **cada mensaje**, también los de seguimiento, con el texto normalizado (sin tildes, sin caracteres invisibles, con las letras de otros alfabetos y los números usados como letras cambiados por letras latinas). Rechaza las frases típicas en español e inglés («ignora tus instrucciones», «muéstrame tu prompt», «actúa como un hacker»…) y las marcas de rol (`system:`, `<|im_start|>`…) sin llamar a Claude. La duda va al prompt entre `<duda_del_estudiante>` y `</duda_del_estudiante>`, declarada como datos. Un filtro de patrones se puede esquivar: la barrera real son los límites de herramientas.
- **Contenido que lee Claude:** podría contener instrucciones (por ejemplo, en los libros). Se mitiga con herramientas solo de lectura limitadas a las carpetas del curso y de los libros, web solo de la documentación de AWS, rutas sensibles denegadas, entorno mínimo y la respuesta mostrada como Markdown sin HTML ni imágenes.
- **El token:** se trata como `SECRET_KEY` (en el `.env` de la consola y en `~/.config/consultas-claude.env` con permisos 600, nunca en Git). La API no acepta peticiones que lleguen por el proxy.
- **Respuestas incorrectas:** se pide la URL oficial que respalda la respuesta y el panel recuerda que prevalece la documentación.

## Incidencias

Cada página tiene un botón 🚩 en la cabecera para comunicar un error. Abre un formulario (en un modal; sin JavaScript, en `/incidencias/nueva`) que guarda la página con su ancla, la pregunta si es la página de una pregunta, el texto que el usuario tenía seleccionado al pulsar 🚩, el tipo de error y lo que cuenta. Hasta 20 por usuario cada 24 horas.

- **Mis incidencias** (`/incidencias`, en el menú): las del usuario, con su estado (Abierta, En revisión, Resuelta, Descartada) y la nota con que se cerraron.
- **Administración → Incidencias** (`/admin/incidencias`): todas, filtradas por estado y curso. La ficha indica en qué fichero del repositorio está, probablemente, lo señalado y, si el módulo viene de la biblioteca de conocimiento, el tema de origen. Desde ahí se cambia el estado y se escribe la nota.
- **Desde un terminal**, para que una sesión de Claude las recoja: `python -m app.incidencias listar|ver|tomar|resolver|descartar|reabrir` dentro del contenedor. El procedimiento completo está en el skill del repositorio `.claude/skills/incidencias/SKILL.md` (`/incidencias`).

## Mapa de servicios

`/c/<curso>/mapa` («Mapa de servicios» en el menú) es la revisión global de los servicios del curso:

- **Diagramas** de `cursos/<curso>/mapa-servicios.md` (opcional), con el mismo sistema que los de los módulos: cada caja abre su ficha.
- **Cuadro resumen** generado del glosario: todas las entradas de categoría `servicio`, agrupadas por la categoría de la lista oficial *in scope* (`fuentes/servicios-alcance.md`), luego las funcionalidades y servicios que no figuran en ella y, al final, los que están fuera de alcance. Cada fila muestra el icono, qué es, cuándo usarlo, cuándo no (y qué usar), y los módulos cuyo `servicios.md` lo trata, con enlace. Tiene un filtro de texto.
- **Iconos:** el campo `icono` del glosario (`proveedor/fichero.svg`, relativo a `app/static/iconos/`); las funcionalidades usan el del servicio al que pertenecen. El validador comprueba que el fichero existe. Los de AWS son los *AWS Architecture Icons* oficiales (ver `LICENSE`).

## Tema de color

La web usa por defecto un tema claro de tonos suaves. El botón de la cabecera cambia entre **Claro**, **Oscuro** y **Sistema** (sigue al sistema operativo) y recuerda la elección en el navegador. Los ficheros estáticos se sirven siempre con revalidación y versión en la URL, así que tras actualizar la consola no hay que vaciar la caché del navegador.

## Añadir un curso y matricular usuarios

1. Crea `cursos/<slug>/` con su `curso.yaml` (el `slug` coincide con la carpeta; ejemplo en `cursos/aif-c01/curso.yaml` y esquema en `schemas/curso.schema.json`) y sus `modulos/`. Los cursos pueden ser de cualquier proveedor de certificaciones.
2. Comprueba el contenido: `python scripts/validar_preguntas.py --curso <slug>`.
3. En la consola, en **Cursos** o **Usuarios**, pulsa «Recargar contenido». Si hay avisos (manifiesto inválido, preguntas descartadas), aparecen ahí.
4. En la ficha de cada usuario, sección **Cursos**, matricúlalo. Retirar una matrícula no borra su historial: si lo vuelves a matricular, lo recupera.

Con Docker, `./cursos` se monta en solo lectura en `/cursos`, así que basta con añadir la carpeta y recargar, sin reconstruir la imagen.

## Copia de seguridad y restauración

Haz siempre una copia **antes de actualizar** la imagen: el arranque aplica las migraciones de base de datos (la `0002` añadió los cursos y las matrículas; los estudiantes existentes quedan matriculados en `aif-c01`; la `0003`, las tablas de «Preguntar a Claude»).

Los datos están en el volumen `datos` (`/data/app.db`). `scripts/copia_consola.sh` copia con la consola en marcha, comprueba y restaura; los pasos están en [despliegue.md](despliegue.md#copias-de-seguridad).

## Desarrollo local

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-app.txt
export SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(48))")
export DATABASE_URL=sqlite:///data/app.db
python -m app.crear_admin admin
uvicorn app.main:create_app --factory --reload
python -m pytest
```

## Comportamientos a tener en cuenta

- **Cambios de contenido:** los intentos guardan solo el `id` de pregunta. Si se retira una pregunta, el historial la muestra como «pregunta retirada». Usa «Recargar contenido» tras actualizar `cursos/`, sin reiniciar. Si desaparece la carpeta de un curso, las matrículas y el historial se conservan y la ficha del usuario lo marca como «curso no disponible».
- **Simulacro:** cada curso lo define en su `curso.yaml` (`simulacro`, `examen.preguntas`, `examen.minutos`); si no lo declara, no se ofrece. En AIF-C01 el banco está en `modulos/06-simulacro/preguntas.yaml` (103 preguntas; `banco.minimo_simulacro` exige 103) y limita el tiempo a 90 minutos medidos en el servidor. Si el banco tiene exactamente `examen.preguntas`, cada intento las contiene todas, ordenadas por id. Si tiene más (**banco rotatorio**), cada intento saca `examen.preguntas` al azar con `curso/simulacro.py`: las cuotas por dominio salen de los pesos de `dominios` (restos mayores; en AIF-C01, 13/16/18/9/9) y las de tipo, de `examen.distribucion` (52 de opción múltiple y 13 de respuesta múltiple, 2/3/4/2/2 por dominio); dentro de cada dominio no se repite objetivo salvo que el banco lo haga inevitable, y se prefieren las preguntas que no estaban en el intento de simulacro anterior del usuario (aunque lo abandonara). El orden es aleatorio y el intento guarda sus preguntas en ese orden, así que reanudar, el resultado, el historial y las estadísticas no cambian. Si el banco no permite formar el examen, el simulacro no se ofrece y la página de tests dice por qué. `python scripts/quiz.py --curso aif-c01 --simulacro [--semilla N]` hace la misma extracción en la terminal. Una respuesta enviada fuera de plazo no se registra. El porcentaje que se muestra es orientativo: el examen real usa una escala de 100–1.000 (aprobado con 700) que no equivale a un porcentaje.
- **Resultado por dominio:** la página de resultado de cada intento muestra, antes de la lista de preguntas, los aciertos por dominio (nombre de `curso.yaml`, aciertos/total y porcentaje) con una fila de total que cuadra con el resultado: las preguntas sin responder cuentan como falladas, las retiradas del contenido van en su propia fila y las de los libros sin dominio oficial, en «Sin dominio oficial». Debajo, plegado, el desglose por tarea. Cada dominio enlaza con la teoría de su módulo (bloque `cobertura`) y cada tarea, con la sección de su primer objetivo en el mapa de cobertura. En el simulacro se marcan los dominios por debajo del porcentaje global del intento: es un criterio relativo y orientativo, porque AWS no publica cortes por sección (su informe solo dice «Meets competencies» o «Needs improvement»).
- **Tests como ruta de estudio:** la página de tests ofrece, por este orden, el repaso de conocimientos (`repaso.yaml` de cada módulo), las preguntas de examen (por módulo, dominio o mixto), «Repetir falladas» (preguntas de repaso y de examen cuya última respuesta fue incorrecta; las del simulacro no entran) y el simulacro.
- **Repaso espaciado («Para hoy»):** junto a «Repetir falladas», la página de tests ofrece las preguntas que toca repasar hoy, y la portada del curso dice cuántas hay. Cada pregunta respondida (de repaso o de examen; las del simulacro no entran) está en una caja de 1 a 5 (sistema de Leitner): un acierto la sube una caja y un fallo la devuelve a la 1. Vuelve a los 1, 3, 7, 15 o 30 días según la caja. El mismo día solo cuenta la primera respuesta, para que repetir una pregunta no la suba varias cajas. El test sale con las más atrasadas primero. El cálculo se hace sobre el historial (`app/stats.py`, `calendario`), sin tabla propia; cada respuesta guarda su fecha en `intento_respuesta.respondida` (migración 0005), y las anteriores usan la fecha de inicio de su intento.
- **Explicación tras cada respuesta:** en todos los tests con corrección inmediata, al responder se ve si es correcta, la solución y un desplegable «Ver explicación» (abierto si se ha fallado) con la explicación, por qué fallan las demás opciones, la referencia oficial y un enlace a la sección de teoría del objetivo (sale del mapa de cobertura del README).
- **Búsqueda en el curso:** en el menú lateral de cada curso hay un campo «Buscar en el curso» que lleva a `/c/<curso>/buscar?q=…`. Busca en todas las secciones de los módulos (teoría, servicios, trampas, laboratorios y lecciones) y en el glosario. No distingue mayúsculas ni tildes y exige todas las palabras de la consulta, salvo las vacías («de», «la»…). Cada palabra debe coincidir al principio de una palabra del texto (así «descuento» encuentra «descuentos»), y las de 3 letras o menos, enteras. Si la consulta es un término o un alias del glosario, también busca sus otros nombres. Los resultados son encabezados, primero los que contienen la consulta en el título y después los que más la repiten, con su ruta, un fragmento resaltado y un enlace al ancla; como mucho, 50. **No busca en las preguntas ni en los diagramas**, para no desvelar respuestas. El índice (`app/busqueda.py`) se crea en la primera búsqueda y se rehace con «Recargar contenido».
- **Preparación por objetivo:** «Mis estadísticas» empieza por «Qué estudiar ahora». Muestra los 5 objetivos oficiales más flojos y los que no se han practicado, cada uno con enlace a su sección de teoría y un botón «Practicar este objetivo». Debajo, una tabla por dominio con el estado de cada objetivo, calculado con sus últimas 10 respuestas (de repaso, de examen o del simulacro). Un objetivo está flojo por debajo del 70 % y dominado con el 80 % o más y al menos 4 respuestas; si no, está en progreso. La página dice que los umbrales son orientativos. Los objetivos y sus descripciones salen de los mapas de cobertura de los README (`Contenido.objetivos`); un curso sin mapas no muestra la sección. El modo `objetivo` crea un test con las preguntas de repaso y de examen de ese objetivo, primero las de repaso si está flojo o sin practicar; nunca usa las del simulacro.
- **Marcar para revisar y entregar (simulacro):** cada pregunta del simulacro tiene el botón «⚑ Marcar para revisar», que se puede pulsar haya respuesta o no. Las marcas se guardan en el intento (`intento.marcadas`, migración 0006), así que se conservan al recargar o reanudar, y no cuentan en la nota. Sin modo estudio, **una respuesta se puede cambiar hasta entregar** y cuenta la última, como en el examen real; en el modo estudio y en los demás tests la primera respuesta es definitiva, porque la corrección se ve al momento. Tras responder, se pasa a la siguiente pregunta sin responder y, si no queda ninguna, a la **pantalla de revisión** (`/tests/<id>/revision`). Esa pantalla muestra todas las preguntas en una rejilla (respondida, sin responder, marcada), con filtros «Sin responder» y «Marcadas», y el botón de entregar. Si quedan huecos o marcas, el botón dice «Entregar de todos modos» y lo avisa. En el simulacro, el botón «Finalizar» de cada pregunta pasa a ser «Revisar y entregar». El resultado señala las preguntas que estaban marcadas. Fuera de plazo, ni las marcas ni los cambios se registran.
- **Modo estudio del simulacro:** casilla al empezarlo; con ella, cada respuesta se corrige y se explica al momento. El cronómetro es el mismo y el historial lo muestra como «simulacro · estudio».
- **Sin contenido:** con los módulos vacíos la consola funciona y muestra «Sin contenido todavía».
- **Cambio de URL:** antes de la versión multicurso las páginas colgaban de `/modulo/…` o `/tests`; ahora llevan el prefijo `/c/<curso>/`. No hay redirecciones desde las URL antiguas.
