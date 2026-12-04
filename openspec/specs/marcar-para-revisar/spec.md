# marcar-para-revisar Specification

## Purpose

Mejora de la consola creada al archivar el cambio marcar-para-revisar (2026-12-04).

## Requirements

### Requirement: Marcar preguntas en el simulacro
Durante un simulacro, el estudiante SHALL poder marcar y desmarcar cualquier pregunta para revisarla, haya respondido o no. Las marcas SHALL conservarse al recargar o reanudar el intento y NO SHALL afectar a la nota.

#### Scenario: Marcar y reanudar
- **WHEN** el estudiante marca la pregunta 12, cierra el navegador y reanuda el simulacro
- **THEN** la pregunta 12 sigue marcada

### Requirement: Cambiar la respuesta antes de entregar
En un simulacro sin modo estudio, el estudiante SHALL poder cambiar una respuesta mientras el intento esté abierto y en plazo, y SHALL contar la última. En los demás tests y en el modo estudio, la respuesta SHALL ser definitiva.

#### Scenario: Cambio en el simulacro
- **WHEN** el estudiante responde B, vuelve a la pregunta y elige C antes de entregar
- **THEN** el resultado corrige la C

#### Scenario: Modo con corrección
- **WHEN** el estudiante intenta cambiar una respuesta en un test por módulo
- **THEN** se mantiene la primera respuesta

### Requirement: Pantalla de revisión
Antes de entregar un simulacro, la consola SHALL mostrar todas las preguntas con su estado (respondida, sin responder, marcada), con enlace a cada una y filtros por estado. Al entregar con preguntas sin responder o marcadas, SHALL pedir confirmación.

#### Scenario: Entregar con huecos
- **WHEN** quedan 3 preguntas sin responder y el estudiante pulsa «Entregar»
- **THEN** la consola avisa de que hay 3 sin responder y pide confirmación
