# busqueda-en-curso Specification

## Purpose

Mejora de la consola creada al archivar el cambio busqueda-en-curso (2026-12-04).

## Requirements

### Requirement: Buscar en el curso
Cada curso SHALL tener un buscador que encuentre apartados de la teoría, de `servicios.md` y de `trampas.md`, y entradas del glosario, que contengan todas las palabras de la consulta. La búsqueda NO SHALL distinguir mayúsculas ni tildes, y NO SHALL buscar en los bancos de preguntas.

#### Scenario: Sin tildes
- **WHEN** el estudiante busca «facturacion consolidada» en CLF-C02
- **THEN** obtiene el apartado de facturación consolidada del módulo 04 con enlace a su ancla

#### Scenario: Alias del glosario
- **WHEN** el estudiante busca «Reserved Instances»
- **THEN** obtiene la entrada del glosario de las instancias reservadas y los apartados que hablan de ellas

### Requirement: Resultados navegables
Cada resultado SHALL mostrar el módulo, la ruta de encabezados y un fragmento con la coincidencia resaltada, y SHALL enlazar al ancla del apartado. El texto mostrado SHALL estar escapado.

#### Scenario: Fragmento
- **WHEN** hay coincidencias
- **THEN** cada resultado muestra unos 160 caracteres alrededor de la primera coincidencia, con el término resaltado

#### Scenario: Sin resultados
- **WHEN** no hay coincidencias
- **THEN** la página lo indica y sugiere revisar el glosario
