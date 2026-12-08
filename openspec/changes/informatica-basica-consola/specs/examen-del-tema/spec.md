## ADDED Requirements

### Requirement: Examen del tema

La consola SHALL ofrecer en cada tema con preguntas de repaso un examen de 20 preguntas al azar repartidas entre sus
lecciones, o todas si tiene menos.

#### Scenario: Iniciar el examen

- **WHEN** el usuario pulsa «Hacer el examen del tema»
- **THEN** empieza un intento en modo examen con min(20, nº de preguntas del tema) preguntas de todas las lecciones

### Requirement: Tema aprobado

Un tema SHALL quedar aprobado para un usuario cuando termina un examen del tema con más de un 60 % de aciertos sobre el
total de preguntas.

#### Scenario: Justo el 60 %

- **WHEN** el usuario termina un examen con 12 aciertos de 20
- **THEN** el tema no queda aprobado

#### Scenario: Aprobado en el mapa

- **WHEN** el usuario aprueba un tema
- **THEN** el mapa lo marca como aprobado y los temas cuyos requisitos están todos aprobados aparecen en «Puedes empezar
  ya»
