# Trampas habituales del módulo 02

| Objetivo | Trampa | Lo correcto |
|---|---|---|
| 2.1.1 | «Está en AWS, luego AWS lo protege todo» | AWS protege la nube; el cliente protege lo que pone en ella |
| 2.1.2 | «AWS configura mis permisos de S3» | Los permisos, la clasificación de los datos y el cifrado los decide el cliente |
| 2.1.2 | El cliente audita físicamente los centros de datos | No tiene acceso; usa los informes de AWS Artifact |
| 2.1.3 | Confundir el SO anfitrión con el SO invitado | El anfitrión es de AWS; el invitado de una instancia EC2 es del cliente |
| 2.1.4 | «Compartido» = los dos hacen lo mismo | Cada uno aplica el control en su capa (parches, configuración, formación) |
| 2.1.5 | En Lambda el cliente no responde de nada | Sigue respondiendo de su código, sus datos y los permisos de la función |
| 2.1.5 | En RDS el cliente parchea el sistema operativo | Lo hace AWS; el cliente gestiona datos, accesos y configuración |
| 2.2.1 | Buscar en Artifact el cumplimiento de mis recursos | Artifact da los informes de AWS; para tus recursos, paquetes de conformidad de AWS Config |
| 2.2.1 | Elegir AWS Audit Manager para un proyecto nuevo | Está en modo de mantenimiento y no admite cuentas nuevas; AWS remite a AWS Config |
| 2.2.2 | «Si uso AWS, ya cumplo el RGPD» | AWS aporta infraestructura y herramientas; el cumplimiento de la aplicación es del cliente |
| 2.2.3 | Inspector = GuardDuty | Inspector busca vulnerabilidades; GuardDuty detecta amenazas |
| 2.2.3 | Security Hub detecta las amenazas por sí mismo | Correlaciona y prioriza hallazgos de otros servicios y evalúa estándares |
| 2.2.4 | Cifrar en reposo protege los datos en la red | En tránsito hace falta TLS; son protecciones distintas |
| 2.2.4 | KMS = CloudHSM | KMS es gestionado; CloudHSM da HSM de un solo inquilino bajo tu control |
| 2.2.5 | CloudTrail = CloudWatch | CloudTrail audita llamadas a la API; CloudWatch supervisa métricas y registros |
| 2.2.5 | CloudTrail = Config | CloudTrail dice quién hizo el cambio; Config, cómo quedó la configuración y si cumple las reglas |
| 2.2.6 | Todos los servicios están en todos los programas | Hay que comprobar la lista de servicios en el ámbito de cada programa |
| 2.3.1 | Guardar contraseñas en el código | Usar Secrets Manager (con rotación) o Parameter Store |
| 2.3.1 | Elegir Parameter Store para rotar credenciales | La rotación integrada es de Secrets Manager |
| 2.3.2 | Crear usuarios duplicados en cada cuenta | Roles entre cuentas o IAM Identity Center |
| 2.3.3 | Dar `AdministratorAccess` «para que funcione» | Privilegio mínimo: una política administrada por el cliente más restrictiva |
| 2.3.3 | Las políticas administradas por AWS se pueden editar | No; se crea una política administrada por el cliente |
| 2.3.4 | Crear instancias exige el usuario raíz | Lo hace cualquier identidad con permisos; el raíz solo para sus tareas exclusivas |
| 2.3.5 | Claves de acceso del raíz para la CLI | No se crean; se usa otra identidad con permisos justos |
| 2.3.6 | Cognito para los empleados que administran AWS | Cognito es para usuarios de aplicaciones; para la plantilla, IAM Identity Center |
| 2.4.1 | Shield Standard hay que contratarlo | Está activo para todos sin coste adicional; se contrata Shield Advanced |
| 2.4.1 | Shield para bloquear inyección SQL | Eso es AWS WAF; Shield es para DDoS |
| 2.4.2 | En AWS solo hay seguridad de AWS | AWS Marketplace ofrece productos de terceros |
| 2.4.3 | Buscar guías de buenas prácticas en Artifact | Están en el Security Blog, el Knowledge Center (AWS re:Post) y la documentación |
| 2.4.4 | Trusted Advisor = Inspector | Trusted Advisor da buenas prácticas en seis categorías; Inspector, vulnerabilidades del software |
