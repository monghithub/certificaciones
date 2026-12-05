# incidencias Specification

## Purpose

Incidencias de los usuarios, creada al archivar el cambio incidencias (2026-12-05). Los usuarios comunican los errores que ven, y un administrador o una sesión de Claude los revisa, los corrige y les responde.

## Requirements

### Requirement: Comunicar una incidencia
Todo usuario con sesión SHALL poder comunicar un error desde cualquier página con el botón 🚩. La incidencia SHALL guardar la página, la pregunta si la página es la de una pregunta, el texto seleccionado y lo que cuenta el usuario.

#### Scenario: Error en una lección
- **WHEN** un usuario selecciona una frase de una lección, pulsa 🚩 y envía el formulario
- **THEN** queda una incidencia abierta con la página, la frase y su texto, y el usuario vuelve a la misma página

#### Scenario: Abuso
- **WHEN** un usuario ya ha comunicado 20 incidencias en 24 horas, o envía una URL externa
- **THEN** no se guarda la nueva incidencia, o se guarda con la portada como página

### Requirement: Seguimiento por el usuario
Cada usuario SHALL ver solo sus incidencias, con su estado y la nota con que se cerraron.

#### Scenario: Incidencia resuelta
- **WHEN** se resuelve una incidencia con una nota
- **THEN** quien la comunicó ve «Resuelta» y la nota en «Mis incidencias»

### Requirement: Revisión
Los administradores SHALL poder listar, filtrar y cerrar las incidencias en la consola, y una sesión de Claude SHALL poder hacerlo con `python -m app.incidencias` dentro del contenedor.

#### Scenario: Sesión de Claude
- **WHEN** Claude ejecuta `listar --json` en atlas
- **THEN** recibe las incidencias abiertas con los ficheros del repositorio y, si procede, el tema de la biblioteca donde corregirlas
