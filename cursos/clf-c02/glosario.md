# Glosario: AWS Certified Cloud Practitioner (CLF-C02)

Términos del curso en orden alfabético, con sus variantes en inglés y en español. **Fichero generado** con `python scripts/generar_glosario.py` a partir de `glosario.yaml`: no lo edites a mano; edita el YAML y vuelve a generarlo. Los servicios se ordenan sin los prefijos «Amazon» y «AWS» (Amazon S3 aparece en la S).

Total: 43 términos.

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
- **AWS Auto Scaling**. *Servicio.* Servicio que ajusta automáticamente la capacidad de los recursos según la demanda; aporta elasticidad.
  - Usar cuando: La demanda varía y quieres pagar solo la capacidad necesaria.
  - No usar cuando: Quieres repartir el tráfico entre instancias; para eso, Elastic Load Balancing.
  - Referencia: <https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html>

## C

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
- **Computación en la nube** (cloud computing). *Concepto.* Uso de recursos informáticos (servidores, almacenamiento, bases de datos, red, software) a través de internet, bajo demanda y pagando por lo que se usa.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **AWS Compute Optimizer**. *Servicio.* Servicio que analiza la configuración y las métricas de uso de los recursos para recomendar su ajuste del tamaño y detectar recursos ociosos.
  - Usar cuando: Quieres saber si tus recursos están sobredimensionados o parados.
  - No usar cuando: Quieres revisar toda la arquitectura por pilares; entonces, AWS Well-Architected Tool.
  - Referencia: <https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html>
- **Coste total de propiedad** (TCO). *Métrica.* Todo lo que cuesta un entorno - servidores y almacenamiento, software y licencias, soporte, instalaciones, energía, espacio y personal - y no solo el precio del hardware.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html>

## D

- **AWS Database Migration Service** (AWS DMS). *Servicio.* Servicio que migra bases de datos relacionales, almacenes de datos, NoSQL y otros, de una vez o replicando los cambios en curso para mantener origen y destino sincronizados.
  - Usar cuando: Hay que migrar una base de datos con el mínimo corte.
  - No usar cuando: Hay que convertir el esquema a otro motor; eso lo hace AWS Schema Conversion Tool.
  - Referencia: <https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html>

## E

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

- **Fiabilidad** (reliability). *Concepto.* Pilar del Well-Architected sobre que una carga de trabajo haga su función correcta y consistentemente cuando se espera, incluida la recuperación de fallos.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

## G

- **Gasto de capital** (CapEx). *Concepto.* Inversión por adelantado en activos, como comprar servidores o construir un centro de datos. Es un coste fijo que se paga aunque no se use.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>
- **Gasto operativo** (OpEx). *Concepto.* Gasto que se paga a medida que se usa. En la nube los costes son variables - pagas solo lo que consumes.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html>

## I

- **Infraestructura como código** (IaC, infrastructure as code). *Técnica.* Describir la infraestructura en ficheros de texto (plantillas) que una herramienta usa para crearla y configurarla de forma repetible y versionada.
  - Referencia: <https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html>

## L

- **Licencia incluida** (license included). *Concepto.* Modelo en el que el precio del recurso (por ejemplo, una instancia de Amazon EC2 o Amazon RDS con Windows Server o SQL Server) incluye la licencia.
  - Usar cuando: No hay licencias propias o se prefiere pagar por uso sin gestionarlas.
  - No usar cuando: Ya hay licencias que se pueden reutilizar; entonces, BYOL.
  - Referencia: <https://aws.amazon.com/windows/faq/>
- **AWS License Manager**. *Servicio.* Servicio para gestionar las licencias de software y sus reglas en AWS y en local.
  - Usar cuando: Hay que controlar el uso de licencias, también con BYOL.
  - No usar cuando: Hay que comprar software en AWS; para eso, AWS Marketplace.
  - Referencia: <https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html>

## M

- **Migration Evaluator**. *Servicio.* Servicio sin coste que prepara el caso de negocio de una migración, comparando el coste total del entorno local con el coste previsto en AWS a 1 y 3 años.
  - Usar cuando: Hay que justificar económicamente la migración.
  - No usar cuando: Hay que mover los servidores; entonces, AWS Application Migration Service.
  - Referencia: <https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html>
- **AWS Migration Hub**. *Servicio.* Servicio para seguir de forma centralizada el avance de una migración. Cerrado a clientes nuevos desde el 7-11-2025; AWS remite a AWS Transform.
  - Usar cuando: Ya lo usabas para seguir una migración.
  - No usar cuando: Eres cliente nuevo; AWS remite a AWS Transform.
  - Referencia: <https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html>

## O

- **Optimización de costes** (cost optimization). *Concepto.* Pilar del Well-Architected sobre ofrecer valor de negocio al menor precio.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

## R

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

## S

- **AWS Schema Conversion Tool** (AWS SCT). *Servicio.* Herramienta que convierte el esquema de una base de datos de un motor a otro, por ejemplo de Oracle a PostgreSQL en Amazon RDS o Aurora.
  - Usar cuando: La migración cambia de motor de base de datos.
  - No usar cuando: Hay que mover y replicar los datos; eso lo hace AWS DMS.
  - Referencia: <https://docs.aws.amazon.com/SchemaConversionTool/latest/userguide/CHAP_Welcome.html>
- **Sostenibilidad** (sustainability). *Concepto.* Pilar del Well-Architected sobre reducir el consumo de energía y aumentar la eficiencia, aprovechando al máximo lo aprovisionado y minimizando los recursos totales.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>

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

## U

- **Ubicación de borde** (ubicaciones de borde, edge location, edge locations). *Concepto.* Punto de presencia cercano a los usuarios que usan servicios como Amazon CloudFront para entregar contenido con poca latencia.
  - Referencia: <https://aws.amazon.com/about-aws/global-infrastructure/>

## W

- **AWS Well-Architected Framework** (Well-Architected Framework, Well-Architected). *Concepto.* Conjunto de buenas prácticas y preguntas de AWS para evaluar arquitecturas. Tiene seis pilares - excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html>
- **AWS Well-Architected Tool**. *Servicio.* Herramienta gratuita de la consola que revisa una carga de trabajo contra las buenas prácticas del Well-Architected Framework con preguntas por pilar.
  - Usar cuando: Quieres evaluar una carga de trabajo y encontrar sus riesgos de arquitectura.
  - No usar cuando: Buscas recomendaciones automáticas de tamaño de instancias; para eso, AWS Compute Optimizer.
  - Referencia: <https://docs.aws.amazon.com/wellarchitected/latest/userguide/waf.html>

## Z

- **Zona de disponibilidad** (zonas de disponibilidad, Availability Zone, Availability Zones). *Concepto.* Uno o más centros de datos separados, cada uno con alimentación, red y conectividad redundantes, en instalaciones distintas. Repartir una aplicación entre varias zonas aumenta su disponibilidad.
  - Referencia: <https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html>
