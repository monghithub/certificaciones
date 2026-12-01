## ADDED Requirements

### Requirement: Imagen publicada
La imagen publicada SHALL incluir los cursos del repositorio y MUST NOT incluir `libros.yaml`, bases de datos ni ficheros `.env`.

#### Scenario: Material local presente
- **WHEN** existe un `libros.yaml` local al construir
- **THEN** no aparece en la imagen
