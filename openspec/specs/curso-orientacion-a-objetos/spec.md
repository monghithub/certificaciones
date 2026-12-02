# curso-orientacion-a-objetos Specification

## Purpose

TBD - created by archiving change curso-orientacion-a-objetos. Update Purpose after archive.

## Requirements

### Requirement: Curso por niveles
El catálogo SHALL incluir el curso `orientacion-a-objetos` con cuatro niveles (Iniciación, Básico, Medio y Experto), cada uno como un dominio con sus módulos y objetivos.

#### Scenario: Índice del curso
- **WHEN** un usuario abre el curso
- **THEN** ve los módulos agrupados por nivel, de Iniciación a Experto

### Requirement: Temario propio declarado
Cada `fuentes/dominio-N.md` del curso SHALL indicar que es un temario propio y no una guía oficial de examen. Las referencias de preguntas y glosario SHALL pertenecer a `fuentes_oficiales`.

#### Scenario: Referencia de una pregunta
- **WHEN** una pregunta cita una URL fuera de la documentación oficial de Java o Python
- **THEN** el validador falla

### Requirement: Ejemplos en Java y Python
Cada concepto con código SHALL tener su ejemplo en Java y en Python sobre el mismo caso. Si un lenguaje no tiene el mecanismo, el texto SHALL decirlo y dar la alternativa idiomática.

#### Scenario: Sobrecarga
- **WHEN** el módulo explica la sobrecarga de métodos
- **THEN** muestra el ejemplo en Java y explica qué se usa en Python en su lugar

### Requirement: Prácticas ejecutadas
Las prácticas SHALL ejecutarse en contenedores con versión fija antes de publicarse, y la salida mostrada SHALL ser la obtenida.

#### Scenario: Práctica nueva
- **WHEN** se añade una práctica
- **THEN** su código se ha ejecutado en el contenedor indicado y la salida coincide
