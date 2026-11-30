## ADDED Requirements

### Requirement: Copias horarias comprobadas
El sistema SHALL copiar la base cada hora con la API de copia de SQLite y SHALL dar por válida una copia solo si pasa `integrity_check` y contiene la versión del esquema y algún usuario.

#### Scenario: Copia vacía
- **WHEN** la copia no contiene usuarios
- **THEN** se descarta, el error queda en el registro y se conserva la última válida

### Requirement: Retención
Se SHALL conservar 24 copias horarias, 30 diarias y 12 mensuales. La limpieza MUST NOT borrar la copia válida más reciente.

#### Scenario: Copias fallidas seguidas
- **WHEN** todas las copias fallan durante un mes
- **THEN** la última válida sigue disponible

### Requirement: Réplica en titan
Titan SHALL traer las copias nuevas al encenderse y una vez al día, y SHALL comprobarlas. Las copias de titan MUST NOT poder borrarse desde atlas.

#### Scenario: Titan apagado
- **WHEN** titan se enciende tras varios días
- **THEN** trae las copias que le faltan

### Requirement: Restauración probada
La restauración SHALL guardar antes la base actual y SHALL probarse antes de migrar el avance.

#### Scenario: Restaurar
- **WHEN** se restaura una copia válida
- **THEN** los recuentos coinciden con los de la copia y la base anterior queda guardada
