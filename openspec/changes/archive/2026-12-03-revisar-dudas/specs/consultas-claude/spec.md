## ADDED Requirements

### Requirement: Revisión de dudas por los administradores
La consola SHALL ofrecer a los administradores un listado de todas las conversaciones con Claude de todos los usuarios y cursos, con filtros por curso, usuario y estado, y el detalle de cada una en solo lectura. Un usuario que no sea administrador MUST NOT acceder.

#### Scenario: Listado
- **WHEN** un administrador abre «Dudas» en la administración
- **THEN** ve las conversaciones de todos los usuarios, la más reciente primero

#### Scenario: Usuario sin permiso
- **WHEN** un usuario con rol `user` abre la página
- **THEN** recibe un 403

### Requirement: Borrado de conversaciones
Un administrador SHALL poder borrar una conversación entera, con confirmación. Si tenía una duda en cola o en curso, la respuesta que llegue después SHALL descartarse sin error en el trabajador.

#### Scenario: Borrar
- **WHEN** el administrador confirma el borrado
- **THEN** la conversación y sus mensajes desaparecen de la base

#### Scenario: Respuesta tardía
- **WHEN** el trabajador entrega la respuesta de una duda de una conversación borrada
- **THEN** la consola la descarta y el trabajador sigue con la siguiente

### Requirement: Olvido en el trabajador
La consola SHALL anotar cada conversación borrada y entregarla al trabajador por la API interna hasta que este confirme el olvido. El trabajador SHALL quitar de su caché las respuestas de esa conversación y borrar su sesión de Claude.

#### Scenario: Respuesta borrada
- **WHEN** se borra una conversación y después alguien hace la misma duda sobre la misma pregunta
- **THEN** el trabajador no reutiliza la respuesta borrada y llama a Claude
