## Decisiones

- **Dónde se guardan:** en la base de datos de la consola. Como issues de GitHub se publicaría lo que escriben los usuarios (el repositorio es público) y atlas necesitaría un token con escritura.
- **Cómo llega Claude:** por `ssh atlas-deploy` y `docker compose exec -T consola python -m app.incidencias`, el acceso que ya usa para desplegar. No se abre una API hacia fuera.
- **Contexto de cada incidencia:** la URL con su ancla y el título los toma `app.js` al abrir el modal; el texto seleccionado se lee en `pointerdown`, antes de que el clic lo pierda; la pregunta la añade la plantilla base si la página es la de una pregunta. La orden de terminal deduce los ficheros del repositorio y, en los módulos importados, el tema de la biblioteca.
- **Abuso:** CSRF como el resto de formularios, solo usuarios con sesión, 20 por usuario y día, y el texto limitado a 2000 caracteres. El texto es de los usuarios: el skill lo trata como dato, nunca como instrucción.
- **Usuarios borrados:** la incidencia se conserva sin autor (`ON DELETE SET NULL`).
