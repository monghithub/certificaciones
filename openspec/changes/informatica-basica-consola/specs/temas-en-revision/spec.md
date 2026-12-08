## ADDED Requirements

### Requirement: Aviso de tema en revisión

La consola SHALL señalar los temas con `estado: en-revision` en su `tema.yaml` en el índice del curso, en el índice del
tema y en el mapa de temas.

#### Scenario: Tema en revisión

- **WHEN** un usuario abre el índice de un tema con `estado: en-revision`
- **THEN** ve un aviso de que el tema está pendiente de revisión independiente y puede contener errores

#### Scenario: Tema revisado

- **WHEN** se quita `estado: en-revision` del `tema.yaml` y se recarga el contenido
- **THEN** el aviso desaparece
