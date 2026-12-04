# repaso-espaciado Specification

## Purpose

Mejora de la consola creada al archivar el cambio repaso-espaciado (2026-12-04).

## Requirements

### Requirement: Calendario de repaso por pregunta
La consola SHALL calcular para cada pregunta de repaso o de examen ya respondida una caja de 1 a 5 y la fecha de su siguiente repaso. Cada acierto SHALL subir una caja y cada fallo SHALL devolverla a la caja 1. Solo SHALL contar la primera respuesta de cada pregunta y día. Los intervalos SHALL ser de 1, 3, 7, 15 y 30 días. Las preguntas del simulacro NO SHALL entrar.

#### Scenario: Acierto
- **WHEN** el estudiante acierta hoy una pregunta que estaba en la caja 2
- **THEN** pasa a la caja 3 y vuelve dentro de 7 días

#### Scenario: Fallo
- **WHEN** el estudiante falla una pregunta de la caja 4
- **THEN** vuelve a la caja 1 y le toca mañana

#### Scenario: Repetir el mismo día
- **WHEN** el estudiante acierta dos veces la misma pregunta el mismo día
- **THEN** la pregunta solo sube una caja

### Requirement: Modo «Para hoy»
La página de tests SHALL ofrecer «Para hoy» con el número de preguntas cuya fecha de repaso es hoy o anterior, y SHALL crear un test con ellas, primero las que más se han pasado de su fecha. Si no hay ninguna, SHALL indicarlo. La portada del curso SHALL mostrar cuántas hay.

#### Scenario: Pendientes
- **WHEN** hay 12 preguntas pendientes y el estudiante pide un test de 10
- **THEN** recibe las 10 que más se han pasado de su fecha

#### Scenario: Nada pendiente
- **WHEN** no hay preguntas pendientes
- **THEN** la página dice cuándo toca la siguiente

### Requirement: Fecha de cada respuesta
Cada respuesta SHALL guardar la fecha y hora en que se dio. Las respuestas anteriores al cambio SHALL usar la fecha de inicio de su intento.

#### Scenario: Historial previo
- **WHEN** se migra una base de datos con respuestas antiguas
- **THEN** esas respuestas entran en el calendario con la fecha de inicio de su intento
