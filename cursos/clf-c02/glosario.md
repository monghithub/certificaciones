# Glosario: AWS Certified Cloud Practitioner (CLF-C02)

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 91 términos.

## A

- **Agilidad** (agility). *Concepto.* Rapidez para probar, lanzar y cambiar, porque los recursos están disponibles en minutos y se borran cuando ya no hacen falta.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Ajuste del tamaño** (rightsizing). *Técnica.* Adaptar el tipo y el tamaño de los recursos a lo que la carga de trabajo necesita de verdad, mirando la media y los picos de uso.
  - Referencia: <https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html>
- **Alta disponibilidad** (high availability). *Concepto.* Capacidad de un sistema de seguir dando servicio aunque falle una parte. En AWS se consigue repartiendo la aplicación entre varias zonas de disponibilidad.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
- **AWS Application Discovery Service**. *Servicio.* Servicio para descubrir los servidores locales, su uso y sus dependencias antes de migrar. Cerrado a clientes nuevos; AWS remite a AWS Transform.
  - Usar cuando: Ya lo usabas para inventariar el entorno local.
  - No usar cuando: Eres cliente nuevo; AWS remite a AWS Transform.
  - Referencia: <https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html>
- **AWS Artifact**. *Servicio.* Portal gratuito para descargar los informes de seguridad y cumplimiento de AWS (ISO, PCI, SOC) y para revisar, aceptar y seguir los acuerdos con AWS.
  - Usar cuando: Un auditor pide pruebas de los controles de la infraestructura de AWS.
  - No usar cuando: Quieres evaluar el cumplimiento de tus propios recursos; usa los paquetes de conformidad de AWS Config.
  - Referencia: <https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html>
- **AWS Audit Manager** (Audit Manager). *Servicio.* Servicio para evaluar y documentar el cumplimiento de tus recursos frente a marcos como SOC 2, PCI DSS o HIPAA. Está en modo de mantenimiento y no admite cuentas nuevas desde el 30 de abril de 2026.
  - Usar cuando: Ya lo usas en una cuenta existente.
  - No usar cuando: Empiezas un proyecto nuevo; AWS remite a los paquetes de conformidad de AWS Config.
  - Referencia: <https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html>
- **AWS Auto Scaling**. *Servicio.* Servicio que ajusta automáticamente la capacidad de los recursos según la demanda; aporta elasticidad.
  - Usar cuando: La demanda varía y quieres pagar solo la capacidad necesaria.
  - No usar cuando: Quieres repartir el tráfico entre instancias; para eso, Elastic Load Balancing.
  - Referencia: <https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html>

## C

- **AWS Certificate Manager** (ACM). *Servicio.* Crea, guarda y renueva certificados SSL/TLS públicos y privados para proteger sitios web y aplicaciones.
  - Usar cuando: Quieres servir una web o una API por HTTPS sin gestionar a mano la renovación de certificados.
  - No usar cuando: Quieres guardar claves de cifrado de datos; usa AWS KMS.
  - Referencia: <https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html>
- **Cifrado en reposo** (encryption at rest). *Concepto.* Cifrado de los datos guardados en disco. Por ejemplo, Amazon S3 cifra los objetos nuevos con SSE-S3 desde el 5 de enero de 2023, sin coste adicional.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html>
- **Cifrado en tránsito** (encryption in transit). *Concepto.* Cifrado de los datos mientras viajan por la red, normalmente con SSL/TLS (HTTPS).
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html>
- **Clave de acceso** (claves de acceso, access key, access keys). *Concepto.* Credencial de larga duración (identificador y clave secreta) de un usuario de IAM o del usuario raíz para firmar peticiones a la CLI o a la API. AWS recomienda usar credenciales temporales con roles en su lugar.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html>
- **AWS Cloud Adoption Framework** (AWS CAF, CAF). *Concepto.* Marco de AWS para transformarse digitalmente con la nube. Busca menos riesgo, mejor desempeño ESG, más ingresos y más eficiencia; tiene seis perspectivas (negocio, personas, gobierno, plataforma, seguridad y operaciones) y cuatro fases (Envision, Align, Launch y Scale).
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html>
- **AWS CloudFormation**. *Servicio.* Servicio de infraestructura como código - una plantilla describe los recursos y CloudFormation los crea y configura, de forma repetible en varias Regiones.
  - Usar cuando: Quieres crear entornos iguales y versionados sin pasos manuales.
  - No usar cuando: Es una acción puntual que no se va a repetir; basta la consola.
  - Referencia: <https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html>
- **Amazon CloudFront**. *Servicio.* Red de entrega de contenido de AWS que sirve contenido desde ubicaciones de borde cercanas a los usuarios.
  - Usar cuando: Hay que entregar contenido a usuarios de todo el mundo con poca latencia.
  - No usar cuando: Hay que guardar los ficheros; para eso, Amazon S3.
  - Referencia: <https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html>
- **AWS CloudHSM** (CloudHSM). *Servicio.* Módulos de seguridad de hardware (HSM) de un solo inquilino en la nube, bajo el control total del cliente, para operaciones criptográficas y almacenamiento de claves.
  - Usar cuando: Una norma exige un HSM dedicado bajo tu control.
  - No usar cuando: Solo necesitas cifrar datos de los servicios de AWS; usa AWS KMS.
  - Referencia: <https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html>
- **AWS CloudTrail** (CloudTrail). *Servicio.* Registra como eventos las acciones de usuarios, roles y servicios hechas desde la consola, la CLI, los SDK y las API. El historial de eventos guarda sin coste 90 días de eventos de administración por Región.
  - Usar cuando: Necesitas auditar quién hizo qué y cuándo en la cuenta.
  - No usar cuando: Quieres métricas de rendimiento o alarmas; usa Amazon CloudWatch.
  - Referencia: <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html>
- **Amazon CloudWatch** (CloudWatch). *Servicio.* Supervisa en tiempo real los recursos y las aplicaciones de AWS con métricas, registros y alarmas.
  - Usar cuando: Quieres vigilar el rendimiento y el estado y recibir alarmas.
  - No usar cuando: Quieres saber quién hizo una llamada a la API; usa AWS CloudTrail.
  - Referencia: <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html>
- **Amazon Cognito** (Cognito). *Servicio.* Plataforma de identidad para aplicaciones web y móviles - directorio de usuarios, servidor de autenticación y servicio de autorización para los usuarios finales de tus aplicaciones.
  - Usar cuando: Los clientes de tu aplicación deben registrarse e iniciar sesión.
  - No usar cuando: Quieres dar a tu plantilla acceso a las cuentas de AWS; usa IAM Identity Center.
  - Referencia: <https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html>
- **Computación en la nube** (cloud computing). *Concepto.* Uso de recursos informáticos (servidores, almacenamiento, bases de datos, red, software) a través de internet, bajo demanda y pagando por lo que se usa.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **AWS Compute Optimizer**. *Servicio.* Servicio que analiza la configuración y las métricas de uso de los recursos para recomendar su ajuste del tamaño y detectar recursos ociosos.
  - Usar cuando: Quieres saber si tus recursos están sobredimensionados o parados.
  - No usar cuando: Quieres revisar toda la arquitectura por pilares; entonces, AWS Well-Architected Tool.
  - Referencia: <https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html>
- **AWS Config** (Config, paquetes de conformidad, conformance packs). *Servicio.* Guarda el inventario y el historial de configuración de los recursos y los evalúa con reglas, marcando como no conformes los que las incumplen. Los paquetes de conformidad agrupan reglas para un marco.
  - Usar cuando: Quieres saber cómo estaba configurado un recurso o si cumple tus reglas.
  - No usar cuando: Quieres saber quién hizo un cambio; usa AWS CloudTrail.
  - Referencia: <https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html>
- **Control compartido** (controles compartidos, shared controls). *Concepto.* Control que aplican AWS y el cliente, cada uno en su capa - por ejemplo, la gestión de parches, la gestión de la configuración y la formación. Se distingue de los controles heredados (físicos) y de los específicos del cliente.
  - Referencia: <https://aws.amazon.com/compliance/shared-responsibility-model/>
- **Coste total de propiedad** (TCO). *Métrica.* Todo lo que cuesta un entorno - servidores y almacenamiento, software y licencias, soporte, instalaciones, energía, espacio y personal - y no solo el precio del hardware.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html>

## D

- **AWS Database Migration Service** (AWS DMS). *Servicio.* Servicio que migra bases de datos relacionales, almacenes de datos, NoSQL y otros, de una vez o replicando los cambios en curso para mantener origen y destino sincronizados.
  - Usar cuando: Hay que migrar una base de datos con el mínimo corte.
  - No usar cuando: Hay que convertir el esquema a otro motor; eso lo hace AWS Schema Conversion Tool.
  - Referencia: <https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html>
- **Amazon Detective** (Detective). *Servicio.* Ayuda a investigar la causa raíz de hallazgos de seguridad o actividad sospechosa, con visualizaciones creadas a partir de los registros de los recursos.
  - Usar cuando: Ya tienes un hallazgo y quieres investigar su origen.
  - No usar cuando: Quieres detectar las amenazas; usa Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html>
- **AWS Directory Service** (Directory Service). *Servicio.* Ofrece Microsoft Active Directory en AWS o conectado a uno local, para usarlo con otros servicios de AWS.
  - Usar cuando: Tus aplicaciones necesitan Active Directory.
  - No usar cuando: Solo quieres un inicio de sesión único para la plantilla en AWS; usa IAM Identity Center.
  - Referencia: <https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html>

## E

- **Amazon EC2** (Amazon Elastic Compute Cloud, EC2). *Servicio.* Servidores virtuales (instancias) en la nube. Es infraestructura como servicio - el cliente gestiona el sistema operativo invitado, sus parches, el software instalado y los grupos de seguridad.
  - Usar cuando: Necesitas control total del sistema operativo y del software del servidor.
  - No usar cuando: Solo quieres ejecutar código por eventos sin gestionar servidores; usa AWS Lambda.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html>
- **Economías de escala** (economies of scale). *Concepto.* Ventaja de coste que obtiene AWS por operar infraestructura para muchísimos clientes; permite a cada cliente un coste variable más bajo del que obtendría por su cuenta.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Eficiencia del rendimiento** (performance efficiency). *Concepto.* Pilar del Well-Architected sobre usar los recursos con eficiencia para cumplir los requisitos y mantenerla cuando cambian la demanda y la tecnología.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **Elasticidad** (elasticity). *Concepto.* Capacidad de aumentar y reducir los recursos automáticamente según la demanda, pagando solo por lo que se usa en cada momento.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Estrategias de migración (7 R)** (7 R). *Concepto.* Las siete formas de llevar una carga de trabajo a AWS - retire, retain, rehost, relocate, repurchase, replatform y refactor.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Excelencia operativa** (operational excellence). *Concepto.* Pilar del Well-Architected sobre dar soporte al desarrollo, ejecutar las cargas de trabajo con eficacia, entender su operación y mejorar continuamente los procesos.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

## F

- **Federación de identidades** (federación, identity federation, federated). *Concepto.* Acceso a AWS con identidades gestionadas fuera, en un proveedor de identidades compatible con SAML 2.0 u OIDC, mediante credenciales temporales. Es lo que AWS recomienda para las personas.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html>
- **Fiabilidad** (reliability). *Concepto.* Pilar del Well-Architected sobre que una carga de trabajo haga su función correcta y consistentemente cuando se espera, incluida la recuperación de fallos.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Firewall Manager** (Firewall Manager). *Servicio.* Administra de forma centralizada, en varias cuentas y recursos, protecciones como AWS WAF, Shield Advanced, grupos de seguridad y AWS Network Firewall.
  - Usar cuando: Una organización con muchas cuentas quiere reglas de cortafuegos comunes.
  - No usar cuando: Tienes una sola cuenta y pocas reglas; configura AWS WAF directamente.
  - Referencia: <https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html>

## G

- **Gasto de capital** (CapEx). *Concepto.* Inversión por adelantado en activos, como comprar servidores o construir un centro de datos. Es un coste fijo que se paga aunque no se use.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Gasto operativo** (OpEx). *Concepto.* Gasto que se paga a medida que se usa. En la nube los costes son variables - pagas solo lo que consumes.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Grupo de seguridad** (grupos de seguridad, security group, security groups). *Concepto.* Cortafuegos virtual que proporciona AWS para controlar el tráfico de entrada y salida de una instancia. Su configuración es responsabilidad del cliente.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html>
- **Grupo de usuarios de IAM** (grupo de IAM, IAM user group). *Concepto.* Conjunto de usuarios de IAM que reciben los permisos de las políticas del grupo. Un usuario puede estar en varios grupos.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html>
- **Amazon GuardDuty** (GuardDuty). *Servicio.* Detección de amenazas - analiza continuamente registros y fuentes de datos con inteligencia de amenazas y aprendizaje automático para detectar, por ejemplo, credenciales comprometidas o exfiltración de datos.
  - Usar cuando: Quieres detectar actividad sospechosa o maliciosa en tus cuentas.
  - No usar cuando: Quieres buscar vulnerabilidades del software; usa Amazon Inspector.
  - Referencia: <https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html>

## I

- **AWS IAM** (IAM, AWS Identity and Access Management). *Servicio.* Servicio sin coste adicional para controlar quién se autentica y qué puede hacer en AWS, con usuarios, grupos, roles y políticas.
  - Usar cuando: Quieres dar permisos con el privilegio mínimo a personas y cargas de trabajo.
  - No usar cuando: Quieres gestionar el acceso de la plantilla a muchas cuentas con un único inicio de sesión; usa IAM Identity Center.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html>
- **AWS IAM Identity Center** (IAM Identity Center). *Servicio.* Solución de AWS para dar a la plantilla acceso a varias cuentas y aplicaciones con un único inicio de sesión, con usuarios propios o conectados a un proveedor de identidades externo. Sin coste adicional.
  - Usar cuando: Muchos empleados deben entrar en varias cuentas de AWS con su usuario corporativo.
  - No usar cuando: Quieres registrar a los clientes de tu aplicación web o móvil; usa Amazon Cognito.
  - Referencia: <https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html>
- **Información de último acceso** (last accessed information, access advisor). *Concepto.* Información de IAM que indica cuándo se usaron por última vez los permisos de una identidad, para quitar los que no se usan y acercarse al privilegio mínimo.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html>
- **Informe de credenciales** (credential report). *Concepto.* Informe de IAM que lista los usuarios de la cuenta y el estado de sus contraseñas, claves de acceso y dispositivos MFA.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html>
- **Infraestructura como código** (IaC, infrastructure as code). *Técnica.* Describir la infraestructura en ficheros de texto (plantillas) que una herramienta usa para crearla y configurarla de forma repetible y versionada.
  - Referencia: <https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html>
- **Amazon Inspector** (Inspector). *Servicio.* Gestión de vulnerabilidades - descubre instancias EC2, imágenes de contenedor de Amazon ECR y funciones Lambda y las analiza continuamente en busca de vulnerabilidades de software y de exposición de red no deseada.
  - Usar cuando: Quieres saber qué cargas tienen vulnerabilidades conocidas (CVE) sin parchear.
  - No usar cuando: Buscas actividad maliciosa en la cuenta; usa Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html>

## K

- **AWS KMS** (AWS Key Management Service, KMS). *Servicio.* Servicio gestionado para crear y controlar las claves de cifrado y de firma, protegidas por módulos de seguridad de hardware validados FIPS 140-3 nivel 3.
  - Usar cuando: Quieres cifrar datos en reposo con claves que controlas, integradas con los servicios de AWS.
  - No usar cuando: Una norma exige un HSM de un solo inquilino bajo tu control total; usa AWS CloudHSM.
  - Referencia: <https://docs.aws.amazon.com/kms/latest/developerguide/overview.html>

## L

- **AWS Lambda** (Lambda). *Servicio.* Servicio de cómputo sin servidor que ejecuta código en respuesta a eventos. Con los entornos de ejecución gestionados, Lambda aplica las actualizaciones de seguridad; el cliente responde de su código, sus datos y sus permisos.
  - Usar cuando: Quieres ejecutar código por eventos sin gestionar servidores y pagar por ejecución.
  - No usar cuando: Necesitas controlar el sistema operativo o un servidor siempre encendido; usa Amazon EC2.
  - Referencia: <https://docs.aws.amazon.com/lambda/latest/dg/welcome.html>
- **Licencia incluida** (license included). *Concepto.* Modelo en el que el precio del recurso (por ejemplo, una instancia de Amazon EC2 o Amazon RDS con Windows Server o SQL Server) incluye la licencia.
  - Usar cuando: No hay licencias propias o se prefiere pagar por uso sin gestionarlas.
  - No usar cuando: Ya hay licencias que se pueden reutilizar; entonces, BYOL.
  - Referencia: <https://aws.amazon.com/windows/faq/>
- **AWS License Manager**. *Servicio.* Servicio para gestionar las licencias de software y sus reglas en AWS y en local.
  - Usar cuando: Hay que controlar el uso de licencias, también con BYOL.
  - No usar cuando: Hay que comprar software en AWS; para eso, AWS Marketplace.
  - Referencia: <https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html>

## M

- **Amazon Macie** (Macie). *Servicio.* Servicio de seguridad de datos que descubre datos sensibles (por ejemplo, datos personales en Amazon S3) con aprendizaje automático y patrones, y muestra sus riesgos.
  - Usar cuando: Necesitas localizar datos personales o sensibles guardados en S3.
  - No usar cuando: Buscas amenazas activas en la cuenta; usa Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html>
- **AWS Marketplace** (Marketplace). *Servicio.* Catálogo digital seleccionado para encontrar, comprar, desplegar y gestionar software, datos y servicios de terceros, incluidos productos de seguridad. Los cargos pasan a la factura de AWS.
  - Usar cuando: Quieres usar en AWS un producto de un proveedor externo.
  - No usar cuando: Te basta un servicio de AWS; actívalo directamente en la consola.
  - Referencia: <https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html>
- **MFA** (autenticación multifactor, multi-factor authentication). *Concepto.* Segundo factor además de la contraseña. AWS admite llaves de acceso y de seguridad (FIDO), aplicaciones de autenticación virtuales y tokens TOTP de hardware, y la exige para el usuario raíz.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html>
- **Migration Evaluator**. *Servicio.* Servicio sin coste que prepara el caso de negocio de una migración, comparando el coste total del entorno local con el coste previsto en AWS a 1 y 3 años.
  - Usar cuando: Hay que justificar económicamente la migración.
  - No usar cuando: Hay que mover los servidores; entonces, AWS Application Migration Service.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html>
- **AWS Migration Hub**. *Servicio.* Servicio para seguir de forma centralizada el avance de una migración. Cerrado a clientes nuevos desde el 7-11-2025; AWS remite a AWS Transform.
  - Usar cuando: Ya lo usabas para seguir una migración.
  - No usar cuando: Eres cliente nuevo; AWS remite a AWS Transform.
  - Referencia: <https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html>
- **Modelo de responsabilidad compartida** (shared responsibility model, responsabilidad compartida). *Concepto.* Reparto de la seguridad y el cumplimiento entre AWS, que protege la infraestructura (seguridad de la nube), y el cliente, que protege lo que pone y configura en ella (seguridad en la nube). Lo que asume cada uno depende del servicio.
  - Referencia: <https://aws.amazon.com/compliance/shared-responsibility-model/>

## O

- **Optimización de costes** (cost optimization). *Concepto.* Pilar del Well-Architected sobre ofrecer valor de negocio al menor precio.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

## P

- **Política administrada** (políticas administradas, managed policy, política administrada por AWS, política administrada por el cliente, política en línea, inline policy). *Concepto.* Política de IAM independiente que se puede asignar a muchas identidades. Las administradas por AWS no se modifican; las administradas por el cliente (personalizadas) sí. Las políticas en línea pertenecen a una sola identidad.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html>
- **Política de contraseñas** (password policy). *Concepto.* Reglas de complejidad y de rotación para las contraseñas de los usuarios de IAM de una cuenta. Sin política propia se aplica la de AWS por defecto.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html>
- **Privilegio mínimo** (least privilege, principio de privilegio mínimo). *Concepto.* Dar solo los permisos necesarios para una tarea. AWS recomienda empezar con políticas administradas por AWS y avanzar hacia políticas propias más restrictivas.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>
- **Programas de cumplimiento de AWS** (AWS compliance, AWS Compliance Programs). *Concepto.* Certificaciones, atestaciones, leyes, regulaciones y marcos que AWS cumple, por país y por sector. Cada programa tiene su lista de servicios en el ámbito.
  - Referencia: <https://aws.amazon.com/compliance/programs/>

## R

- **Amazon RDS** (Amazon Relational Database Service, RDS). *Servicio.* Base de datos relacional gestionada. AWS se encarga de las copias de seguridad, los parches del software, la detección de fallos y la recuperación; el cliente, de los datos, los accesos y la configuración.
  - Usar cuando: Necesitas una base de datos relacional sin administrar el servidor ni el motor.
  - No usar cuando: Necesitas acceso al sistema operativo del servidor de base de datos; instala el motor en Amazon EC2.
  - Referencia: <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html>
- **Recursos de información de seguridad de AWS** (AWS Knowledge Center, Knowledge Center, AWS Security Center, AWS Security Blog). *Concepto.* AWS Knowledge Center (ahora en AWS re:Post) con respuestas a preguntas frecuentes, la página de seguridad de AWS (Security Center) con los boletines, y el AWS Security Blog con novedades y buenas prácticas.
  - Referencia: <https://aws.amazon.com/security/>
- **Refactor** (re-architect). *Técnica.* Estrategia de migración que cambia la arquitectura de la aplicación para aprovechar las capacidades nativas de la nube. Es la más compleja.
  - Usar cuando: El negocio necesita escalar, publicar más rápido o reducir costes con una arquitectura nueva.
  - No usar cuando: Hay que migrar rápido y con poco riesgo; entonces, rehost o replatform y modernizar después.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Región de AWS** (Regiones de AWS, AWS Region). *Concepto.* Ubicación física del mundo donde AWS tiene varias zonas de disponibilidad (al menos tres). Se elige según la latencia para los usuarios, la residencia de los datos, los servicios disponibles y el precio.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
- **Rehost** (lift and shift). *Técnica.* Estrategia de migración que mueve la aplicación a AWS sin cambiarla.
  - Usar cuando: Hay que migrar muchos servidores rápido y con poco riesgo.
  - No usar cuando: Se quiere aprovechar ya un servicio gestionado; entonces, replatform.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Relocate**. *Técnica.* Estrategia de migración que traslada servidores de una plataforma local a su versión en la nube, o recursos a otra VPC, Región o cuenta, sin comprar hardware, reescribir ni cambiar la operación.
  - Usar cuando: Se quiere la vía más rápida sin tocar la arquitectura.
  - No usar cuando: Se quiere optimizar la aplicación al moverla; entonces, replatform.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Replatform** (lift, tinker, and shift). *Técnica.* Estrategia de migración que mueve la aplicación con alguna optimización, por ejemplo pasar la base de datos a Amazon RDS.
  - Usar cuando: Se quiere ganar algo de la nube sin rediseñar la aplicación.
  - No usar cuando: Hay que cambiar la arquitectura para escalar; entonces, refactor.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Repurchase** (drop and shop). *Técnica.* Estrategia de migración que sustituye la aplicación por otra versión u otro producto, a menudo SaaS.
  - Usar cuando: Un producto SaaS cubre la necesidad y reduce mantenimiento y licencias.
  - No usar cuando: La aplicación es diferencial y no tiene equivalente; entonces, replatform o refactor.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Retain**. *Técnica.* Estrategia de migración que deja la aplicación en su entorno de origen, de momento, por cumplimiento, riesgo, dependencias o falta de valor al migrarla.
  - Usar cuando: La aplicación no puede o no debe moverse todavía.
  - No usar cuando: La aplicación ya no aporta valor; entonces, retire.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Retire**. *Técnica.* Estrategia de migración que da de baja o archiva una aplicación que ya no aporta valor.
  - Usar cuando: La aplicación no se usa o no aporta valor.
  - No usar cuando: Todavía se necesita pero no puede moverse; entonces, retain.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Rol de IAM** (roles de IAM, IAM role, rol entre cuentas, roles de IAM entre cuentas, cross-account role). *Concepto.* Identidad con permisos que se asume y entrega credenciales temporales. Un rol entre cuentas permite a una identidad de otra cuenta acceder sin crear usuarios duplicados.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html>

## S

- **AWS Schema Conversion Tool** (AWS SCT). *Servicio.* Herramienta que convierte el esquema de una base de datos de un motor a otro, por ejemplo de Oracle a PostgreSQL en Amazon RDS o Aurora.
  - Usar cuando: La migración cambia de motor de base de datos.
  - No usar cuando: Hay que mover y replicar los datos; eso lo hace AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html>
- **AWS Secrets Manager** (Secrets Manager). *Servicio.* Gestiona, recupera y rota credenciales de bases de datos, claves de API, tokens OAuth y otros secretos durante su ciclo de vida.
  - Usar cuando: Necesitas guardar secretos fuera del código y rotarlos automáticamente.
  - No usar cuando: Solo guardas parámetros de configuración sin rotación; usa Parameter Store de AWS Systems Manager.
  - Referencia: <https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html>
- **AWS Security Hub** (Security Hub, AWS Security Hub CSPM, Security Hub CSPM). *Servicio.* Solución unificada que correlaciona y prioriza los hallazgos de varios servicios (Inspector, Macie, GuardDuty y Security Hub CSPM). Security Hub CSPM es la parte que evalúa el entorno contra estándares como AWS Foundational Security Best Practices, CIS, PCI DSS o NIST.
  - Usar cuando: Quieres una vista central de la postura de seguridad de varias cuentas y servicios.
  - No usar cuando: Solo necesitas detectar amenazas en una cuenta; basta Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub-v2.html>
- **Seguridad de la nube** (security of the cloud). *Concepto.* Parte del modelo compartido que corresponde a AWS - proteger el hardware, el software, la red y las instalaciones que ejecutan todos sus servicios.
  - Referencia: <https://aws.amazon.com/compliance/shared-responsibility-model/>
- **Seguridad en la nube** (security in the cloud). *Concepto.* Parte del modelo compartido que corresponde al cliente - sus datos, identidades, permisos y configuración y, en servicios como Amazon EC2, el sistema operativo invitado y sus parches.
  - Referencia: <https://aws.amazon.com/compliance/shared-responsibility-model/>
- **AWS Shield** (Shield, Shield Standard, Shield Advanced, AWS Shield Advanced). *Servicio.* Protección frente a ataques DDoS. Shield Standard protege a todos los clientes, automáticamente y sin coste adicional, frente a los ataques más comunes de red y transporte; Shield Advanced añade detección, mitigación y respuesta.
  - Usar cuando: Una aplicación expuesta a internet debe resistir ataques de denegación de servicio.
  - No usar cuando: Quieres filtrar peticiones HTTP concretas, como inyección SQL; usa AWS WAF.
  - Referencia: <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html>
- **Sostenibilidad** (sustainability). *Concepto.* Pilar del Well-Architected sobre reducir el consumo de energía y aumentar la eficiencia, aprovechando al máximo lo aprovisionado y minimizando los recursos totales.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Systems Manager Parameter Store** (Parameter Store, AWS Systems Manager, Systems Manager). *Servicio.* Almacén centralizado de AWS Systems Manager para datos de configuración con nombre (textos, identificadores, claves de licencia), que se pueden guardar cifrados.
  - Usar cuando: Quieres centralizar la configuración de tus aplicaciones.
  - No usar cuando: Necesitas rotar credenciales automáticamente; usa AWS Secrets Manager.
  - Referencia: <https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html>

## T

- **Trae tu propia licencia** (BYOL, Bring Your Own License). *Concepto.* Modelo que reutiliza en la nube licencias que ya se tienen, si sus condiciones lo permiten.
  - Usar cuando: Hay licencias compradas que se pueden aprovechar.
  - No usar cuando: No hay licencias o sus condiciones no lo permiten; entonces, licencia incluida.
  - Referencia: <https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html>
- **AWS Transform**. *Servicio.* Servicio que acelera la migración y la modernización de infraestructura, aplicaciones y código con IA agéntica. AWS lo indica como alternativa a Migration Hub y Application Discovery Service.
  - Usar cuando: Eres cliente nuevo y planificas una migración o modernización.
  - No usar cuando: Solo necesitas replicar una base de datos; entonces, AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/transform/latest/userguide/what-is-service.html>
- **AWS Transform MGN** (AWS Application Migration Service, Application Migration Service). *Servicio.* Servicio que automatiza la migración lift and shift (rehost) de servidores físicos, virtuales o de otra nube a AWS, con cortes de minutos. Se llamaba AWS Application Migration Service hasta junio de 2026.
  - Usar cuando: Hay que mover servidores tal cual a Amazon EC2.
  - No usar cuando: Lo que se migra es una base de datos con replicación; entonces, AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html>
- **AWS Trusted Advisor** (Trusted Advisor). *Servicio.* Inspecciona el entorno y recomienda mejoras en seis categorías - optimización de costes, rendimiento, seguridad, tolerancia a fallos, límites de servicio y excelencia operativa. El alcance depende del plan de soporte.
  - Usar cuando: Quieres una revisión de buenas prácticas de toda la cuenta.
  - No usar cuando: Quieres buscar vulnerabilidades en el software de tus cargas; usa Amazon Inspector.
  - Referencia: <https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html>

## U

- **Ubicación de borde** (ubicaciones de borde, edge location, edge locations). *Concepto.* Punto de presencia cercano a los usuarios que usan servicios como Amazon CloudFront para entregar contenido con poca latencia.
  - Referencia: <https://aws.amazon.com/about-aws/global-infrastructure/>
- **Usuario de IAM** (usuarios de IAM, IAM user). *Concepto.* Identidad de una cuenta con credenciales de larga duración. AWS recomienda limitarlos a casos concretos y usar la federación para las personas.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>
- **Usuario raíz** (root user, usuario raíz de la cuenta). *Concepto.* Identidad que se crea con la cuenta y tiene acceso completo. Se protege con MFA, sin claves de acceso, y se usa solo para sus tareas exclusivas, como cerrar la cuenta o restaurar los permisos de IAM.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html>

## W

- **AWS WAF** (WAF, web application firewall). *Servicio.* Cortafuegos de aplicaciones web - vigila las peticiones HTTP(S) a los recursos protegidos y las deja pasar o las bloquea según reglas, como patrones de inyección SQL o direcciones IP.
  - Usar cuando: Quieres bloquear peticiones web maliciosas o de origen no deseado.
  - No usar cuando: Quieres aplicar las mismas reglas en muchas cuentas a la vez; usa AWS Firewall Manager.
  - Referencia: <https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html>
- **AWS Well-Architected Framework** (Well-Architected Framework, Well-Architected). *Concepto.* Conjunto de buenas prácticas y preguntas de AWS para evaluar arquitecturas. Tiene seis pilares - excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Well-Architected Tool**. *Servicio.* Herramienta gratuita de la consola que revisa una carga de trabajo contra las buenas prácticas del Well-Architected Framework con preguntas por pilar.
  - Usar cuando: Quieres evaluar una carga de trabajo y encontrar sus riesgos de arquitectura.
  - No usar cuando: Buscas recomendaciones automáticas de tamaño de instancias; para eso, AWS Compute Optimizer.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/userguide/waf.html>

## Z

- **Zona de disponibilidad** (zonas de disponibilidad, Availability Zone, Availability Zones). *Concepto.* Uno o más centros de datos separados, cada uno con alimentación, red y conectividad redundantes, en instalaciones distintas. Repartir una aplicación entre varias zonas aumenta su disponibilidad.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
