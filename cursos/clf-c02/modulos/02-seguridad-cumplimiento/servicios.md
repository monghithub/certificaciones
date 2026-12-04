# Servicios del módulo 02

Servicios de la lista de alcance que aparecen en este dominio. La última columna indica cuándo no conviene y qué usar en su lugar. Disponibilidad consultada el 4 de diciembre de 2026.

| Servicio | Caso de uso | Cuándo NO usarlo |
|---|---|---|
| AWS IAM | Usuarios, grupos, roles y políticas con privilegio mínimo, sin coste adicional | Para el acceso de la plantilla a muchas cuentas con un único inicio de sesión, IAM Identity Center |
| AWS IAM Identity Center | Acceso de la plantilla a varias cuentas y aplicaciones, con su directorio o con un IdP externo | Para los clientes de una aplicación web o móvil, Amazon Cognito |
| Amazon Cognito | Registro e inicio de sesión de los usuarios finales de tus aplicaciones | Para que los empleados administren AWS, IAM Identity Center |
| AWS Directory Service | Microsoft Active Directory en AWS o conectado a uno local | Para un inicio de sesión único en AWS sin Active Directory, IAM Identity Center |
| AWS Artifact | Descargar los informes de cumplimiento de AWS y gestionar acuerdos, gratis | Para evaluar el cumplimiento de tus recursos, paquetes de conformidad de AWS Config |
| AWS Audit Manager | Evaluar tus recursos contra marcos de cumplimiento | **Modo de mantenimiento**: sin cuentas nuevas desde el 30-04-2026; AWS remite a los paquetes de conformidad de AWS Config |
| Amazon Inspector | Vulnerabilidades de software y exposición de red en EC2, imágenes de ECR y Lambda | Para detectar actividad maliciosa, Amazon GuardDuty |
| Amazon GuardDuty | Detección continua de amenazas en registros y fuentes de datos | Para buscar CVE sin parchear, Amazon Inspector |
| AWS Security Hub | Vista unificada y priorizada de los hallazgos de varios servicios y cuentas; Security Hub CSPM evalúa contra estándares | Para investigar la causa raíz de un hallazgo, Amazon Detective |
| Amazon Macie | Descubrir datos sensibles en Amazon S3 | Para amenazas activas, Amazon GuardDuty |
| Amazon Detective | Investigar la causa raíz de hallazgos de seguridad | Para detectar las amenazas, Amazon GuardDuty |
| AWS Shield | Protección DDoS: Standard automático y sin coste adicional; Advanced con respuesta ampliada | Para filtrar peticiones HTTP concretas (inyección SQL), AWS WAF |
| AWS WAF | Cortafuegos de aplicaciones web para peticiones HTTP(S) | Para gestionar las reglas en muchas cuentas a la vez, AWS Firewall Manager |
| AWS Firewall Manager | Reglas de WAF, Shield Advanced y grupos de seguridad comunes en varias cuentas | En una sola cuenta con pocas reglas, AWS WAF directamente |
| AWS KMS | Crear y controlar claves de cifrado integradas con los servicios | Si una norma exige un HSM de un solo inquilino bajo tu control, AWS CloudHSM |
| AWS CloudHSM | HSM dedicados bajo el control total del cliente | Para cifrar datos de los servicios sin ese requisito, AWS KMS |
| AWS Certificate Manager | Certificados SSL/TLS para cifrar en tránsito, con renovación | Para claves de cifrado de datos en reposo, AWS KMS |
| AWS Secrets Manager | Guardar y rotar secretos (credenciales, claves de API) | Para parámetros de configuración sin rotación, Parameter Store |
| AWS Systems Manager Parameter Store | Guardar configuración con nombre, también cifrada | Para rotar credenciales automáticamente, AWS Secrets Manager |
| Amazon CloudWatch | Métricas, registros y alarmas en tiempo real | Para saber quién hizo una llamada a la API, AWS CloudTrail |
| AWS CloudTrail | Auditar quién hizo qué y cuándo (90 días de historial sin coste) | Para métricas de rendimiento y alarmas, Amazon CloudWatch |
| AWS Config | Historial de configuración y reglas de conformidad | Para saber quién hizo el cambio, AWS CloudTrail |
| AWS Trusted Advisor | Recomendaciones de buenas prácticas en seis categorías | Para vulnerabilidades del software de las cargas, Amazon Inspector |
| AWS Marketplace | Productos de seguridad de terceros, con el cargo en la factura de AWS | Si basta un servicio de AWS, actívalo en la consola |
