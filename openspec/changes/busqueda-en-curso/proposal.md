## Why

El responsable eligió esta mejora el 2026-12-04, de una lista de propuestas para la consola. Hoy solo se puede filtrar el glosario y el mapa de servicios. Para encontrar dónde se explica algo («Savings Plans», «RAG», «ACL de red») hay que recorrer los módulos a mano.

## What Changes

- **Buscador del curso:** un campo en la cabecera de cada curso y la página `/c/<curso>/buscar?q=…`. Busca en la teoría de los módulos (secciones y encabezados), en `servicios.md`, en `trampas.md` y en el glosario.
- **Resultados por apartado:** cada resultado es un encabezado de la teoría, con el módulo, la ruta de encabezados, un fragmento con el término resaltado y un enlace directo al ancla. Las entradas del glosario salen aparte, arriba, y abren su ficha.
- **Búsqueda tolerante:** no distingue mayúsculas ni tildes («configuracion» encuentra «configuración») y busca todas las palabras. Los alias del glosario cuentan como sinónimos.
- **No busca en las preguntas,** para no desvelar respuestas.
- Documentación y pruebas.

## Capabilities

### New Capabilities
- `busqueda-en-curso`: búsqueda de texto en la teoría y el glosario de un curso.

### Modified Capabilities
- Ninguna.

## Impact

- Código: `app/content.py` (índice de apartados al cargar el contenido), `app/routes/course.py` (`GET /buscar`), `buscar.html` (nueva), `base.html` (campo de búsqueda) y `app.css`.
- Sin migración. El índice se rehace con «Recargar contenido».
- Git: rama `feat/busqueda-en-curso` con PR a `main`.
