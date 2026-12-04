# Servicios del módulo 01

Servicios de la lista de alcance que aparecen en este dominio. La última columna indica cuándo no conviene y qué usar en su lugar. Disponibilidad consultada el 4 de diciembre de 2026.

| Servicio | Caso de uso | Cuándo NO usarlo |
|---|---|---|
| AWS Well-Architected Tool | Revisar una carga de trabajo contra los seis pilares, gratis en la consola | Para recomendaciones de tamaño de instancias, AWS Compute Optimizer |
| Migration Evaluator | Caso de negocio de la migración: TCO local frente a coste previsto en AWS, sin coste | Para mover los servidores, AWS Transform MGN |
| AWS Transform MGN | Migrar servidores tal cual (rehost) con cortes de minutos; antes AWS Application Migration Service | Para migrar y replicar una base de datos, AWS DMS |
| AWS DMS | Migrar bases de datos y replicar los cambios en curso | Para convertir el esquema a otro motor, AWS SCT |
| AWS SCT | Convertir el esquema de una base de datos a otro motor | Para mover y replicar los datos, AWS DMS |
| AWS Migration Hub | Seguir de forma centralizada una migración | **Cerrado a clientes nuevos** desde el 7-11-2025: AWS remite a AWS Transform |
| AWS Application Discovery Service | Inventariar los servidores locales y sus dependencias | **Cerrado a clientes nuevos**: AWS remite a AWS Transform |
| AWS Transform | Planificar y acelerar migraciones y modernizaciones con IA agéntica | Para replicar solo una base de datos, AWS DMS |
| AWS License Manager | Gestionar licencias y sus reglas, también con BYOL | Para comprar software, AWS Marketplace (módulo 04) |
| AWS Compute Optimizer | Recomendaciones de ajuste del tamaño y recursos ociosos | Para revisar la arquitectura por pilares, AWS Well-Architected Tool |
| AWS CloudFormation | Infraestructura como código: entornos repetibles y versionados | Para una acción puntual que no se repetirá, la consola |
| Amazon CloudFront | Entregar contenido desde ubicaciones de borde con poca latencia | Para guardar los ficheros, Amazon S3 (módulo 03) |
| AWS Auto Scaling | Ajustar la capacidad a la demanda (elasticidad) | Para repartir el tráfico entre instancias, Elastic Load Balancing (módulo 03) |
