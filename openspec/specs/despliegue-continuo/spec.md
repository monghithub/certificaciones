# despliegue-continuo Specification

## Purpose

TBD - created by archiving change despliegue-atlas. Update Purpose after archive.

## Requirements

### Requirement: Publicación y despliegue desde main
La CI SHALL publicar la imagen y desplegarla solo en un `push` a `main`, con todas las comprobaciones en verde y `DESPLIEGUE_ATLAS=true`. Un `pull_request` MUST NOT publicar, desplegar ni acceder a los secretos.

#### Scenario: Comprobación fallida
- **WHEN** falla una comprobación en `main`
- **THEN** no se publica ni se despliega

#### Scenario: Desactivado
- **WHEN** `DESPLIEGUE_ATLAS` no está definida
- **THEN** la CI termina sin desplegar

### Requirement: Clave restringida
La clave de la CI SHALL ejecutar únicamente el script de despliegue, que SHALL rechazar todo argumento que no sea un resumen `sha256` válido.

#### Scenario: Orden distinta
- **WHEN** se conecta con esa clave y se pide otra orden
- **THEN** el script la rechaza sin ejecutar nada

### Requirement: Copia previa y vuelta atrás
El despliegue SHALL exigir una copia válida previa y SHALL volver a la versión anterior si la nueva no está sana a tiempo.

#### Scenario: Sin copia válida
- **WHEN** la copia previa falla
- **THEN** no se cambia de versión

#### Scenario: Versión que no arranca
- **WHEN** la versión nueva no llega a estar sana
- **THEN** vuelve la anterior, se restaura la base si hubo migración y el job falla

### Requirement: Sin acceso libre en Internet
El despliegue SHALL negarse si `ACCESO_LIBRE_USUARIO` está definido.

#### Scenario: Acceso libre definido
- **WHEN** el `.env` del servidor define `ACCESO_LIBRE_USUARIO`
- **THEN** el despliegue termina con error y no cambia nada
