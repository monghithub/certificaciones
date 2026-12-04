# preparacion-por-objetivo Specification

## Purpose

Mejora de la consola creada al archivar el cambio preparacion-por-objetivo (2026-12-04).

## Requirements

### Requirement: Estado por objetivo oficial
«Mis estadísticas» SHALL mostrar, para cada objetivo oficial del curso, su descripción, las preguntas respondidas, el porcentaje de aciertos en sus últimas 10 respuestas y un estado. Los estados SHALL ser «sin practicar», «flojo» (menos del 70 %), «en progreso» y «dominado» (al menos el 80 % con 4 respuestas o más). La página SHALL indicar que los umbrales son orientativos.

#### Scenario: Objetivo dominado
- **WHEN** el estudiante ha acertado 9 de sus últimas 10 respuestas del objetivo 3.1.3
- **THEN** el objetivo aparece como «dominado»

#### Scenario: Objetivo sin practicar
- **WHEN** el estudiante no ha respondido ninguna pregunta del objetivo 4.2.4
- **THEN** el objetivo aparece como «sin practicar»

### Requirement: Prioridades de estudio
La consola SHALL listar los 5 objetivos más flojos y los objetivos sin practicar, cada uno con enlace a su sección de teoría y un botón «Practicar este objetivo».

#### Scenario: Enlace a la teoría
- **WHEN** el estudiante pulsa el enlace de un objetivo flojo
- **THEN** llega a la sección del README que el mapa de cobertura asocia a ese objetivo

### Requirement: Practicar un objetivo
El modo `objetivo` SHALL crear un test con preguntas de repaso y de examen del objetivo elegido, empezando por las de repaso si el objetivo está sin practicar o flojo. NO SHALL usar preguntas del simulacro.

#### Scenario: Practicar
- **WHEN** el estudiante pulsa «Practicar este objetivo» en el 2.3.4
- **THEN** recibe un test solo con preguntas del objetivo 2.3.4
