## ADDED Requirements

### Requirement: Curso de contraseñas en el catálogo
El catálogo SHALL incluir el curso `contrasenas-seguras`, con sus módulos agrupados en los bloques Empezar, Uso diario, y Seguridad y mantenimiento.

#### Scenario: Índice del curso
- **WHEN** un usuario abre el curso
- **THEN** ve los 6 módulos agrupados en los tres bloques

### Requirement: Lenguaje para cualquier usuario
Las lecciones SHALL hablar de tú y explicar cada término técnico la primera vez que aparece. El glosario SHALL recogerlo.

#### Scenario: Primera aparición de «phishing»
- **WHEN** una lección usa por primera vez la palabra «phishing»
- **THEN** antes ha explicado el engaño con un ejemplo

### Requirement: Sin datos privados
El curso MUST NOT contener direcciones de servidores reales, correos personales ni contraseñas en uso.

#### Scenario: Ejemplo con un servidor propio
- **WHEN** una lección explica cómo conectar la extensión con un servidor propio
- **THEN** habla de «su dirección» o usa un dominio de ejemplo
