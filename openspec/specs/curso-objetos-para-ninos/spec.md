# curso-objetos-para-ninos Specification

## Purpose

Versión infantil (unos 10 años) de los niveles de iniciación y básico de orientación a objetos, aparte del curso de adultos, con lenguaje sencillo, una leyenda fija de símbolos y código real en Java y Python.

## Requirements

### Requirement: Curso infantil aparte
El catálogo SHALL incluir el curso `objetos-para-ninos` con dos niveles (Empezamos y Básico), cada uno como un dominio. El curso `orientacion-a-objetos` MUST NOT cambiar por este curso.

#### Scenario: Índice del curso
- **WHEN** un usuario abre el curso infantil
- **THEN** ve los módulos agrupados en «Nivel 1: Empezamos» y «Nivel 2: Básico»

### Requirement: Lenguaje para niños
Las lecciones SHALL hablar de tú, con frases cortas y ejemplos de la vida diaria de un niño. Cada palabra técnica SHALL aparecer después de su palabra sencilla, y el glosario SHALL recoger las dos.

#### Scenario: Primera aparición de «clase»
- **WHEN** una lección usa por primera vez la palabra «clase»
- **THEN** antes ha dicho «molde» y la presenta como la palabra que usan los programadores

### Requirement: Simbología fija
Los diagramas SHALL usar solo la leyenda de símbolos del curso y flechas con palabras. La notación UML MUST NOT aparecer antes de la lección que la presenta en el nivel 2.

#### Scenario: Diagrama de herencia
- **WHEN** una lección dibuja una clase hija
- **THEN** la flecha dice «es un» y usa los símbolos de la leyenda, sin triángulos UML

### Requirement: Código real ejecutado
Cada ejemplo SHALL ir en Java y en Python, en pestañas, y las prácticas SHALL ejecutarse en contenedores con versión fija antes de publicarse, con la salida obtenida.

#### Scenario: Práctica nueva
- **WHEN** se añade una práctica
- **THEN** su código se ha ejecutado en los dos lenguajes y la salida mostrada coincide
