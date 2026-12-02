# copias-consola Specification

## Purpose

TBD - created by archiving change despliegue-atlas. Update Purpose after archive.

## Requirements

### Requirement: Copia diaria comprobada
El sistema SHALL copiar la base una vez al día, el primer momento del día en que el servidor esté encendido, con la API de copia de SQLite y SHALL dar por válida una copia solo si pasa `integrity_check` y contiene la versión del esquema y algún usuario.

#### Scenario: Copia vacía
- **WHEN** la copia no contiene usuarios
- **THEN** se descarta, el error queda en el registro y se conserva la última válida

### Requirement: Retención
Se SHALL conservar la última copia de los 30 últimos días con copia y de los 12 últimos meses con copia. La limpieza MUST NOT borrar la copia válida más reciente.

#### Scenario: Copias fallidas seguidas
- **WHEN** todas las copias fallan durante un mes
- **THEN** la última válida sigue disponible

### Requirement: Réplica en titan
Mientras esté encendido, titan SHALL traer cada hora las copias diarias que le falten, y SHALL comprobarlas. Las copias de titan MUST NOT poder borrarse desde atlas.

#### Scenario: Titan apagado
- **WHEN** titan se enciende tras varios días
- **THEN** trae las copias que le faltan

#### Scenario: Atlas apagado
- **WHEN** titan no puede conectar con atlas
- **THEN** termina sin error y lo intenta en la hora siguiente

### Requirement: Restauración probada
La restauración SHALL guardar antes la base actual y SHALL probarse antes de migrar el avance.

#### Scenario: Restaurar
- **WHEN** se restaura una copia válida
- **THEN** los recuentos coinciden con los de la copia y la base anterior queda guardada
