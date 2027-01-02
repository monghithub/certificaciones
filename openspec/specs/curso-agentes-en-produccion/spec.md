# curso-agentes-en-produccion Specification

## Purpose
Curso propio sobre cómo diseñar, evaluar, operar y controlar agentes de IA en producción: temario, prácticas repetibles y reglas de fuentes.
## Requirements

### Requirement: Curso de agentes en el catálogo
El catálogo SHALL incluir el curso `agentes-en-produccion`, con sus módulos agrupados en los bloques Diseño, Evaluación, Operación, Control y Proyecto final.

#### Scenario: Índice del curso
- **WHEN** un usuario matriculado abre el curso
- **THEN** ve los 20 módulos agrupados en los cinco bloques

### Requirement: Prácticas repetibles
Cada módulo SHALL terminar con una práctica que se ejecuta sin red, sin claves y con salida comprobable.

#### Scenario: Ejecución de todas las prácticas
- **WHEN** se lanza `practicas/ejecutar.sh`
- **THEN** la salida de cada práctica coincide con su `salida.txt`

### Requirement: Salidas de modelos reales identificadas
Las salidas obtenidas con un modelo real SHALL indicar el modelo y que el resultado varía.

#### Scenario: Variante con Ollama
- **WHEN** una lección muestra la salida de `real.py`
- **THEN** dice qué modelo se usó, en qué fecha y que otra ejecución puede ser distinta

### Requirement: Sin tarifas caducables
El curso MUST NOT presentar como vigentes precios de modelos o de servicios.

#### Scenario: Cálculo de coste
- **WHEN** una lección calcula el coste de una ejecución
- **THEN** usa precios ficticios y lo indica
