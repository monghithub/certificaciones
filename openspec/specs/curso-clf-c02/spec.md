# curso-clf-c02 Specification

## Purpose

Curso de preparación de AWS Certified Cloud Practitioner (CLF-C02), creado al archivar el cambio curso-clf-c02.

## Requirements

### Requirement: Fuentes oficiales literales
El curso `clf-c02` SHALL transcribir literalmente la guía oficial de CLF-C02 en `cursos/clf-c02/fuentes/`, con URL, fecha de consulta y versión. Los objetivos `N.M.K` SHALL ser las habilidades (*Skills in*) de cada tarea, por orden de aparición.

#### Scenario: Objetivo de la guía
- **WHEN** se consulta `fuentes/dominio-3.md`
- **THEN** cada habilidad de la guía aparece literal con su id `3.M.K` y los conocimientos de la tarea aparecen como contexto

### Requirement: Cobertura completa
Cada módulo SHALL cubrir en su mapa todos los objetivos de su dominio, y cada objetivo SHALL tener al menos 4 preguntas de examen y 4 de repaso.

#### Scenario: Comprobación de cobertura
- **WHEN** se ejecuta `scripts/comprobar_cobertura.py --preguntas`
- **THEN** los cuatro módulos de `clf-c02` cubren sus objetivos sin errores

### Requirement: Simulacro con el formato oficial
El simulacro SHALL tener 65 preguntas en 90 minutos, solo de opción múltiple y respuesta múltiple, extraídas de un banco rotatorio que cubre los 88 objetivos con las cuotas de los pesos oficiales.

#### Scenario: Intento de simulacro
- **WHEN** un usuario empieza el simulacro
- **THEN** recibe 65 preguntas repartidas según los pesos 24/30/34/12 y el cronómetro marca 90 minutos

### Requirement: Laboratorios documentados
Los laboratorios SHALL estar solo documentados, indicar que no se han ejecutado e incluir coste con fuente oficial, alerta de presupuesto, permisos de consola y de CLI, limpieza y preguntas de reflexión.

#### Scenario: Laboratorio nuevo
- **WHEN** se publica un laboratorio del curso
- **THEN** su primera nota dice que el alumno replica y valida los pasos
