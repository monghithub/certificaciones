# Glosario: AWS Certified Cloud Practitioner (CLF-C02)

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 198 términos.

## A

- **Agilidad** (agility). *Concepto.* Rapidez para probar, lanzar y cambiar, porque los recursos están disponibles en minutos y se borran cuando ya no hacen falta.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Ajuste del tamaño** (rightsizing). *Técnica.* Adaptar el tipo y el tamaño de los recursos a lo que la carga de trabajo necesita de verdad, mirando la media y los picos de uso.
  - Referencia: <https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html>
- **Almacén de instancia** (instance store). *Concepto.* Almacenamiento de bloques temporal en discos conectados físicamente al anfitrión; para búferes, cachés y datos de trabajo.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html>
- **Alta disponibilidad** (high availability). *Concepto.* Capacidad de un sistema de seguir dando servicio aunque falle una parte. En AWS se consigue repartiendo la aplicación entre varias zonas de disponibilidad.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
- **AWS Amplify** (Amplify). *Servicio.* Reúne alojamiento, base de datos e inicio de sesión para desplegar aplicaciones web y móviles desde la terminal o Git, con vistas previas.
  - Usar cuando: Quieres publicar una web o una app móvil con el mínimo esfuerzo.
  - No usar cuando: Solo necesitas una API; usa Amazon API Gateway.
  - Referencia: <https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html>
- **Amazon API Gateway** (API Gateway). *Servicio.* Servicio para crear, publicar, mantener, supervisar y proteger APIs REST, HTTP y WebSocket a cualquier escala.
  - Usar cuando: Quieres exponer una API para tus aplicaciones.
  - No usar cuando: Quieres desplegar una web completa con alojamiento e inicio de sesión; usa AWS Amplify.
  - Referencia: <https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html>
- **AWS Application Discovery Service**. *Servicio.* Servicio para descubrir los servidores locales, su uso y sus dependencias antes de migrar. Cerrado a clientes nuevos; AWS remite a AWS Transform.
  - Usar cuando: Ya lo usabas para inventariar el entorno local.
  - No usar cuando: Eres cliente nuevo; AWS remite a AWS Transform.
  - Referencia: <https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html>
- **Arquitectos de soluciones de AWS** (arquitecto de soluciones, solutions architects, solutions architect). *Concepto.* Expertos de AWS que asesoran sobre cómo diseñar soluciones en AWS.
  - Referencia: <https://aws.amazon.com/contact-us/>
- **AWS Artifact**. *Servicio.* Portal gratuito para descargar los informes de seguridad y cumplimiento de AWS (ISO, PCI, SOC) y para revisar, aceptar y seguir los acuerdos con AWS.
  - Usar cuando: Un auditor pide pruebas de los controles de la infraestructura de AWS.
  - No usar cuando: Quieres evaluar el cumplimiento de tus propios recursos; usa los paquetes de conformidad de AWS Config.
  - Referencia: <https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html>
- **Amazon Athena** (Athena). *Servicio.* Consultas SQL interactivas directamente sobre datos en Amazon S3, sin servidor.
  - Usar cuando: Quieres consultar ficheros en S3 con SQL sin cargarlos.
  - No usar cuando: Necesitas un almacén de datos con cargas frecuentes; usa Amazon Redshift.
  - Referencia: <https://docs.aws.amazon.com/athena/latest/ug/what-is.html>
- **AWS Audit Manager** (Audit Manager). *Servicio.* Servicio para evaluar y documentar el cumplimiento de tus recursos frente a marcos como SOC 2, PCI DSS o HIPAA. Está en modo de mantenimiento y no admite cuentas nuevas desde el 30 de abril de 2026.
  - Usar cuando: Ya lo usas en una cuenta existente.
  - No usar cuando: Empiezas un proyecto nuevo; AWS remite a los paquetes de conformidad de AWS Config.
  - Referencia: <https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html>
- **Amazon Aurora** (Aurora). *Servicio.* Motor de base de datos relacional totalmente gestionado, compatible con MySQL y PostgreSQL, que se gestiona desde Amazon RDS.
  - Usar cuando: Quieres una relacional gestionada compatible con MySQL o PostgreSQL y de alto rendimiento.
  - No usar cuando: Necesitas Oracle, SQL Server o Db2; usa Amazon RDS con ese motor.
  - Referencia: <https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html>
- **AWS Auto Scaling** (Amazon EC2 Auto Scaling, Auto Scaling, grupo de Auto Scaling, grupos de Auto Scaling). *Servicio.* Servicio que ajusta automáticamente la capacidad de los recursos según la demanda; aporta elasticidad.
  - Usar cuando: La demanda varía y quieres pagar solo la capacidad necesaria.
  - No usar cuando: Quieres repartir el tráfico entre instancias; para eso, Elastic Load Balancing.
  - Referencia: <https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html>

## B

- **AWS Backup** (Backup). *Servicio.* Centraliza y automatiza la protección de datos de los servicios de AWS, en la nube y en las instalaciones, con planes de copia.
  - Usar cuando: Quieres copias programadas y centralizadas de muchos recursos.
  - No usar cuando: Necesitas recuperar servidores enteros tras un desastre; usa AWS Elastic Disaster Recovery.
  - Referencia: <https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html>
- **AWS Batch** (Batch). *Servicio.* Ejecuta cargas de cómputo por lotes sin configurar ni gestionar la infraestructura.
  - Usar cuando: Tienes muchos trabajos por lotes, científicos o de ingeniería.
  - No usar cuando: Son tareas cortas que reaccionan a eventos; usa AWS Lambda.
  - Referencia: <https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html>
- **AWS Budgets** (Budgets, presupuesto de AWS Budgets). *Servicio.* Presupuestos de coste, uso, utilización y cobertura de reservas y Savings Plans, con avisos por correo o Amazon SNS y acciones opcionales.
  - Usar cuando: Quieres un aviso, o una acción, si el gasto supera un umbral.
  - No usar cuando: Quieres analizar a fondo el gasto pasado; usa AWS Cost Explorer.
  - Referencia: <https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html>

## C

- **AWS Certificate Manager** (ACM). *Servicio.* Crea, guarda y renueva certificados SSL/TLS públicos y privados para proteger sitios web y aplicaciones.
  - Usar cuando: Quieres servir una web o una API por HTTPS sin gestionar a mano la renovación de certificados.
  - No usar cuando: Quieres guardar claves de cifrado de datos; usa AWS KMS.
  - Referencia: <https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html>
- **Cifrado en reposo** (encryption at rest). *Concepto.* Cifrado de los datos guardados en disco. Por ejemplo, Amazon S3 cifra los objetos nuevos con SSE-S3 desde el 5 de enero de 2023, sin coste adicional.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html>
- **Cifrado en tránsito** (encryption in transit). *Concepto.* Cifrado de los datos mientras viajan por la red, normalmente con SSL/TLS (HTTPS).
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html>
- **Clases de almacenamiento de S3** (clase de almacenamiento, S3 Standard, S3 Standard-IA, S3 One Zone-IA, S3 Intelligent-Tiering, S3 Express One Zone). *Concepto.* Opciones de S3 según el acceso - Standard, Intelligent-Tiering, Express One Zone, Standard-IA, One Zone-IA y las clases Glacier (Instant Retrieval, Flexible Retrieval y Deep Archive), con distinta disponibilidad, zonas y duración mínima.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html>
- **Clave de acceso** (claves de acceso, access key, access keys). *Concepto.* Credencial de larga duración (identificador y clave secreta) de un usuario de IAM o del usuario raíz para firmar peticiones a la CLI o a la API. AWS recomienda usar credenciales temporales con roles en su lugar.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html>
- **AWS CLI** (AWS Command Line Interface). *Servicio.* Herramienta de código abierto para usar los servicios de AWS con comandos desde la terminal, con funciones equivalentes a la consola.
  - Usar cuando: Quieres automatizar tareas con scripts.
  - No usar cuando: Una aplicación debe llamar a AWS desde su código; usa los SDK.
  - Referencia: <https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html>
- **AWS Client VPN** (Client VPN). *Servicio.* Servicio de VPN gestionado para que las personas accedan a AWS y a la red local desde cualquier lugar con un cliente OpenVPN.
  - Usar cuando: Los empleados teletrabajan y necesitan acceso a la red.
  - No usar cuando: Quieres conectar una oficina entera; usa AWS Site-to-Site VPN.
  - Referencia: <https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html>
- **AWS Cloud Adoption Framework** (AWS CAF, CAF). *Concepto.* Marco de AWS para transformarse digitalmente con la nube. Busca menos riesgo, mejor desempeño ESG, más ingresos y más eficiencia; tiene seis perspectivas (negocio, personas, gobierno, plataforma, seguridad y operaciones) y cuatro fases (Envision, Align, Launch y Scale).
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html>
- **AWS Cloud9** (Cloud9). *Servicio.* IDE en la nube. No admite clientes nuevos; AWS remite a CloudShell y a los kits de herramientas para IDE.
  - Usar cuando: Ya lo usas en una cuenta existente.
  - No usar cuando: Empiezas ahora; usa AWS CloudShell o un IDE con los kits de herramientas de AWS.
  - Referencia: <https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html>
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
- **AWS CloudShell** (CloudShell). *Servicio.* Terminal en el navegador con las credenciales de la consola ya cargadas, sin coste adicional.
  - Usar cuando: Quieres usar la CLI sin instalar nada ni crear claves de acceso.
  - No usar cuando: Necesitas un entorno de desarrollo completo; usa un IDE con los kits de herramientas de AWS.
  - Referencia: <https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html>
- **AWS CloudTrail** (CloudTrail). *Servicio.* Registra como eventos las acciones de usuarios, roles y servicios hechas desde la consola, la CLI, los SDK y las API. El historial de eventos guarda sin coste 90 días de eventos de administración por Región.
  - Usar cuando: Necesitas auditar quién hizo qué y cuándo en la cuenta.
  - No usar cuando: Quieres métricas de rendimiento o alarmas; usa Amazon CloudWatch.
  - Referencia: <https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html>
- **Amazon CloudWatch** (CloudWatch). *Servicio.* Supervisa en tiempo real los recursos y las aplicaciones de AWS con métricas, registros y alarmas.
  - Usar cuando: Quieres vigilar el rendimiento y el estado y recibir alarmas.
  - No usar cuando: Quieres saber quién hizo una llamada a la API; usa AWS CloudTrail.
  - Referencia: <https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html>
- **AWS CodeBuild** (CodeBuild). *Servicio.* Servicio de compilación gestionado - compila, ejecuta pruebas y genera artefactos sin servidores de compilación propios.
  - Usar cuando: Quieres compilar y probar tu código en la nube.
  - No usar cuando: Quieres orquestar todo el flujo de publicación; usa AWS CodePipeline.
  - Referencia: <https://docs.aws.amazon.com/codebuild/latest/userguide/welcome.html>
- **AWS CodePipeline** (CodePipeline). *Servicio.* Servicio de entrega continua para modelar y automatizar los pasos de publicación del software.
  - Usar cuando: Quieres automatizar la publicación de cada cambio.
  - No usar cuando: Solo necesitas compilar; usa AWS CodeBuild.
  - Referencia: <https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html>
- **Amazon Cognito** (Cognito). *Servicio.* Plataforma de identidad para aplicaciones web y móviles - directorio de usuarios, servidor de autenticación y servicio de autorización para los usuarios finales de tus aplicaciones.
  - Usar cuando: Los clientes de tu aplicación deben registrarse e iniciar sesión.
  - No usar cuando: Quieres dar a tu plantilla acceso a las cuentas de AWS; usa IAM Identity Center.
  - Referencia: <https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html>
- **Amazon Comprehend** (Comprehend). *Servicio.* Procesamiento del lenguaje natural - entidades, frases clave, idioma y sentimiento.
  - Usar cuando: Quieres extraer información de textos.
  - No usar cuando: Quieres traducir; usa Amazon Translate.
  - Referencia: <https://docs.aws.amazon.com/comprehend/latest/dg/what-is.html>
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
- **Configuración de ciclo de vida de S3** (ciclo de vida, política de ciclo de vida, políticas de ciclo de vida, lifecycle policy). *Concepto.* Reglas que mueven objetos a otras clases (transiciones) o los borran (expiraciones) pasado un tiempo.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html>
- **Amazon Connect** (Connect, Amazon Connect Customer). *Servicio.* Centro de contacto en la nube. El producto de centro de contacto se llama hoy Amazon Connect Customer.
  - Usar cuando: Quieres un centro de atención telefónica y multicanal.
  - No usar cuando: Quieres enviar correos; usa Amazon SES.
  - Referencia: <https://docs.aws.amazon.com/connect/latest/adminguide/what-is-amazon-connect.html>
- **Control compartido** (controles compartidos, shared controls). *Concepto.* Control que aplican AWS y el cliente, cada uno en su capa - por ejemplo, la gestión de parches, la gestión de la configuración y la formación. Se distingue de los controles heredados (físicos) y de los específicos del cliente.
  - Referencia: <https://aws.amazon.com/compliance/shared-responsibility-model/>
- **AWS Cost and Usage Reports** (Cost and Usage Report, CUR). *Servicio.* El conjunto de datos de coste y uso más completo, entregado en un bucket de S3 por hora, día o mes y desglosado por producto, recurso o etiqueta.
  - Usar cuando: Necesitas el detalle completo de la factura para analizarlo con Athena o Redshift.
  - No usar cuando: Solo quieres ver el gasto en gráficos; usa AWS Cost Explorer.
  - Referencia: <https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html>
- **AWS Cost Explorer** (Cost Explorer). *Servicio.* Herramienta para ver y analizar el coste y el uso, con 13 meses de histórico, previsión y recomendaciones de Savings Plans.
  - Usar cuando: Quieres entender en qué se va el gasto.
  - No usar cuando: Quieres estimar algo que aún no existe; usa AWS Pricing Calculator.
  - Referencia: <https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html>
- **Coste total de propiedad** (TCO). *Métrica.* Todo lo que cuesta un entorno - servidores y almacenamiento, software y licencias, soporte, instalaciones, energía, espacio y personal - y no solo el precio del hardware.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html>

## D

- **AWS Data Exports** (Data Exports, CUR 2.0). *Servicio.* Crea exportaciones de datos de facturación y gestión de costes, incluido el formato CUR 2.0.
  - Usar cuando: Quieres exportar datos de coste con las columnas que elijas.
  - No usar cuando: Solo quieres ver el gasto; usa AWS Cost Explorer.
  - Referencia: <https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html>
- **AWS Database Migration Service** (AWS DMS). *Servicio.* Servicio que migra bases de datos relacionales, almacenes de datos, NoSQL y otros, de una vez o replicando los cambios en curso para mantener origen y destino sincronizados.
  - Usar cuando: Hay que migrar una base de datos con el mínimo corte.
  - No usar cuando: Hay que convertir el esquema a otro motor; eso lo hace AWS Schema Conversion Tool.
  - Referencia: <https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html>
- **Amazon Detective** (Detective). *Servicio.* Ayuda a investigar la causa raíz de hallazgos de seguridad o actividad sospechosa, con visualizaciones creadas a partir de los registros de los recursos.
  - Usar cuando: Ya tienes un hallazgo y quieres investigar su origen.
  - No usar cuando: Quieres detectar las amenazas; usa Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html>
- **AWS Direct Connect** (Direct Connect). *Servicio.* Enlace dedicado por fibra entre la red del cliente y una ubicación de Direct Connect, sin pasar por internet.
  - Usar cuando: Necesitas rendimiento constante o mover grandes volúmenes de datos.
  - No usar cuando: Necesitas algo rápido de montar y barato; usa AWS Site-to-Site VPN.
  - Referencia: <https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html>
- **AWS Directory Service** (Directory Service). *Servicio.* Ofrece Microsoft Active Directory en AWS o conectado a uno local, para usarlo con otros servicios de AWS.
  - Usar cuando: Tus aplicaciones necesitan Active Directory.
  - No usar cuando: Solo quieres un inicio de sesión único para la plantilla en AWS; usa IAM Identity Center.
  - Referencia: <https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html>
- **Amazon DocumentDB** (DocumentDB). *Servicio.* Base de datos de documentos gestionada y compatible con MongoDB.
  - Usar cuando: Tu aplicación usa MongoDB y quieres una base de datos gestionada.
  - No usar cuando: Necesitas clave-valor sin servidor a gran escala; usa Amazon DynamoDB.
  - Referencia: <https://docs.aws.amazon.com/documentdb/latest/devguide/what-is.html>
- **Amazon DynamoDB** (DynamoDB). *Servicio.* Base de datos NoSQL sin servidor, totalmente gestionada y distribuida, con rendimiento de milisegundos de un dígito a cualquier escala.
  - Usar cuando: Necesitas lecturas y escrituras rápidas a gran escala sin gestionar servidores.
  - No usar cuando: Necesitas SQL con uniones complejas; usa una relacional como Amazon Aurora.
  - Referencia: <https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html>

## E

- **Amazon EBS** (Amazon Elastic Block Store, EBS, volumen EBS). *Servicio.* Almacenamiento de bloques escalable para instancias EC2; los volúmenes persisten y admiten instantáneas.
  - Usar cuando: Necesitas el disco de un sistema operativo o de una base de datos en EC2.
  - No usar cuando: Necesitas compartir ficheros entre muchas instancias; usa Amazon EFS.
  - Referencia: <https://docs.aws.amazon.com/ebs/latest/userguide/what-is-ebs.html>
- **Amazon EC2** (Amazon Elastic Compute Cloud, EC2). *Servicio.* Servidores virtuales (instancias) en la nube. Es infraestructura como servicio - el cliente gestiona el sistema operativo invitado, sus parches, el software instalado y los grupos de seguridad.
  - Usar cuando: Necesitas control total del sistema operativo y del software del servidor.
  - No usar cuando: Solo quieres ejecutar código por eventos sin gestionar servidores; usa AWS Lambda.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html>
- **Economías de escala** (economies of scale). *Concepto.* Ventaja de coste que obtiene AWS por operar infraestructura para muchísimos clientes; permite a cada cliente un coste variable más bajo del que obtendría por su cuenta.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Amazon ECR** (Amazon Elastic Container Registry, ECR). *Servicio.* Registro gestionado de imágenes de contenedor, con repositorios privados y permisos de IAM.
  - Usar cuando: Necesitas guardar y versionar imágenes de contenedor.
  - No usar cuando: Quieres ejecutar los contenedores; usa Amazon ECS o Amazon EKS.
  - Referencia: <https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html>
- **Amazon ECS** (Amazon Elastic Container Service, ECS). *Servicio.* Servicio de orquestación de contenedores totalmente gestionado de AWS.
  - Usar cuando: Quieres ejecutar contenedores de forma sencilla e integrada con AWS.
  - No usar cuando: El equipo ya usa Kubernetes; usa Amazon EKS.
  - Referencia: <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html>
- **Eficiencia del rendimiento** (performance efficiency). *Concepto.* Pilar del Well-Architected sobre usar los recursos con eficiencia para cumplir los requisitos y mantenerla cuando cambian la demanda y la tecnología.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **Amazon EFS** (Amazon Elastic File System, EFS). *Servicio.* Sistema de archivos compartido, sin servidor y elástico, que crece y decrece solo.
  - Usar cuando: Varias instancias Linux deben compartir ficheros.
  - No usar cuando: Necesitas carpetas compartidas de Windows; usa Amazon FSx for Windows File Server.
  - Referencia: <https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html>
- **Amazon EKS** (Amazon Elastic Kubernetes Service, EKS). *Servicio.* Servicio de Kubernetes gestionado.
  - Usar cuando: Tu equipo usa Kubernetes o quieres portabilidad con otros entornos Kubernetes.
  - No usar cuando: No necesitas Kubernetes; Amazon ECS es más sencillo.
  - Referencia: <https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html>
- **AWS Elastic Beanstalk** (Elastic Beanstalk). *Servicio.* Despliega aplicaciones web - el cliente sube el código y Beanstalk aprovisiona las instancias o clústeres, el balanceo, la supervisión y el escalado.
  - Usar cuando: Quieres desplegar una web sin configurar cada pieza.
  - No usar cuando: Necesitas controlar cada servidor; usa Amazon EC2.
  - Referencia: <https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html>
- **AWS Elastic Disaster Recovery** (Elastic Disaster Recovery). *Servicio.* Replica servidores locales o en la nube y los recupera rápido, con almacenamiento barato, cómputo mínimo y recuperación a un punto en el tiempo.
  - Usar cuando: Quieres recuperarte de un desastre con poca pérdida de datos y poca parada.
  - No usar cuando: Solo necesitas copias programadas; usa AWS Backup.
  - Referencia: <https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html>
- **Elastic Load Balancing** (ELB, balanceador de carga, balanceadores de carga, load balancer, Application Load Balancer, Network Load Balancer, Gateway Load Balancer). *Servicio.* Distribuye el tráfico entrante entre destinos de una o varias zonas y solo lo envía a los sanos. Tipos - Application (capa 7), Network (capa 4) y Gateway Load Balancer.
  - Usar cuando: Quieres repartir el tráfico y aislar los destinos que fallan.
  - No usar cuando: Quieres cambiar el número de instancias; usa AWS Auto Scaling.
  - Referencia: <https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html>
- **Amazon ElastiCache** (ElastiCache). *Servicio.* Almacén de datos o caché distribuida en memoria, con los motores Valkey, Memcached y Redis OSS.
  - Usar cuando: Quieres respuestas muy rápidas y quitar lecturas repetidas a la base de datos.
  - No usar cuando: Es la única copia de datos que no puedes perder; guárdalos en una base de datos como Amazon RDS.
  - Referencia: <https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html>
- **Elasticidad** (elasticity). *Concepto.* Capacidad de aumentar y reducir los recursos automáticamente según la demanda, pagando solo por lo que se usa en cada momento.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Amazon EMR** (EMR). *Servicio.* Plataforma de clústeres gestionados para marcos de big data como Apache Hadoop y Apache Spark.
  - Usar cuando: Ejecutas trabajos de Hadoop o Spark.
  - No usar cuando: Quieres ETL sin gestionar clústeres; usa AWS Glue.
  - Referencia: <https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-what-is-emr.html>
- **Estrategias de migración (7 R)** (7 R). *Concepto.* Las siete formas de llevar una carga de trabajo a AWS - retire, retain, rehost, relocate, repurchase, replatform y refactor.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html>
- **Etiquetas de asignación de costes** (etiqueta de asignación de costes, cost allocation tags, etiquetas definidas por el usuario, etiquetas generadas por AWS). *Concepto.* Etiquetas (clave y valor) que, una vez activadas, agrupan el gasto en Cost Explorer y en los informes. Pueden ser generadas por AWS o definidas por el usuario.
  - Referencia: <https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html>
- **Amazon EventBridge** (EventBridge). *Servicio.* Servicio sin servidor que usa eventos para conectar componentes en arquitecturas dirigidas por eventos.
  - Usar cuando: Quieres reaccionar a eventos de AWS, de tus aplicaciones o de SaaS.
  - No usar cuando: Quieres coordinar pasos en orden; usa AWS Step Functions.
  - Referencia: <https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html>
- **Excelencia operativa** (operational excellence). *Concepto.* Pilar del Well-Architected sobre dar soporte al desarrollo, ejecutar las cargas de trabajo con eficacia, entender su operación y mejorar continuamente los procesos.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

## F

- **Facturación consolidada** (consolidated billing). *Concepto.* Función de AWS Organizations - la cuenta de administración paga los cargos de las cuentas miembro en una sola factura, con uso combinado para descuentos por volumen y sin coste adicional.
  - Referencia: <https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/consolidated-billing.html>
- **AWS Fargate** (Fargate). *Servicio.* Tecnología para ejecutar contenedores de ECS o EKS sin aprovisionar, configurar ni escalar clústeres de máquinas virtuales.
  - Usar cuando: Quieres contenedores sin gestionar instancias.
  - No usar cuando: Son funciones cortas por eventos; usa AWS Lambda.
  - Referencia: <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html>
- **Federación de identidades** (federación, identity federation, federated). *Concepto.* Acceso a AWS con identidades gestionadas fuera, en un proveedor de identidades compatible con SAML 2.0 u OIDC, mediante credenciales temporales. Es lo que AWS recomienda para las personas.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html>
- **Fiabilidad** (reliability). *Concepto.* Pilar del Well-Architected sobre que una carga de trabajo haga su función correcta y consistentemente cuando se espera, incluida la recuperación de fallos.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Firewall Manager** (Firewall Manager). *Servicio.* Administra de forma centralizada, en varias cuentas y recursos, protecciones como AWS WAF, Shield Advanced, grupos de seguridad y AWS Network Firewall.
  - Usar cuando: Una organización con muchas cuentas quiere reglas de cortafuegos comunes.
  - No usar cuando: Tienes una sola cuenta y pocas reglas; configura AWS WAF directamente.
  - Referencia: <https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html>
- **Amazon FSx** (FSx, FSx for Windows File Server, FSx for Lustre). *Servicio.* Sistemas de archivos gestionados, como FSx for Windows File Server y FSx for Lustre (alto rendimiento).
  - Usar cuando: Necesitas un sistema de archivos concreto, como Windows o Lustre.
  - No usar cuando: Solo necesitas ficheros compartidos en Linux; usa Amazon EFS.
  - Referencia: <https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html>

## G

- **Gasto de capital** (CapEx). *Concepto.* Inversión por adelantado en activos, como comprar servidores o construir un centro de datos. Es un coste fijo que se paga aunque no se use.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Gasto operativo** (OpEx). *Concepto.* Gasto que se paga a medida que se usa. En la nube los costes son variables - pagas solo lo que consumes.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **AWS Global Accelerator** (Global Accelerator). *Servicio.* Crea aceleradores con direcciones IP estáticas anunciadas desde la red de borde de AWS para mejorar la disponibilidad y el rendimiento de las aplicaciones.
  - Usar cuando: Usuarios de todo el mundo acceden a una aplicación TCP o UDP.
  - No usar cuando: Quieres cachear contenido web; usa Amazon CloudFront.
  - Referencia: <https://docs.aws.amazon.com/global-accelerator/latest/dg/what-is-global-accelerator.html>
- **AWS Glue** (Glue). *Servicio.* Servicio de integración de datos sin servidor para descubrir, preparar, mover e integrar datos de varias fuentes (ETL y catálogo).
  - Usar cuando: Necesitas preparar y transformar datos para analizarlos.
  - No usar cuando: Quieres consultar los datos; usa Amazon Athena.
  - Referencia: <https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html>
- **Grupo de seguridad** (grupos de seguridad, security group, security groups). *Concepto.* Cortafuegos virtual que proporciona AWS para controlar el tráfico de entrada y salida de una instancia. Su configuración es responsabilidad del cliente.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html>
- **Grupo de usuarios de IAM** (grupo de IAM, IAM user group). *Concepto.* Conjunto de usuarios de IAM que reciben los permisos de las políticas del grupo. Un usuario puede estar en varios grupos.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html>
- **Amazon GuardDuty** (GuardDuty). *Servicio.* Detección de amenazas - analiza continuamente registros y fuentes de datos con inteligencia de amenazas y aprendizaje automático para detectar, por ejemplo, credenciales comprometidas o exfiltración de datos.
  - Usar cuando: Quieres detectar actividad sospechosa o maliciosa en tus cuentas.
  - No usar cuando: Quieres buscar vulnerabilidades del software; usa Amazon Inspector.
  - Referencia: <https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html>

## H

- **AWS Health Dashboard** (AWS Health, Health Dashboard, AWS Health API). *Servicio.* Muestra los eventos de AWS que pueden afectar a tus recursos y servicios; es gratis para todos los clientes. La AWS Health API, para integrarlos con otros sistemas, requiere Business Support+, Enterprise Support o Unified Operations.
  - Usar cuando: Quieres saber si una incidencia o un mantenimiento de AWS te afecta.
  - No usar cuando: Quieres las métricas de tus propios recursos; usa Amazon CloudWatch.
  - Referencia: <https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html>
- **Hosts dedicados** (Dedicated Hosts, Dedicated Host, host dedicado). *Concepto.* Servidor físico de EC2 dedicado a ti, con control de la colocación de instancias y soporte para licencias por socket, núcleo o máquina virtual.
  - Usar cuando: Tienes licencias ligadas al hardware o necesitas controlar el servidor.
  - No usar cuando: Solo necesitas aislamiento físico; usa instancias dedicadas.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html>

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
- **Instancias bajo demanda** (On-Demand, On-Demand Instances, bajo demanda). *Concepto.* Instancias de EC2 que se pagan por segundo, sin compromiso.
  - Usar cuando: La carga es corta, imprevisible o de prueba.
  - No usar cuando: El uso es estable durante años; usa Savings Plans.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html>
- **Instancias dedicadas** (Dedicated Instances, Dedicated Instance, instancia dedicada). *Concepto.* Instancias de EC2 en hardware dedicado a una sola cuenta, sin visibilidad ni control de la colocación.
  - Usar cuando: Necesitas aislamiento físico de otras cuentas.
  - No usar cuando: Tienes licencias por socket o núcleo; usa hosts dedicados.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-instance.html>
- **Instancias reservadas** (instancia reservada, Reserved Instances, Reserved Instance, RI, Standard Reserved Instance, Convertible Reserved Instance). *Concepto.* Descuento de facturación a cambio de comprometerse 1 o 3 años con una configuración (tipo de instancia, Región, tenencia y plataforma). Clases Standard (más descuento, no se intercambian) y Convertible (se intercambian).
  - Usar cuando: El uso de una configuración fija es estable.
  - No usar cuando: La configuración puede cambiar; AWS recomienda Savings Plans.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html>
- **Instancias Spot** (Spot, Spot Instances, instancia Spot). *Concepto.* Capacidad sobrante de EC2 a un precio muy inferior a bajo demanda; EC2 puede interrumpirlas con un aviso de dos minutos.
  - Usar cuando: La carga es flexible e interrumpible, como lotes o análisis.
  - No usar cuando: La carga no se puede cortar; usa bajo demanda o un compromiso.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html>
- **Integrador de sistemas** (integradores de sistemas, system integrator, system integrators). *Concepto.* Socio que diseña, migra y gestiona soluciones para los clientes.
  - Referencia: <https://aws.amazon.com/partners/>
- **Internet gateway** (internet gateways). *Concepto.* Componente que conecta una VPC con internet.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html>
- **AWS IoT Core** (IoT Core, AWS IoT). *Servicio.* Conecta los dispositivos IoT con la nube y con otros servicios de AWS.
  - Usar cuando: Tienes dispositivos que envían datos o reciben órdenes.
  - No usar cuando: Solo procesas flujos de datos ya recibidos; usa Amazon Kinesis.
  - Referencia: <https://docs.aws.amazon.com/iot/latest/developerguide/what-is-aws-iot.html>

## K

- **Amazon Kinesis** (Kinesis, Kinesis Data Streams). *Servicio.* Kinesis Data Streams recoge y procesa grandes flujos de registros de datos en tiempo real.
  - Usar cuando: Llegan datos sin parar, como clics o sensores.
  - No usar cuando: Quieres consultar datos ya guardados; usa Amazon Athena.
  - Referencia: <https://docs.aws.amazon.com/streams/latest/dev/introduction.html>
- **AWS KMS** (AWS Key Management Service, KMS). *Servicio.* Servicio gestionado para crear y controlar las claves de cifrado y de firma, protegidas por módulos de seguridad de hardware validados FIPS 140-3 nivel 3.
  - Usar cuando: Quieres cifrar datos en reposo con claves que controlas, integradas con los servicios de AWS.
  - No usar cuando: Una norma exige un HSM de un solo inquilino bajo tu control total; usa AWS CloudHSM.
  - Referencia: <https://docs.aws.amazon.com/kms/latest/developerguide/overview.html>

## L

- **AWS Lambda** (Lambda). *Servicio.* Servicio de cómputo sin servidor que ejecuta código en respuesta a eventos. Con los entornos de ejecución gestionados, Lambda aplica las actualizaciones de seguridad; el cliente responde de su código, sus datos y sus permisos.
  - Usar cuando: Quieres ejecutar código por eventos sin gestionar servidores y pagar por ejecución.
  - No usar cuando: Necesitas controlar el sistema operativo o un servidor siempre encendido; usa Amazon EC2.
  - Referencia: <https://docs.aws.amazon.com/lambda/latest/dg/welcome.html>
- **Amazon Lex** (Lex). *Servicio.* Servicio para crear interfaces conversacionales (chatbots) de voz y texto.
  - Usar cuando: Quieres un chatbot o un asistente de voz.
  - No usar cuando: Quieres analizar el sentimiento de textos; usa Amazon Comprehend.
  - Referencia: <https://docs.aws.amazon.com/lexv2/latest/dg/what-is.html>
- **Licencia incluida** (license included). *Concepto.* Modelo en el que el precio del recurso (por ejemplo, una instancia de Amazon EC2 o Amazon RDS con Windows Server o SQL Server) incluye la licencia.
  - Usar cuando: No hay licencias propias o se prefiere pagar por uso sin gestionarlas.
  - No usar cuando: Ya hay licencias que se pueden reutilizar; entonces, BYOL.
  - Referencia: <https://aws.amazon.com/windows/faq/>
- **AWS License Manager**. *Servicio.* Servicio para gestionar las licencias de software y sus reglas en AWS y en local.
  - Usar cuando: Hay que controlar el uso de licencias, también con BYOL.
  - No usar cuando: Hay que comprar software en AWS; para eso, AWS Marketplace.
  - Referencia: <https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html>
- **Amazon Lightsail** (Lightsail). *Servicio.* La forma más sencilla de empezar con webs en AWS - servidores privados virtuales, contenedores, bases de datos gestionadas y CDN.
  - Usar cuando: Quieres una web o aplicación sencilla con el mínimo esfuerzo.
  - No usar cuando: Necesitas una arquitectura grande y flexible; usa Amazon EC2 y sus servicios.
  - Referencia: <https://docs.aws.amazon.com/lightsail/latest/userguide/what-is-amazon-lightsail.html>
- **Lista de control de acceso de red** (ACL de red, network ACL, network ACLs, NACL). *Concepto.* Cortafuegos sin estado a nivel de subred - las respuestas deben permitirse con su propia regla. Complementa a los grupos de seguridad, que tienen estado.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html>

## M

- **Amazon Macie** (Macie). *Servicio.* Servicio de seguridad de datos que descubre datos sensibles (por ejemplo, datos personales en Amazon S3) con aprendizaje automático y patrones, y muestra sus riesgos.
  - Usar cuando: Necesitas localizar datos personales o sensibles guardados en S3.
  - No usar cuando: Buscas amenazas activas en la cuenta; usa Amazon GuardDuty.
  - Referencia: <https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html>
- **AWS Management Console** (consola de AWS, Management Console). *Concepto.* Interfaz web para usar los servicios de AWS. Adecuada para explorar y para tareas puntuales.
  - Referencia: <https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/what-is.html>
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
- **Modelos de despliegue** (despliegue híbrido, híbrido, on-premises, nube privada). *Concepto.* Nube (todo en la nube), híbrido (nube conectada con recursos que no están en la nube) y local u on-premises (centro de datos propio, a veces llamado nube privada).
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/types-of-cloud-computing.html>

## N

- **NAT gateway** (NAT gateways, gateway NAT). *Concepto.* Servicio de traducción de direcciones que permite a las instancias de una subred privada iniciar conexiones hacia fuera sin que desde fuera se pueda iniciar una conexión con ellas.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html>
- **Amazon Neptune** (Neptune). *Servicio.* Base de datos de grafos gestionada para datos muy relacionados entre sí.
  - Usar cuando: Necesitas recorrer relaciones, como «amigos de mis amigos».
  - No usar cuando: Tus datos son tablas con SQL; usa Amazon RDS.
  - Referencia: <https://docs.aws.amazon.com/neptune/latest/userguide/intro.html>

## O

- **Opciones de asistencia de AWS** (AWS Managed Services). *Concepto.* AWS Support (planes de soporte), AWS re:Post, AWS Professional Services, AWS Partner Network y AWS Managed Services.
  - Referencia: <https://aws.amazon.com/premiumsupport/>
- **Amazon OpenSearch Service** (OpenSearch Service, OpenSearch). *Servicio.* Servicio gestionado para desplegar y escalar clústeres de OpenSearch, para búsqueda y análisis de registros.
  - Usar cuando: Necesitas buscar texto o analizar registros.
  - No usar cuando: Quieres paneles de negocio; usa AWS Quick.
  - Referencia: <https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html>
- **Optimización de costes** (cost optimization). *Concepto.* Pilar del Well-Architected sobre ofrecer valor de negocio al menor precio.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Organizations** (Organizations, organización de AWS, cuenta de administración, cuentas miembro). *Servicio.* Servicio para gestionar varias cuentas de AWS en una organización, con una cuenta de administración y cuentas miembro.
  - Usar cuando: Tienes varias cuentas y quieres gestionarlas y pagarlas juntas.
  - No usar cuando: Tu cuenta está en el plan gratuito y quieres conservar los créditos; crear una organización la pasa al plan de pago.
  - Referencia: <https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html>
- **AWS Outposts** (Outposts). *Servicio.* Servicio gestionado que lleva la infraestructura, los servicios, las API y las herramientas de AWS a las instalaciones del cliente.
  - Usar cuando: Una carga debe quedarse en tus instalaciones pero quieres usar AWS.
  - No usar cuando: La carga puede ir a la nube; usa una Región de AWS.
  - Referencia: <https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html>

## P

- **AWS Partner Network** (APN, socio de AWS, socios de AWS, AWS Partners, AWS Partner). *Servicio.* Red de empresas socias de AWS - proveedores independientes de software (ISV), integradores de sistemas y consultoras. Los socios acceden a formación, eventos y programas.
  - Usar cuando: Buscas una empresa que te ayude o un producto de un ISV.
  - No usar cuando: Quieres comprar software ya hecho directamente; usa AWS Marketplace.
  - Referencia: <https://aws.amazon.com/partners/>
- **Política administrada** (políticas administradas, managed policy, política administrada por AWS, política administrada por el cliente, política en línea, inline policy). *Concepto.* Política de IAM independiente que se puede asignar a muchas identidades. Las administradas por AWS no se modifican; las administradas por el cliente (personalizadas) sí. Las políticas en línea pertenecen a una sola identidad.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html>
- **Política de contraseñas** (password policy). *Concepto.* Reglas de complejidad y de rotación para las contraseñas de los usuarios de IAM de una cuenta. Sin política propia se aplica la de AWS por defecto.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html>
- **Amazon Polly** (Polly). *Servicio.* Convierte texto en voz realista.
  - Usar cuando: Quieres que una aplicación hable.
  - No usar cuando: Quieres pasar voz a texto; usa Amazon Transcribe.
  - Referencia: <https://docs.aws.amazon.com/polly/latest/dg/what-is.html>
- **AWS Prescriptive Guidance** (Prescriptive Guidance). *Servicio.* Estrategias, guías y patrones de expertos de AWS para acelerar la adopción de la nube y la modernización.
  - Usar cuando: Planificas una migración o una modernización.
  - No usar cuando: Tienes una duda concreta; usa el Knowledge Center o re:Post.
  - Referencia: <https://aws.amazon.com/prescriptive-guidance/>
- **AWS Pricing Calculator** (Pricing Calculator, calculadora de precios). *Servicio.* Herramienta web gratuita para estimar el coste de una solución antes de construirla y exportar la estimación.
  - Usar cuando: Quieres saber cuánto costará una arquitectura nueva.
  - No usar cuando: Quieres ver el gasto real; usa AWS Cost Explorer.
  - Referencia: <https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html>
- **Private Marketplace**. *Servicio.* Función de AWS Marketplace que limita las compras de la organización a un catálogo de productos aprobados.
  - Usar cuando: Quieres gobernar qué software se compra en Marketplace.
  - No usar cuando: Quieres limitar el gasto en general; usa AWS Budgets.
  - Referencia: <https://docs.aws.amazon.com/marketplace/latest/buyerguide/private-marketplace-current.html>
- **AWS PrivateLink** (PrivateLink). *Servicio.* Conecta de forma privada una VPC con servicios y recursos como si estuvieran en la VPC, sin internet gateway, NAT, IP públicas ni VPN.
  - Usar cuando: Quieres consumir un servicio sin exponer el tráfico a internet.
  - No usar cuando: Quieres unir muchas redes entre sí; usa AWS Transit Gateway.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html>
- **Privilegio mínimo** (least privilege, principio de privilegio mínimo). *Concepto.* Dar solo los permisos necesarios para una tarea. AWS recomienda empezar con políticas administradas por AWS y avanzar hacia políticas propias más restrictivas.
  - Referencia: <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>
- **AWS Professional Services** (Professional Services). *Servicio.* Equipo de AWS que ayuda a diseñar, construir, migrar y gestionar cargas en AWS.
  - Usar cuando: Afrontas un proyecto de transformación y quieres expertos de AWS.
  - No usar cuando: Tienes una incidencia puntual; abre un caso de soporte.
  - Referencia: <https://aws.amazon.com/professional-services/>
- **Programas de cumplimiento de AWS** (AWS compliance, AWS Compliance Programs). *Concepto.* Certificaciones, atestaciones, leyes, regulaciones y marcos que AWS cumple, por país y por sector. Cada programa tiene su lista de servicios en el ámbito.
  - Referencia: <https://aws.amazon.com/compliance/programs/>
- **Proveedor independiente de software** (ISV, independent software vendor, independent software vendors). *Concepto.* Empresa que crea software que funciona en AWS o con AWS y lo vende, a menudo en AWS Marketplace.
  - Referencia: <https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html>

## Q

- **Amazon Q** (Amazon Q Developer, Amazon Q Business). *Servicio.* Asistentes de IA generativa de AWS; Amazon Q Developer ayuda a programar. Amazon Q Business no admite clientes nuevos y sus complementos para IDE dejan de tener soporte el 30-04-2027.
  - Usar cuando: Quieres ayuda de IA para desarrollar en AWS.
  - No usar cuando: Buscas un asistente de negocio para un proyecto nuevo; AWS remite a AWS Quick.
  - Referencia: <https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/what-is.html>
- **AWS Quick** (Amazon Quick, AWS Quick Sight, Amazon QuickSight, QuickSight). *Servicio.* Servicio con IA para analizar datos, automatizar tareas, crear aplicaciones web e investigar. Incluye AWS Quick Sight (paneles e inteligencia de negocio), evolución de Amazon QuickSight. La guía lo llama Amazon Quick.
  - Usar cuando: Quieres paneles e informes de negocio con IA.
  - No usar cuando: Necesitas un almacén de datos; usa Amazon Redshift.
  - Referencia: <https://docs.aws.amazon.com/quick/latest/userguide/what-is.html>

## R

- **Amazon RDS** (Amazon Relational Database Service, RDS). *Servicio.* Base de datos relacional gestionada. AWS se encarga de las copias de seguridad, los parches del software, la detección de fallos y la recuperación; el cliente, de los datos, los accesos y la configuración.
  - Usar cuando: Necesitas una base de datos relacional sin administrar el servidor ni el motor.
  - No usar cuando: Necesitas acceso al sistema operativo del servidor de base de datos; instala el motor en Amazon EC2.
  - Referencia: <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html>
- **AWS re:Post** (re:Post, AWS Knowledge Center, Knowledge Center). *Servicio.* Comunidad de preguntas y respuestas de AWS; incluye el AWS Knowledge Center.
  - Usar cuando: Tienes una duda técnica puntual.
  - No usar cuando: Necesitas una respuesta con plazo; abre un caso con un plan de soporte de pago.
  - Referencia: <https://aws.amazon.com/premiumsupport/>
- **Recursos de información de seguridad de AWS** (AWS Security Center, AWS Security Blog). *Concepto.* AWS Knowledge Center (ahora en AWS re:Post) con respuestas a preguntas frecuentes, la página de seguridad de AWS (Security Center) con los boletines, y el AWS Security Blog con novedades y buenas prácticas.
  - Referencia: <https://aws.amazon.com/security/>
- **Amazon Redshift** (Redshift). *Servicio.* Almacén de datos totalmente gestionado a escala de petabytes.
  - Usar cuando: Analizas grandes volúmenes históricos con SQL.
  - No usar cuando: Haces consultas puntuales sobre ficheros en S3; usa Amazon Athena.
  - Referencia: <https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html>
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
- **Amazon Rekognition** (Rekognition). *Servicio.* Análisis de imágenes y vídeo sin necesidad de experiencia en ML.
  - Usar cuando: Quieres detectar objetos, rostros o contenido en imágenes y vídeos.
  - No usar cuando: Quieres extraer datos de formularios; usa Amazon Textract.
  - Referencia: <https://docs.aws.amazon.com/rekognition/latest/dg/what-is.html>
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
- **Reservas de capacidad** (Capacity Reservations, Capacity Reservation, reserva de capacidad). *Concepto.* Reservan capacidad de EC2 en una zona de disponibilidad concreta para el tiempo que quieras.
  - Usar cuando: Debes asegurar que habrá capacidad para un evento o una carga crítica.
  - No usar cuando: Solo buscas descuento; usa Savings Plans.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html>
- **Reserved Instance Marketplace**. *Concepto.* Mercado donde se venden y compran instancias reservadas Standard de terceros; las Convertible no se pueden vender ni comprar allí.
  - Referencia: <https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reserved-instances-types.html>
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
- **Amazon Route 53** (Route 53). *Servicio.* Servicio de DNS de alta disponibilidad con registro de dominios, enrutamiento DNS y comprobaciones de estado.
  - Usar cuando: Necesitas registrar un dominio o dirigir el tráfico por DNS.
  - No usar cuando: Quieres entregar contenido en caché cerca de los usuarios; usa Amazon CloudFront.
  - Referencia: <https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html>

## S

- **Amazon S3** (S3, Amazon Simple Storage Service, bucket, buckets). *Servicio.* Almacenamiento de objetos en buckets, diseñado para una durabilidad de once nueves, con varias clases de almacenamiento.
  - Usar cuando: Guardas ficheros, copias, archivos o contenido estático.
  - No usar cuando: Necesitas el disco de una instancia; usa Amazon EBS.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html>
- **Amazon S3 Glacier** (S3 Glacier Instant Retrieval, S3 Glacier Flexible Retrieval, S3 Glacier Deep Archive, Glacier, Amazon Glacier). *Servicio.* Clases de archivo de S3 - Glacier Instant Retrieval, Flexible Retrieval y Deep Archive. El servicio original de Amazon Glacier con bóvedas no admite clientes nuevos.
  - Usar cuando: Debes conservar datos mucho tiempo y casi nunca los consultas.
  - No usar cuando: Consultas los datos a diario; usa S3 Standard.
  - Referencia: <https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html>
- **Amazon SageMaker AI** (SageMaker AI, Amazon SageMaker, SageMaker). *Servicio.* Servicio gestionado de ML para crear, entrenar y desplegar modelos propios (antes Amazon SageMaker).
  - Usar cuando: Necesitas un modelo propio entrenado con tus datos.
  - No usar cuando: Un servicio de IA ya hace la tarea, como traducir; usa ese servicio.
  - Referencia: <https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html>
- **Savings Plans** (Savings Plan, Compute Savings Plans). *Concepto.* Compromiso de gasto en USD por hora durante 1 o 3 años a cambio de precios más bajos (hasta el 72 %). Los Compute Savings Plans valen para cualquier familia, tamaño, sistema operativo, tenencia y Región, y para Fargate y Lambda.
  - Usar cuando: El uso de cómputo es estable, aunque cambies de tipo de instancia o de servicio.
  - No usar cuando: La carga admite interrupciones; usa instancias Spot.
  - Referencia: <https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html>
- **AWS Schema Conversion Tool** (AWS SCT). *Servicio.* Herramienta que convierte el esquema de una base de datos de un motor a otro, por ejemplo de Oracle a PostgreSQL en Amazon RDS o Aurora.
  - Usar cuando: La migración cambia de motor de base de datos.
  - No usar cuando: Hay que mover y replicar los datos; eso lo hace AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html>
- **SDK de AWS** (AWS SDK, SDKs, SDK). *Concepto.* Bibliotecas por lenguaje de programación que llaman a las API de AWS y gestionan firmas, reintentos y errores.
  - Referencia: <https://docs.aws.amazon.com/sdkref/latest/guide/overview.html>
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
- **Amazon SES** (SES, Amazon Simple Email Service). *Servicio.* Plataforma para enviar y recibir correo electrónico con direcciones y dominios propios.
  - Usar cuando: Envías correos transaccionales o campañas.
  - No usar cuando: Quieres notificar a otros sistemas; usa Amazon SNS.
  - Referencia: <https://docs.aws.amazon.com/ses/latest/dg/Welcome.html>
- **AWS Shield** (Shield, Shield Standard, Shield Advanced, AWS Shield Advanced). *Servicio.* Protección frente a ataques DDoS. Shield Standard protege a todos los clientes, automáticamente y sin coste adicional, frente a los ataques más comunes de red y transporte; Shield Advanced añade detección, mitigación y respuesta.
  - Usar cuando: Una aplicación expuesta a internet debe resistir ataques de denegación de servicio.
  - No usar cuando: Quieres filtrar peticiones HTTP concretas, como inyección SQL; usa AWS WAF.
  - Referencia: <https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html>
- **Sin servidor** (serverless). *Concepto.* Modelo en el que el cliente no aprovisiona ni gestiona servidores; los gestiona AWS. Ejemplos - AWS Lambda, AWS Fargate, Amazon DynamoDB.
  - Referencia: <https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html>
- **AWS Site-to-Site VPN** (Site-to-Site VPN, AWS VPN, VPN). *Servicio.* Conexión cifrada a través de internet entre una red remota (por ejemplo, la oficina) y una VPC.
  - Usar cuando: Necesitas conectar una sede con AWS rápido y barato.
  - No usar cuando: Necesitas un enlace dedicado sin internet; usa AWS Direct Connect.
  - Referencia: <https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html>
- **Amazon SNS** (SNS, Amazon Simple Notification Service). *Servicio.* Entrega de mensajes de editores a suscriptores mediante topics (publicar/suscribir), por ejemplo a colas, funciones o correo.
  - Usar cuando: Quieres avisar a muchos destinos a la vez.
  - No usar cuando: Quieres encolar trabajo para procesarlo a su ritmo; usa Amazon SQS.
  - Referencia: <https://docs.aws.amazon.com/sns/latest/dg/welcome.html>
- **Sostenibilidad** (sustainability). *Concepto.* Pilar del Well-Architected sobre reducir el consumo de energía y aumentar la eficiencia, aprovechando al máximo lo aprovisionado y minimizando los recursos totales.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **Amazon SQS** (SQS, Amazon Simple Queue Service). *Servicio.* Cola alojada, segura y duradera para integrar y desacoplar componentes.
  - Usar cuando: Quieres absorber picos y no perder mensajes si un componente falla.
  - No usar cuando: Quieres difundir a muchos suscriptores; usa Amazon SNS.
  - Referencia: <https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html>
- **AWS Step Functions** (Step Functions). *Servicio.* Flujos de trabajo basados en máquinas de estado con pasos dirigidos por eventos.
  - Usar cuando: Necesitas coordinar varios pasos en orden, con reintentos.
  - No usar cuando: Solo quieres difundir un aviso; usa Amazon SNS.
  - Referencia: <https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html>
- **AWS Storage Gateway** (Storage Gateway, S3 File Gateway, Volume Gateway, Tape Gateway). *Servicio.* Conecta un dispositivo de software local con el almacenamiento de AWS, con caché local - S3 File Gateway, Volume Gateway y Tape Gateway. FSx File Gateway no admite clientes nuevos.
  - Usar cuando: Quieres usar almacenamiento en la nube desde tus instalaciones, de forma continua.
  - No usar cuando: Es una migración puntual de datos; usa un servicio de transferencia.
  - Referencia: <https://docs.aws.amazon.com/storagegateway/latest/vgw/WhatIsStorageGateway.html>
- **Subred** (subredes, subnet, subnets, subred pública, subred privada). *Concepto.* Rango de direcciones de una VPC en una sola zona de disponibilidad. Es pública si tiene ruta directa a un internet gateway y privada si no la tiene.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html>
- **AWS Support** (planes de soporte, plan de soporte, Basic Support, AWS Business Support+, Business Support+, AWS Enterprise Support, Enterprise Support, AWS Unified Operations, Unified Operations, plan Basic). *Servicio.* Planes de soporte de AWS - Basic (incluido; cuenta, facturación y cuotas), Business Support+ (ingenieros 24x7, desde 29 USD al mes), Enterprise Support (con TAM) y Unified Operations. Developer, Business y Enterprise On-Ramp se retiran el 1-1-2027.
  - Usar cuando: Necesitas ayuda de AWS con un problema técnico o de cuenta.
  - No usar cuando: Quieres denunciar un abuso de recursos de AWS; usa el formulario de AWS Trust & Safety.
  - Referencia: <https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html>
- **AWS Support Center** (Support Center). *Servicio.* Página de la consola para abrir y seguir casos de soporte.
  - Usar cuando: Quieres abrir un caso con AWS Support.
  - No usar cuando: Quieres preguntar a la comunidad; usa AWS re:Post.
  - Referencia: <https://docs.aws.amazon.com/awssupport/latest/user/getting-started.html>
- **AWS Systems Manager Parameter Store** (Parameter Store, AWS Systems Manager, Systems Manager). *Servicio.* Almacén centralizado de AWS Systems Manager para datos de configuración con nombre (textos, identificadores, claves de licencia), que se pueden guardar cifrados.
  - Usar cuando: Quieres centralizar la configuración de tus aplicaciones.
  - No usar cuando: Necesitas rotar credenciales automáticamente; usa AWS Secrets Manager.
  - Referencia: <https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html>

## T

- **Technical Account Manager** (TAM). *Concepto.* Contacto técnico de AWS asignado al cliente; se incluye en Enterprise Support y Unified Operations.
  - Referencia: <https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html>
- **Amazon Textract** (Textract). *Servicio.* Detecta y analiza el texto y los datos de documentos.
  - Usar cuando: Quieres extraer datos de facturas o formularios.
  - No usar cuando: Quieres analizar fotos y vídeos; usa Amazon Rekognition.
  - Referencia: <https://docs.aws.amazon.com/textract/latest/dg/what-is.html>
- **Tipos de instancia de Amazon EC2** (tipo de instancia, optimizadas para cómputo, optimizadas para memoria, optimizadas para almacenamiento, compute optimized, storage optimized, memory optimized). *Concepto.* Combinaciones de CPU, memoria, almacenamiento y red agrupadas por familias - uso general, optimizadas para cómputo, para memoria y para almacenamiento, computación acelerada y HPC.
  - Referencia: <https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-types.html>
- **Trae tu propia licencia** (BYOL, Bring Your Own License). *Concepto.* Modelo que reutiliza en la nube licencias que ya se tienen, si sus condiciones lo permiten.
  - Usar cuando: Hay licencias compradas que se pueden aprovechar.
  - No usar cuando: No hay licencias o sus condiciones no lo permiten; entonces, licencia incluida.
  - Referencia: <https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html>
- **Amazon Transcribe** (Transcribe). *Servicio.* Reconocimiento automático del habla - convierte voz en texto.
  - Usar cuando: Quieres transcribir llamadas o vídeos.
  - No usar cuando: Quieres convertir texto en voz; usa Amazon Polly.
  - Referencia: <https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html>
- **Transferencia de datos** (data transfer, transferencia de datos de salida). *Concepto.* Movimiento de datos que AWS cobra según el destino - la entrada desde internet no se cobra; la salida a internet sí (100 GB al mes gratis), igual que el tráfico entre Regiones y entre zonas.
  - Referencia: <https://aws.amazon.com/ec2/pricing/on-demand/>
- **AWS Transform**. *Servicio.* Servicio que acelera la migración y la modernización de infraestructura, aplicaciones y código con IA agéntica. AWS lo indica como alternativa a Migration Hub y Application Discovery Service.
  - Usar cuando: Eres cliente nuevo y planificas una migración o modernización.
  - No usar cuando: Solo necesitas replicar una base de datos; entonces, AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/transform/latest/userguide/what-is-service.html>
- **AWS Transform MGN** (AWS Application Migration Service, Application Migration Service). *Servicio.* Servicio que automatiza la migración lift and shift (rehost) de servidores físicos, virtuales o de otra nube a AWS, con cortes de minutos. Se llamaba AWS Application Migration Service hasta junio de 2026.
  - Usar cuando: Hay que mover servidores tal cual a Amazon EC2.
  - No usar cuando: Lo que se migra es una base de datos con replicación; entonces, AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html>
- **AWS Transit Gateway** (Transit Gateway). *Servicio.* Centro de tránsito de red que interconecta VPC y redes locales.
  - Usar cuando: Tienes muchas VPC y oficinas que conectar entre sí.
  - No usar cuando: Solo quieres consumir un servicio de forma privada; usa AWS PrivateLink.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html>
- **Amazon Translate** (Translate). *Servicio.* Traducción automática de textos.
  - Usar cuando: Necesitas traducir contenido o aplicaciones.
  - No usar cuando: Quieres extraer texto de documentos escaneados; usa Amazon Textract.
  - Referencia: <https://docs.aws.amazon.com/translate/latest/dg/what-is.html>
- **AWS Trust & Safety** (Trust & Safety, equipo Trust & Safety, AWS Trust and Safety). *Concepto.* Equipo de AWS que investiga el uso indebido de recursos de AWS (spam, contenido inapropiado, tráfico abusivo, derechos de autor). Se le informa con el formulario de abusos.
  - Referencia: <https://aws.amazon.com/contact-us/report-abuse/>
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

## V

- **Amazon VPC** (VPC, virtual private cloud). *Servicio.* Red virtual aislada en una Región, con subredes, tablas de rutas, gateways y controles de seguridad.
  - Usar cuando: Necesitas una red privada para tus recursos.
  - No usar cuando: Necesitas unir muchas VPC y oficinas; añade AWS Transit Gateway.
  - Referencia: <https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html>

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
- **Amazon WorkSpaces** (WorkSpaces). *Servicio.* Escritorios virtuales en la nube (Windows o Linux) para los usuarios.
  - Usar cuando: Necesitas dar escritorios completos a empleados remotos.
  - No usar cuando: Solo necesitas una aplicación; usa Amazon WorkSpaces Applications.
  - Referencia: <https://docs.aws.amazon.com/workspaces/latest/adminguide/amazon-workspaces.html>
- **Amazon WorkSpaces Applications** (Amazon AppStream 2.0, AppStream 2.0, WorkSpaces Applications). *Servicio.* Servicio gestionado de streaming de aplicaciones de escritorio; antes Amazon AppStream 2.0.
  - Usar cuando: Quieres publicar una aplicación de escritorio sin dar un escritorio completo.
  - No usar cuando: Necesitas un escritorio completo; usa Amazon WorkSpaces.
  - Referencia: <https://docs.aws.amazon.com/appstream2/latest/developerguide/what-is-appstream.html>
- **Amazon WorkSpaces Secure Browser** (WorkSpaces Secure Browser). *Servicio.* Navegador seguro gestionado para acceder a sitios web y aplicaciones internas.
  - Usar cuando: Quieres dar acceso a aplicaciones web internas sin exponerlas.
  - No usar cuando: Necesitas aplicaciones de escritorio; usa Amazon WorkSpaces Applications.
  - Referencia: <https://docs.aws.amazon.com/workspaces-web/latest/adminguide/>

## X

- **AWS X-Ray** (X-Ray). *Servicio.* Recoge datos de las peticiones de una aplicación para ver por dónde pasan y encontrar errores y retrasos.
  - Usar cuando: Quieres depurar y optimizar una aplicación distribuida.
  - No usar cuando: Quieres auditar llamadas a la API; usa AWS CloudTrail.
  - Referencia: <https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html>

## Z

- **Zona de disponibilidad** (zonas de disponibilidad, Availability Zone, Availability Zones). *Concepto.* Uno o más centros de datos separados, cada uno con alimentación, red y conectividad redundantes, en instalaciones distintas. Repartir una aplicación entre varias zonas aumenta su disponibilidad.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
