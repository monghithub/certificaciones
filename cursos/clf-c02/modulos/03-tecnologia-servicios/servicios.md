# Servicios del módulo 03

Servicios de la lista de alcance que aparecen en este dominio. La última columna indica cuándo no conviene y qué usar en su lugar. Disponibilidad y nombres consultados el 4 de diciembre de 2026.

| Servicio | Caso de uso | Cuándo NO usarlo |
|---|---|---|
| AWS Management Console | Explorar y hacer tareas puntuales desde el navegador | Para procesos repetibles, AWS CLI, SDK o AWS CloudFormation |
| AWS CLI | Usar AWS con comandos y *scripts* | Para que una aplicación llame a AWS desde su código, los SDK |
| AWS Outposts | Llevar la infraestructura y los servicios de AWS a las instalaciones del cliente | Si la carga puede ir a la nube, una Región de AWS |
| Amazon EC2 | Servidores virtuales con control del sistema operativo | Para código por eventos sin servidores, AWS Lambda |
| Amazon ECS | Orquestar contenedores de forma sencilla e integrada con AWS | Si el equipo ya usa Kubernetes, Amazon EKS |
| Amazon EKS | Kubernetes gestionado | Si no se necesita Kubernetes, Amazon ECS es más sencillo |
| Amazon ECR | Registro de imágenes de contenedor | Para ejecutar los contenedores, Amazon ECS o Amazon EKS |
| AWS Fargate | Ejecutar contenedores sin gestionar servidores | Para funciones cortas por eventos, AWS Lambda |
| AWS Lambda | Código por eventos, sin servidores, pago por ejecución | Para contenedores siempre activos, AWS Fargate |
| AWS Batch | Cargas de cómputo por lotes sin gestionar la infraestructura | Para tareas cortas por eventos, AWS Lambda |
| AWS Elastic Beanstalk | Desplegar aplicaciones web y que AWS aprovisione y escale la infraestructura | Para control total de cada servidor, Amazon EC2 |
| Amazon Lightsail | Empezar con webs sencillas: servidores privados virtuales, bases de datos y CDN con precio simple | Para arquitecturas grandes y flexibles, Amazon EC2 con sus servicios |
| AWS Auto Scaling | Ajustar el número de recursos a la demanda | Para repartir el tráfico entre instancias, Elastic Load Balancing |
| Elastic Load Balancing | Repartir el tráfico entre destinos sanos de varias zonas | Para cambiar el número de instancias, AWS Auto Scaling |
| Amazon Aurora | Relacional compatible con MySQL y PostgreSQL, gestionada | Si se necesita Oracle, SQL Server o Db2, Amazon RDS |
| Amazon DynamoDB | NoSQL sin servidor, milisegundos a cualquier escala | Para informes con uniones complejas, Amazon Aurora o Amazon Redshift |
| Amazon DocumentDB | Documentos compatibles con MongoDB | Para clave-valor sin servidor, Amazon DynamoDB |
| Amazon Neptune | Bases de datos de grafos | Para datos tabulares con SQL, Amazon RDS |
| Amazon ElastiCache | Caché y almacén en memoria (Valkey, Memcached, Redis OSS) | Como única copia de datos críticos, una base de datos como Amazon RDS o DynamoDB |
| Amazon VPC | Red virtual aislada con subredes, rutas y gateways | Para conectar muchas VPC entre sí, AWS Transit Gateway |
| Amazon Route 53 | DNS, registro de dominios y comprobaciones de estado | Para entregar contenido en caché, Amazon CloudFront |
| AWS Global Accelerator | IP estáticas desde la red de borde para mejorar disponibilidad y rendimiento | Para cachear contenido web, Amazon CloudFront |
| AWS Site-to-Site VPN | Conexión cifrada por internet entre la red local y la VPC | Para un enlace dedicado sin internet, AWS Direct Connect |
| AWS Client VPN | Acceso de personas desde cualquier lugar con un cliente OpenVPN | Para conectar una oficina entera, AWS Site-to-Site VPN |
| AWS Direct Connect | Enlace dedicado de fibra, sin internet | Para algo rápido y barato, AWS Site-to-Site VPN |
| AWS Transit Gateway | Centro de tránsito entre muchas VPC y redes locales | Para conectar una VPC con un servicio de forma privada, AWS PrivateLink |
| AWS PrivateLink | Conectar la VPC con servicios sin pasar por internet | Para unir muchas redes, AWS Transit Gateway |
| Amazon API Gateway | Crear, publicar y proteger APIs REST, HTTP y WebSocket | Para una web completa con alojamiento e inicio de sesión, AWS Amplify |
| Amazon S3 | Objetos con alta durabilidad y clases de almacenamiento | Como disco de un sistema operativo, Amazon EBS |
| Amazon S3 Glacier | Clases de archivo de S3: Instant Retrieval, Flexible Retrieval y Deep Archive | El servicio de bóvedas original no admite clientes nuevos; usa las clases Glacier de S3 |
| Amazon EBS | Volúmenes de bloques persistentes para EC2 | Para compartir ficheros entre muchas instancias, Amazon EFS |
| Amazon EFS | Sistema de archivos compartido y elástico | Para carpetas compartidas de Windows, Amazon FSx for Windows File Server |
| Amazon FSx | Sistemas de archivos gestionados (Windows File Server, Lustre y otros) | Para ficheros compartidos en Linux sin requisitos especiales, Amazon EFS |
| AWS Storage Gateway | Almacenamiento híbrido con caché local (S3 File, Volume y Tape Gateway) | FSx File Gateway no admite clientes nuevos; usa los otros tipos |
| AWS Backup | Copias centralizadas y automatizadas con planes | Para recuperar servidores enteros tras un desastre, AWS Elastic Disaster Recovery |
| AWS Elastic Disaster Recovery | Replicar servidores y recuperarlos rápido | Para copias programadas de muchos recursos, AWS Backup |
| Amazon SageMaker AI | Crear, entrenar y desplegar modelos de ML propios | Si un servicio de IA ya hace la tarea (traducir, transcribir), ese servicio |
| Amazon Lex | Chatbots de voz y texto | Para analizar el sentimiento de textos, Amazon Comprehend |
| Amazon Comprehend | NLP: entidades, frases clave, idioma, sentimiento | Para traducir, Amazon Translate |
| Amazon Polly | Texto a voz | Para voz a texto, Amazon Transcribe |
| Amazon Transcribe | Voz a texto | Para texto a voz, Amazon Polly |
| Amazon Translate | Traducción de textos | Para extraer texto de documentos escaneados, Amazon Textract |
| Amazon Rekognition | Análisis de imágenes y vídeo | Para extraer datos de formularios, Amazon Textract |
| Amazon Textract | Extraer texto y datos de documentos | Para analizar fotos y vídeos, Amazon Rekognition |
| Amazon Q | Asistentes de IA generativa; Q Developer para programar | Amazon Q Business no admite clientes nuevos: AWS remite a AWS Quick |
| Amazon Athena | SQL sin servidor sobre datos en S3 | Para un almacén de datos con cargas frecuentes, Amazon Redshift |
| Amazon Kinesis | Flujos de datos en tiempo real | Para consultas SQL sobre datos ya guardados, Amazon Athena |
| AWS Glue | Integración de datos (ETL) y catálogo, sin servidor | Para consultar los datos, Amazon Athena |
| AWS Quick | Analítica, paneles (Quick Sight), automatización e investigación con IA | Para un almacén de datos, Amazon Redshift |
| Amazon Redshift | Almacén de datos a escala de petabytes | Para consultas puntuales sobre S3, Amazon Athena |
| Amazon EMR | Clústeres de *big data* con Hadoop y Spark | Para ETL sin gestionar clústeres, AWS Glue |
| Amazon OpenSearch Service | Búsqueda y análisis de registros | Para paneles de negocio, AWS Quick |
| Amazon SNS | Publicar/suscribir: notificar a muchos a la vez | Para encolar trabajo que se procesa a su ritmo, Amazon SQS |
| Amazon SQS | Colas para desacoplar componentes | Para difundir a muchos suscriptores, Amazon SNS |
| Amazon EventBridge | Bus de eventos sin servidor | Para coordinar pasos en orden, AWS Step Functions |
| AWS Step Functions | Flujos de trabajo con pasos | Para difundir un aviso, Amazon SNS |
| Amazon Connect | Centro de contacto en la nube (hoy Amazon Connect Customer) | Para enviar correos, Amazon SES |
| Amazon SES | Enviar y recibir correo con dominio propio | Para notificaciones a sistemas, Amazon SNS |
| AWS CodeBuild | Compilar y probar sin servidores de compilación | Para orquestar todo el flujo de publicación, AWS CodePipeline |
| AWS CodePipeline | Entrega continua de software | Para solo compilar, AWS CodeBuild |
| AWS X-Ray | Seguir peticiones para depurar y optimizar | Para auditar llamadas a la API, AWS CloudTrail |
| Amazon WorkSpaces | Escritorios virtuales | Para una sola aplicación, Amazon WorkSpaces Applications |
| Amazon AppStream 2.0 | Hoy Amazon WorkSpaces Applications: aplicaciones por *streaming* | Para un escritorio completo, Amazon WorkSpaces |
| Amazon WorkSpaces Secure Browser | Navegador seguro para webs y aplicaciones internas | Para aplicaciones de escritorio, Amazon WorkSpaces Applications |
| AWS Amplify | Desplegar webs y apps móviles con alojamiento, datos e inicio de sesión | Para solo una API, Amazon API Gateway |
| AWS IoT Core | Conectar y gestionar dispositivos IoT con la nube | Para procesar flujos de datos ya recibidos, Amazon Kinesis |
| AWS Support | Soporte de AWS según el plan | Para un proyecto de migración completo, AWS Professional Services o un socio |
