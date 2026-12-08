## ADDED Requirements

### Requirement: Mapa de temas y requisitos

La consola SHALL ofrecer en los cursos con temas (módulos con `tema.yaml`) un mapa con todos los temas escritos y
planificados, colocados por niveles de dependencia, con una arista de cada requisito al tema que lo necesita.

#### Scenario: Vista inicial

- **WHEN** un usuario abre el mapa de temas
- **THEN** ve los temas sin requisitos y cuántos temas hay escritos, en revisión y pendientes de escribir

#### Scenario: Seleccionar un tema

- **WHEN** el usuario pulsa un tema
- **THEN** se muestran sus requisitos hasta los temas de partida y los temas que abre, el resto se atenúa y un panel
  indica su estado, lo que le falta completar y el enlace al tema

#### Scenario: Sin JavaScript

- **WHEN** el navegador no ejecuta JavaScript
- **THEN** la página ofrece el mismo contenido como lista por niveles, con lo que depende y lo que abre cada tema

### Requirement: Temas planificados

Los temas declarados en `planificados.yaml` SHALL aparecer en el mapa como pendientes de escribir.

#### Scenario: Lo que falta escribir

- **WHEN** un tema planificado depende de otro tema planificado
- **THEN** la página indica que antes hay que escribir ese otro tema

### Requirement: Lo que abre cada tema

El índice de un tema SHALL listar los temas que lo tienen como requisito, escritos o planificados, con un enlace a su
posición en el mapa.

#### Scenario: Índice del tema

- **WHEN** un usuario abre un tema del que dependen otros
- **THEN** ve la caja «Este tema abre» y el enlace «Ver en el mapa»
