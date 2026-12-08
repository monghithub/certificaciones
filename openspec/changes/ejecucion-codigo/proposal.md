## Why

> Propuesto en la biblioteca `conocimiento` y traído aquí el 2026-12-08, al integrar la biblioteca en este repositorio. Sigue sin empezar: falta la revisión humana de `design.md`. Las rutas ya son las de este repositorio.

La consola ya ofrece ejercicios de leer código (cualquier tipo de test con un `codigo`) y de completar código (tipo `completar`). Falta el ejercicio más útil para aprender a programar: **escribir una solución y comprobarla con pruebas**. Para eso hay que ejecutar código que escribe el usuario, es decir, código no confiable. Antes de implementarlo hay que decidir dónde se ejecuta y cómo se aísla.

## What Changes

- Nuevo tipo de ejercicio `ejecutar`. El ejercicio da una plantilla de código, el usuario escribe su solución y la consola la ejecuta contra unas pruebas que declara el autor. Las pruebas pueden ser visibles u ocultas.
- Nuevo componente de ejecución aislado, según la opción que se elija en `design.md`.
- La corrección guarda el código enviado, el resultado de cada prueba y la salida, con un tamaño máximo.
- El validador comprueba que la solución de referencia del autor pasa todas las pruebas.
- Fuera de alcance: lenguajes que necesitan compilación larga, depuración paso a paso y ejecución de código desde las lecciones.

## Capabilities

### New Capabilities

- `ejercicios-ejecutables`: ejercicios de escribir código, su ejecución aislada y su corrección.

### Modified Capabilities

<!-- Ninguna. -->

## Impact

- `schemas/pregunta.schema.json` (tipo `ejecutar`), `curso/correccion.py`, `app/routes/quiz.py` y la plantilla del ejercicio.
- Según la opción, un servicio nuevo en `compose.yaml` o un *runtime* de WebAssembly en `app/static/`.
- Modelo de datos: tamaño de `intento_respuesta.respuesta` (código y salida). Posible migración.
- Documentación: `cursos/informatica-basica/AGENTS.md` (cómo escribir pruebas) y `docs/consola.md` (seguridad).
