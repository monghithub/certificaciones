## Why

La consola vive en atlas desde el 2026-12-02, pero «Preguntar a Claude» sigue dependiendo de un trabajador en titan, que está apagado casi siempre y apunta a la consola antigua. El responsable pide llevarlo a atlas.

## What Changes

- **Trabajador en un contenedor** junto a la consola, con la misma imagen publicada: se despliega, y vuelve atrás, con ella.
- La imagen publicada incluye **Claude Code** con versión fija. La instalación local de titan no cambia.
- **Credencial:** un token de larga duración de la cuenta del responsable (`claude setup-token`), en el `.env` de atlas. El trabajador se lo pasa a `claude` y a nada más.
- **Red:** el trabajador habla con la consola por una red interna de Compose, sin pasar por Traefik ni por Google.
- **Libros** (opcional): la carpeta de libros en Markdown se copia a atlas y se monta en solo lectura. Nunca entra en la imagen ni en git.
- **Filtro de inyecciones reforzado:** hoy solo se revisa el primer mensaje de cada conversación. Pasa a revisarse **cada mensaje**, después de normalizar el texto (mayúsculas, tildes, caracteres invisibles y letras parecidas de otros alfabetos), con más patrones en español e inglés. El texto del usuario va además delimitado en el prompt y marcado como datos, no como instrucciones.
- **Fuera de este cambio:** más usuarios con acceso al panel y cambiar los límites de uso.

## Capabilities

### Modified Capabilities
- `consultas-claude`: el trabajador puede correr en un contenedor con la credencial por entorno.

## Impact

- Repositorio: `scripts/validador_scope.py` y sus pruebas, `Dockerfile`, `compose.consultas.yaml` (con la red interna), `scripts/consultas_trabajador.py` (entorno de `claude`), pruebas y `docs/despliegue.md`.
- Atlas: `CONSULTAS_TOKEN` y `CLAUDE_CODE_OAUTH_TOKEN` en `.env`, volumen para las sesiones y el gasto, y la carpeta de libros si se copia.
- Titan: el trabajador queda desactivado; su servicio de usuario sigue documentado para uso local.
- Cuota: la misma cuenta y los mismos límites (solo `admin`, 30 dudas al día, 5 USD diarios de tope).
