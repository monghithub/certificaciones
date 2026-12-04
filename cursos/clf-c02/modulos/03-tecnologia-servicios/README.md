# Tecnología y servicios de la nube

Este módulo desarrolla el tercer dominio del examen, el **34 %** del contenido puntuable y el más pesado: cómo se despliega y se opera en AWS, la infraestructura global vista desde la arquitectura, y los servicios de cómputo, bases de datos, red, almacenamiento, IA, analítica y otras categorías. Al nivel *foundational* basta con saber **qué servicio elegir para cada necesidad**, no cómo configurarlo. Toda la documentación citada se consultó el 4 de diciembre de 2026.

> **Nombres vigentes.** Varios servicios han cambiado de nombre o han cerrado a clientes nuevos. La guía del examen (versión 1.3) usa a veces el nombre anterior; aquí se da el actual y el de la guía. Están señalados en cada sección y en [servicios.md](servicios.md).

## Objetivos de aprendizaje

- **Task 3.1.** Definir los métodos para desplegar y operar en la nube de AWS.
- **Task 3.2.** Definir la infraestructura global de AWS.
- **Task 3.3.** Identificar los servicios de cómputo de AWS.
- **Task 3.4.** Identificar los servicios de bases de datos de AWS.
- **Task 3.5.** Identificar los servicios de red de AWS.
- **Task 3.6.** Identificar los servicios de almacenamiento de AWS.
- **Task 3.7.** Identificar los servicios de IA, aprendizaje automático y analítica de AWS.
- **Task 3.8.** Identificar servicios de otras categorías dentro del alcance.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 3.1.1 | Acceso programático, consola o infraestructura como código | [Formas de acceder a AWS](#formas-de-acceder-a-aws) |
| 3.1.2 | Operaciones puntuales o procesos repetibles | [Puntual o repetible](#puntual-o-repetible) |
| 3.1.3 | Modelos de despliegue | [Modelos de despliegue](#modelos-de-despliegue) |
| 3.2.1 | Relación entre Regiones, zonas y ubicaciones de borde | [Regiones, zonas y ubicaciones de borde](#regiones-zonas-y-ubicaciones-de-borde) |
| 3.2.2 | Alta disponibilidad con varias zonas | [Alta disponibilidad con varias zonas](#alta-disponibilidad-con-varias-zonas) |
| 3.2.3 | Las zonas no comparten puntos únicos de fallo | [Zonas sin puntos únicos de fallo](#zonas-sin-puntos-únicos-de-fallo) |
| 3.2.4 | Cuándo usar varias Regiones | [Cuándo usar varias Regiones](#cuándo-usar-varias-regiones) |
| 3.3.1 | Tipos de instancias EC2 | [Tipos de instancias de Amazon EC2](#tipos-de-instancias-de-amazon-ec2) |
| 3.3.2 | Opciones de contenedores | [Contenedores](#contenedores) |
| 3.3.3 | Opciones de cómputo sin servidor | [Cómputo sin servidor](#cómputo-sin-servidor) |
| 3.3.4 | El escalado automático aporta elasticidad | [Escalado automático](#escalado-automático) |
| 3.3.5 | Para qué sirven los balanceadores de carga | [Balanceadores de carga](#balanceadores-de-carga) |
| 3.4.1 | Base de datos en EC2 o gestionada | [Base de datos en EC2 o gestionada](#base-de-datos-en-ec2-o-gestionada) |
| 3.4.2 | Bases de datos relacionales | [Bases de datos relacionales](#bases-de-datos-relacionales) |
| 3.4.3 | Bases de datos NoSQL | [Bases de datos NoSQL](#bases-de-datos-nosql) |
| 3.4.4 | Bases de datos en memoria | [Bases de datos en memoria](#bases-de-datos-en-memoria) |
| 3.4.5 | Herramientas de migración de bases de datos | [Migrar bases de datos](#migrar-bases-de-datos) |
| 3.5.1 | Componentes de una VPC | [Componentes de una VPC](#componentes-de-una-vpc) |
| 3.5.2 | Seguridad en una VPC | [Seguridad en una VPC](#seguridad-en-una-vpc) |
| 3.5.3 | Para qué sirve Amazon Route 53 | [Amazon Route 53](#amazon-route-53) |
| 3.5.4 | Opciones de conexión con AWS | [Conectar con AWS](#conectar-con-aws) |
| 3.6.1 | Usos del almacenamiento de objetos | [Almacenamiento de objetos](#almacenamiento-de-objetos) |
| 3.6.2 | Clases de almacenamiento de Amazon S3 | [Clases de almacenamiento de S3](#clases-de-almacenamiento-de-s3) |
| 3.6.3 | Almacenamiento de bloques | [Almacenamiento de bloques](#almacenamiento-de-bloques) |
| 3.6.4 | Servicios de archivos | [Servicios de archivos](#servicios-de-archivos) |
| 3.6.5 | Sistemas de archivos con caché | [Almacenamiento híbrido con caché](#almacenamiento-híbrido-con-caché) |
| 3.6.6 | Políticas de ciclo de vida | [Políticas de ciclo de vida](#políticas-de-ciclo-de-vida) |
| 3.6.7 | Casos de uso de AWS Backup | [AWS Backup](#aws-backup) |
| 3.7.1 | Servicios de IA y aprendizaje automático | [Servicios de IA y aprendizaje automático](#servicios-de-ia-y-aprendizaje-automático) |
| 3.7.2 | Servicios de analítica de datos | [Servicios de analítica](#servicios-de-analítica) |
| 3.8.1 | Mensajes, alertas y notificaciones | [Mensajes y notificaciones](#mensajes-y-notificaciones) |
| 3.8.2 | Aplicaciones de negocio | [Aplicaciones de negocio](#aplicaciones-de-negocio) |
| 3.8.3 | Asistencia y soporte para el negocio | [Asistencia y soporte](#asistencia-y-soporte) |
| 3.8.4 | Herramientas para desarrollar, desplegar y depurar | [Herramientas para desarrolladores](#herramientas-para-desarrolladores) |
| 3.8.5 | Escritorios y aplicaciones virtuales | [Escritorios y aplicaciones virtuales](#escritorios-y-aplicaciones-virtuales) |
| 3.8.6 | Servicios de frontend y móviles | [Frontend web y móvil](#frontend-web-y-móvil) |
| 3.8.7 | Gestión de dispositivos IoT | [Internet de las cosas](#internet-de-las-cosas) |

## Teoría

### Tarea 3.1: desplegar y operar en AWS

#### Formas de acceder a AWS

| Forma | Qué es | Cuándo |
|---|---|---|
| **AWS Management Console** | Interfaz web | Explorar, aprender, tareas puntuales y visuales |
| **AWS CLI** | Herramienta de código abierto para usar los servicios con comandos desde la terminal, con funciones equivalentes a la consola ([fuente](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)) | Automatizar tareas con *scripts* |
| **SDK** (*software development kits*) | Bibliotecas por lenguaje que llaman a las API y gestionan firmas y reintentos ([fuente](https://docs.aws.amazon.com/sdkref/latest/guide/overview.html)) | Que una aplicación use AWS desde su código |
| **API** | Llamadas HTTPS directas | Lo usan por debajo la consola, la CLI y los SDK |
| **Infraestructura como código** (IaC) | Plantillas que describen los recursos, por ejemplo con AWS CloudFormation | Crear entornos iguales, versionados y repetibles |

**Ejemplo de negocio.** Un analista prueba un servicio nuevo en la consola; el equipo de operaciones automatiza las copias nocturnas con la CLI; la aplicación sube facturas a S3 con el SDK de Python; y el entorno completo se crea con una plantilla de CloudFormation.

**Trampa típica.** Pensar que la consola es «menos segura» que la CLI: las dos usan las mismas API y los mismos permisos de IAM. La diferencia es la repetibilidad.

#### Puntual o repetible

- **Operación puntual** (*one-time*): algo que se hace una vez, como probar un servicio o crear un recurso de demostración. La consola es suficiente.
- **Proceso repetible**: algo que se hará varias veces o en varios entornos (desarrollo, pruebas, producción) y debe salir igual. Se automatiza con la CLI, los SDK o, mejor, con infraestructura como código. Ver la [automatización del módulo 01](../01-conceptos-nube/README.md#automatización).

**Criterio de decisión.** Si el requisito dice «una vez», «prueba» o «explorar», consola. Si dice «en cada Región», «cada semana», «sin errores manuales» o «idéntico en todos los entornos», IaC o *scripts*.

**Ejemplo de negocio.** Una cadena de hoteles abre una Región nueva al año. Crear la red y los servidores a mano cada vez provoca diferencias; con una plantilla de CloudFormation, el entorno sale igual en cada Región.

**Trampa típica.** Automatizar algo que solo se hará una vez: cuesta más que hacerlo en la consola. Y al revés, repetir a mano lo que se hace cada semana.

#### Modelos de despliegue

AWS describe tres modelos ([fuente](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/types-of-cloud-computing.html)):

| Modelo | Qué es | Ejemplo |
|---|---|---|
| **Nube** (*cloud*) | Todas las partes de la aplicación se ejecutan en la nube | Una startup que nace en AWS |
| **Híbrido** (*hybrid*) | Conecta recursos de la nube con recursos que no están en ella, normalmente el centro de datos propio | Una fábrica que mantiene su ERP local y lleva a AWS la web y la analítica |
| **Local** (*on-premises*, a veces llamado nube privada) | Recursos en el centro de datos propio con virtualización; no da muchas de las ventajas de la nube | Un sistema que debe quedarse en la empresa |

Para el modelo híbrido, AWS ofrece conexiones privadas ([Direct Connect y VPN](#conectar-con-aws)), almacenamiento híbrido ([Storage Gateway](#almacenamiento-híbrido-con-caché)) y **AWS Outposts**, que lleva la infraestructura y los servicios de AWS a las instalaciones del cliente ([fuente](https://docs.aws.amazon.com/outposts/latest/userguide/what-is-outposts.html)).

**Ejemplo de negocio.** Un hospital guarda las imágenes médicas en su centro de datos por baja latencia con los equipos, y usa AWS para la copia de seguridad y la web de citas: es un despliegue híbrido.

**Trampa típica.** Pensar que «híbrido» es usar dos proveedores de nube. En la definición de AWS, es combinar la nube con recursos que no están en la nube.

### Tarea 3.2: infraestructura global

#### Regiones, zonas y ubicaciones de borde

La jerarquía ya se vio en el [módulo 01](../01-conceptos-nube/README.md#infraestructura-global): una **Región** contiene al menos tres **zonas de disponibilidad**, y cada zona tiene uno o más centros de datos. Las **ubicaciones de borde** están fuera de las Regiones, cerca de los usuarios, y las usan servicios como Amazon CloudFront (entrega de contenido) y AWS Global Accelerator (direcciones IP estáticas anunciadas desde la red de borde de AWS) para acercarse a los usuarios.

**Criterio de decisión.** Para elegir dónde se guardan los datos, Región. Para resistir fallos, varias zonas. Para acercar el contenido a usuarios de todo el mundo, ubicaciones de borde con CloudFront.

**Ejemplo de negocio.** Una plataforma de cursos en Irlanda sirve vídeos a alumnos de Latinoamérica: los servidores y los datos están en una Región europea y CloudFront entrega los vídeos desde ubicaciones de borde cercanas a los alumnos.

**Trampa típica.** Creer que en una ubicación de borde se pueden lanzar instancias EC2 como en una Región. Su función es entregar contenido y acelerar el acceso.

#### Alta disponibilidad con varias zonas

Repartir una aplicación entre **varias zonas de disponibilidad** de la misma Región hace que, si falla una, las demás sigan atendiendo. AWS indica que los clientes que buscan alta disponibilidad pueden diseñar sus aplicaciones para ejecutarse en varias zonas y lograr mayor tolerancia a fallos ([fuente](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)). Dos piezas habituales: un [balanceador de carga](#balanceadores-de-carga) que reparte el tráfico entre zonas y un [grupo de Auto Scaling](#escalado-automático) que repone instancias.

**Ejemplo numérico.** Una tienda necesita 4 servidores para su tráfico. Si pone 4 en una zona y esa zona falla, se queda sin servicio. Si pone 2 en cada una de dos zonas, al fallar una conserva 2 (la mitad de la capacidad) mientras Auto Scaling lanza otros 2 en la zona sana. Con 3 zonas y 2 servidores en cada una (6 en total), al caer una zona sigue teniendo 4: toda la capacidad.

**Trampa típica.** Pensar que más servidores en la misma zona dan alta disponibilidad.

#### Zonas sin puntos únicos de fallo

Cada zona de disponibilidad tiene **alimentación, refrigeración y seguridad física independientes**, y se conecta con las demás mediante redes redundantes de latencia muy baja. Las zonas están separadas «muchos kilómetros» entre sí, aunque todas a menos de 100 km, para que un incendio, una inundación o un corte eléctrico no afecte a dos a la vez ([fuente](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/)). Por eso **no comparten puntos únicos de fallo**.

**Ejemplo de negocio.** Una tormenta deja sin luz el edificio de una zona. Las otras zonas de la Región tienen su propia alimentación y siguen funcionando.

**Trampa típica.** Creer que dos zonas de disponibilidad son dos salas del mismo edificio.

#### Cuándo usar varias Regiones

| Motivo | Ejemplo |
|---|---|
| **Recuperación ante desastres** | Copia de la aplicación en otra Región por si una Región entera no está disponible; AWS Elastic Disaster Recovery replica servidores para recuperarlos rápido ([fuente](https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html)) |
| **Continuidad del negocio** | Un banco exige seguir operando aunque falle una Región |
| **Baja latencia para usuarios finales** | Desplegar en Regiones cercanas a cada mercado |
| **Soberanía de los datos** | Guardar los datos de cada país en una Región de ese país o zona económica |

**Criterio de decisión.** Para fallos de un centro de datos, basta con varias zonas en una Región. Para desastres regionales, latencia global o leyes de residencia, varias Regiones. Más Regiones significa más coste y complejidad.

**Ejemplo de negocio.** Una aseguradora opera en España y en Brasil: guarda los datos de cada país en una Región cercana (latencia y normativa) y tiene una copia de los sistemas críticos en una segunda Región europea para recuperarse de un desastre.

**Trampa típica.** Usar varias Regiones para la alta disponibilidad básica, cuando bastan varias zonas.

### Tarea 3.3: cómputo

#### Tipos de instancias de Amazon EC2

Cada tipo de instancia determina el hardware: CPU, memoria, almacenamiento y red. Se agrupan por familias ([fuente](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-types.html)):

| Categoría | Pensada para | Ejemplos de uso de AWS |
|---|---|---|
| **Uso general** (*general purpose*, familia M y T) | Equilibrio entre cómputo, memoria y red | Servidores web, repositorios de código |
| **Optimizadas para cómputo** (*compute optimized*, C) | Procesadores de alto rendimiento | Procesamiento por lotes, transcodificación, servidores de juegos, inferencia de ML |
| **Optimizadas para memoria** (*memory optimized*, R, X, U) | Procesar grandes conjuntos de datos en memoria | Bases de datos en memoria, analítica en tiempo real |
| **Optimizadas para almacenamiento** (*storage optimized*, I, D) | Mucha lectura y escritura secuencial y aleatoria en almacenamiento local | Bases de datos con muchas IOPS, almacenes de datos |
| **Computación acelerada** (*accelerated computing*, P, G, Trn, Inf) | Aceleradores de hardware (GPU, chips de ML) | Entrenamiento de modelos, gráficos |
| **Computación de alto rendimiento** (HPC) | Cargas científicas a gran escala | Simulaciones |

**Ejemplo de negocio.** Una productora de vídeo convierte miles de vídeos al día: instancias optimizadas para cómputo. Un banco carga en memoria todo su catálogo de riesgos para consultarlo al instante: optimizadas para memoria.

**Trampa típica.** Elegir optimizadas para almacenamiento para «guardar muchos datos»: están pensadas para muchas operaciones de E/S rápidas en disco local; para guardar datos se usa S3, EBS o EFS.

**Otras opciones de cómputo de la lista de alcance.**

| Servicio | Qué hace | Fuente |
|---|---|---|
| **AWS Elastic Beanstalk** | El cliente sube su aplicación web y Beanstalk aprovisiona las instancias EC2 o los clústeres EKS, configura el balanceo, la supervisión y el escalado | [Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html) |
| **Amazon Lightsail** | La forma más sencilla de empezar con webs: servidores privados virtuales, contenedores, bases de datos gestionadas y CDN | [Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/what-is-amazon-lightsail.html) |
| **AWS Batch** | Ejecutar cargas de cómputo por lotes sin configurar ni gestionar la infraestructura | [Batch](https://docs.aws.amazon.com/batch/latest/userguide/what-is-batch.html) |

#### Contenedores

| Servicio | Qué hace | Cuándo |
|---|---|---|
| **Amazon ECS** | Orquestador de contenedores totalmente gestionado de AWS ([fuente](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html)) | Desplegar contenedores de forma sencilla, integrada con AWS |
| **Amazon EKS** | Kubernetes gestionado ([fuente](https://docs.aws.amazon.com/eks/latest/userguide/what-is-eks.html)) | El equipo ya usa Kubernetes o quiere portabilidad con otros entornos Kubernetes |
| **Amazon ECR** | Registro gestionado de imágenes de contenedor ([fuente](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html)) | Guardar y versionar las imágenes |

ECS y EKS pueden ejecutar los contenedores en instancias EC2 que gestiona el cliente o en **AWS Fargate**, sin servidores.

**Ejemplo de negocio.** Un equipo que ya usa Kubernetes en su centro de datos migra a EKS para mantener sus herramientas; otro equipo sin experiencia en Kubernetes elige ECS con Fargate.

**Trampa típica.** Confundir ECR (guarda imágenes) con ECS (ejecuta contenedores).

#### Cómputo sin servidor

*Sin servidor* (*serverless*) significa que el cliente no aprovisiona ni gestiona servidores.

| Servicio | Qué hace | Cuándo |
|---|---|---|
| **AWS Lambda** | Ejecuta código en respuesta a eventos y se paga por ejecución | Tareas cortas disparadas por eventos: subir un fichero, una petición a una API |
| **AWS Fargate** | Ejecuta contenedores de ECS o EKS sin aprovisionar, configurar ni escalar clústeres de máquinas virtuales ([fuente](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html)) | Aplicaciones en contenedores sin gestionar instancias |

**Criterio de decisión.** ¿El código ya está empaquetado en contenedores o corre de forma continua? Fargate. ¿Son funciones cortas que reaccionan a eventos? Lambda.

**Ejemplo de negocio.** Una inmobiliaria genera una miniatura cada vez que se sube una foto a S3: Lambda. Su web, empaquetada en contenedores y siempre activa, corre en ECS con Fargate.

**Trampa típica.** Pensar que «sin servidor» significa que no hay servidores: los hay, pero los gestiona AWS.

#### Escalado automático

**Amazon EC2 Auto Scaling** mantiene el número correcto de instancias para la carga: el cliente define grupos de Auto Scaling con un mínimo, un máximo y una capacidad deseada, y el servicio añade o quita instancias ([fuente](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)). Es lo que convierte la [elasticidad](../01-conceptos-nube/README.md#alta-disponibilidad-elasticidad-y-agilidad) en algo automático. Además, si una instancia falla, la sustituye. **AWS Auto Scaling** configura el escalado de varios recursos relacionados a la vez mediante planes de escalado ([fuente](https://docs.aws.amazon.com/autoscaling/plans/userguide/what-is-a-scaling-plan.html)).

**Ejemplo numérico.** Un grupo con mínimo 2, máximo 10. Con poco tráfico funcionan 2 instancias; en un pico, sube a 8; de madrugada vuelve a 2. Se pagan las horas de cada instancia mientras existe.

**Trampa típica.** Pensar que Auto Scaling solo añade instancias: también las quita cuando baja la demanda, y eso es lo que ahorra.

#### Balanceadores de carga

**Elastic Load Balancing** distribuye el tráfico entrante entre varios destinos (instancias, contenedores, direcciones IP) en una o varias zonas, comprueba su salud y **solo envía tráfico a los sanos** ([fuente](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html)).

| Tipo | Capa | Para qué |
|---|---|---|
| **Application Load Balancer** | 7 (aplicación) | Tráfico HTTP/HTTPS con reglas por ruta o dominio |
| **Network Load Balancer** | 4 (transporte) | Millones de peticiones por segundo, TCP/UDP |
| **Gateway Load Balancer** | Red | Desplegar y escalar dispositivos virtuales de terceros, como cortafuegos |

**Ejemplo de negocio.** Una web de reservas pone un Application Load Balancer delante de seis instancias repartidas en tres zonas: si una instancia falla la comprobación de salud, deja de recibir clientes.

**Trampa típica.** Confundir el balanceador (reparte tráfico entre instancias existentes) con Auto Scaling (cambia el número de instancias). Suelen usarse juntos.

### Tarea 3.4: bases de datos

#### Base de datos en EC2 o gestionada

| Opción | El cliente gestiona | Cuándo |
|---|---|---|
| **Base de datos en Amazon EC2** | Sistema operativo, motor, parches, copias, alta disponibilidad | Necesita acceso al sistema operativo, una versión o configuración que el servicio gestionado no ofrece |
| **Base de datos gestionada** (RDS, Aurora, DynamoDB…) | Datos, accesos y configuración; AWS hace copias, parches y recuperación | La mayoría de los casos: menos esfuerzo operativo |

Es el [modelo de responsabilidad compartida](../02-seguridad-cumplimiento/README.md#cómo-cambia-según-el-servicio) aplicado a las bases de datos.

**Ejemplo de negocio.** Un software antiguo exige un parche concreto del sistema operativo del servidor de base de datos: base de datos en EC2. Una startup sin administrador de bases de datos: Amazon RDS.

**Trampa típica.** Elegir EC2 «para tener más control» cuando el escenario pide el **menor esfuerzo operativo**.

#### Bases de datos relacionales

- **Amazon RDS**: base de datos relacional gestionada con los motores IBM Db2, MariaDB, Microsoft SQL Server, MySQL, Oracle Database y PostgreSQL ([fuente](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)).
- **Amazon Aurora**: motor relacional totalmente gestionado de AWS, **compatible con MySQL y PostgreSQL** ([fuente](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html)).

**Criterio de decisión.** Datos con relaciones, SQL y transacciones: relacional. Necesitas Oracle, SQL Server o Db2: RDS. Quieres un motor de AWS compatible con MySQL o PostgreSQL y de alto rendimiento: Aurora.

**Ejemplo de negocio.** El sistema de facturación de una distribuidora, con clientes, pedidos y líneas de pedido relacionados, va a Amazon Aurora compatible con PostgreSQL.

**Trampa típica.** Pensar que Aurora es un servicio aparte de RDS sin relación: se gestiona desde Amazon RDS y su documentación está en la guía de Aurora de RDS.

#### Bases de datos NoSQL

- **Amazon DynamoDB**: base de datos NoSQL **sin servidor**, totalmente gestionada y distribuida, con rendimiento de **milisegundos de un dígito a cualquier escala** ([fuente](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)). Clave-valor y documentos.
- **Amazon DocumentDB** (compatible con MongoDB): base de datos de documentos gestionada ([fuente](https://docs.aws.amazon.com/documentdb/latest/devguide/what-is.html)).
- **Amazon Neptune**: base de datos de **grafos** para datos muy relacionados entre sí ([fuente](https://docs.aws.amazon.com/neptune/latest/userguide/intro.html)).

**Ejemplo de negocio.** Un videojuego móvil guarda el progreso de millones de jugadores y necesita respuestas rápidas en cualquier momento: DynamoDB. Una red social que busca «amigos de mis amigos»: Neptune.

**Trampa típica.** Elegir DynamoDB para informes con uniones complejas entre tablas: eso encaja mejor en una relacional o en un almacén de datos como Amazon Redshift.

#### Bases de datos en memoria

**Amazon ElastiCache** crea y gestiona un almacén de datos o una caché distribuida **en memoria**, con los motores Valkey, Memcached y Redis OSS ([fuente](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html)). Al estar en memoria, responde mucho más rápido que leer del disco; se usa delante de una base de datos para no repetir consultas.

**Ejemplo de negocio.** Una tienda online guarda en ElastiCache el catálogo más consultado y las sesiones de los usuarios; la base de datos recibe muchas menos lecturas.

**Trampa típica.** Usar una caché en memoria como única copia de datos que no se pueden perder: la fuente de verdad suele seguir siendo la base de datos.

#### Migrar bases de datos

- **AWS DMS** migra bases de datos y puede **replicar los cambios en curso** para cortar con muy poca parada.
- **AWS SCT** **convierte el esquema** cuando cambia el motor (por ejemplo, de Oracle a PostgreSQL).

Se estudiaron en el [módulo 01](../01-conceptos-nube/README.md#estrategias-de-migración). Si el motor es el mismo, basta DMS; si cambia, primero SCT y después DMS.

**Ejemplo de negocio.** Una aseguradora pasa de Oracle local a Aurora PostgreSQL: SCT convierte el esquema y DMS copia los datos y replica los cambios hasta el corte.

**Trampa típica.** Pensar que SCT copia los datos: convierte el esquema; los datos los mueve DMS.

### Tarea 3.5: red

#### Componentes de una VPC

Una **Amazon VPC** (*virtual private cloud*) es una red virtual aislada en una Región. Sus piezas ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html)):

```mermaid
flowchart TB
    subgraph R["🗺️ <b>Región</b>"]
        subgraph V["🔒 <b>VPC</b><br/>red privada aislada"]
            subgraph Z1["🏢 <b>Zona de disponibilidad A</b>"]
                PUB["🌐 <b>Subred pública</b><br/>ruta al internet gateway"]
                PRI["🔐 <b>Subred privada</b><br/>sin ruta directa a internet"]
            end
            RT["🧭 <b>Tabla de rutas</b>"]
            NAT["↗️ <b>NAT gateway</b><br/>salida a internet de la privada"]
        end
        IGW["🚪 <b>Internet gateway</b>"]
    end
    PUB --> IGW
    PRI --> NAT
    NAT --> IGW
    class PUB,PRI dato
    class RT,NAT,IGW servicio
```

```nodos
R:
  concepto: region
V:
  concepto: amazon-vpc
Z1:
  concepto: zona-de-disponibilidad
PUB:
  concepto: subred
PRI:
  titulo: Subred privada
  texto: No tiene una ruta directa a un internet gateway. Sus recursos necesitan un dispositivo NAT para salir a internet, y desde internet no se puede iniciar una conexión con ellos.
  enlaces: [{texto: "Subredes", url: "https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html"}]
RT:
  titulo: Tabla de rutas
  texto: Cada ruta indica el destino (un rango de direcciones) y el objetivo por el que sale el tráfico (un gateway, una interfaz o una conexión).
  enlaces: [{texto: "Tablas de rutas", url: "https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Route_Tables.html"}]
NAT:
  concepto: nat-gateway
IGW:
  concepto: internet-gateway
```

| Componente | Función |
|---|---|
| **Subred** (*subnet*) | Rango de direcciones de la VPC en **una** zona de disponibilidad |
| **Subred pública** | Tiene una ruta directa a un internet gateway |
| **Subred privada** | No la tiene; para salir a internet necesita un dispositivo NAT ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)) |
| **Tabla de rutas** | Dice por dónde sale el tráfico según su destino |
| **Internet gateway** | Conecta la VPC con internet |
| **NAT gateway** | Permite que las instancias de una subred privada inicien conexiones hacia fuera, sin que desde fuera se pueda iniciar una conexión con ellas ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html)) |

Cada Región tiene una **VPC por defecto**, ya preparada, con una subred pública en cada zona.

**Ejemplo de negocio.** Una web pone los servidores web en subredes públicas y la base de datos en subredes privadas; la base de datos sale a internet para descargar parches a través de un NAT gateway, pero nadie desde internet puede conectarse a ella.

**Trampa típica.** Pensar que una subred abarca varias zonas de disponibilidad: cada subred está en una sola.

#### Seguridad en una VPC

| Control | Nivel | Estado | Fuente |
|---|---|---|---|
| **Grupo de seguridad** | Instancia (interfaz de red) | **Con estado** (*stateful*): si se permite una petición, su respuesta se permite automáticamente | [Grupos de seguridad](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) |
| **Lista de control de acceso de red** (ACL de red) | Subred | **Sin estado** (*stateless*): las respuestas deben permitirse con su propia regla | [ACL de red](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) |
| **Amazon Inspector** | Cargas | Detecta exposición de red no deseada y vulnerabilidades | [Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html) |

**Criterio de decisión.** Para controlar qué tráfico llega a cada instancia, grupos de seguridad. Para una barrera adicional a nivel de subred (por ejemplo, bloquear un rango de direcciones), ACL de red. Para saber qué está expuesto sin querer, Inspector.

**Ejemplo de negocio.** Un grupo de seguridad permite solo HTTPS a los servidores web; la ACL de red de la subred bloquea un rango de direcciones que estaba atacando; Inspector avisa de que una instancia de pruebas tenía el puerto 22 accesible desde internet.

**Trampa típica.** Confundir cuál tiene estado. Regla para recordar: el **grupo** de seguridad «recuerda» la conversación; la **ACL** no.

#### Amazon Route 53

**Amazon Route 53** es un servicio de **DNS** (sistema de nombres de dominio) de alta disponibilidad con tres funciones que se pueden combinar: **registro de dominios**, **enrutamiento DNS** y **comprobaciones de estado** ([fuente](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html)). El DNS traduce un nombre como `www.ejemplo.com` a la dirección del recurso.

**Ejemplo de negocio.** Una academia registra su dominio en Route 53, lo dirige al balanceador de su web y configura una comprobación de estado para enviar a los usuarios a una página de mantenimiento si la web principal cae.

**Trampa típica.** Confundir Route 53 (resuelve nombres y enruta) con CloudFront (entrega contenido en caché desde el borde).

#### Conectar con AWS

| Opción | Qué es | Cuándo |
|---|---|---|
| **AWS Site-to-Site VPN** | Conexión cifrada entre la red local y la VPC **a través de internet** ([fuente](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)) | Rápida de montar y barata |
| **AWS Client VPN** | VPN gestionada para que **personas** se conecten desde cualquier lugar con un cliente OpenVPN ([fuente](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/what-is.html)) | Teletrabajo |
| **AWS Direct Connect** | Enlace **dedicado** por fibra entre la red del cliente y una ubicación de Direct Connect, **sin pasar por internet** ([fuente](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)) | Rendimiento constante, gran volumen de datos |
| **AWS Transit Gateway** | Centro de tránsito que interconecta muchas VPC y redes locales ([fuente](https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html)) | Muchas VPC y oficinas |
| **AWS PrivateLink** | Conecta la VPC con servicios de forma privada, sin internet gateway ni NAT ([fuente](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)) | Consumir un servicio sin exponer tráfico a internet |

**Ejemplo de negocio.** Una cadena de supermercados conecta su sede con AWS por Direct Connect para mover cada noche varios terabytes de ventas, y mantiene una Site-to-Site VPN como respaldo. Los empleados en casa entran con Client VPN.

**Trampa típica.** Pensar que Direct Connect está cifrado por ser privado, o que una VPN es dedicada. La VPN va **cifrada sobre internet**; Direct Connect es **dedicado y no pasa por internet**.

### Tarea 3.6: almacenamiento

#### Almacenamiento de objetos

**Amazon S3** guarda **objetos** (un fichero y sus metadatos) en *buckets*, con acceso por HTTPS. Diseñado para una durabilidad de 99,999999999 % (once nueves) ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)). Usos típicos: copias de seguridad, archivos, lagos de datos, contenido de webs estáticas, imágenes y vídeos de aplicaciones.

**Ejemplo de negocio.** Una inmobiliaria guarda las fotos de sus pisos en S3 y la web las sirve a través de CloudFront.

**Trampa típica.** Usar S3 como disco de un sistema operativo o de una base de datos: para eso hace falta almacenamiento de bloques (EBS).

#### Clases de almacenamiento de S3

Cada objeto tiene una clase de almacenamiento. Las principales ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html)):

| Clase | Acceso previsto | Zonas | Duración mínima |
|---|---|---|---|
| **S3 Standard** | Frecuente (más de una vez al mes), milisegundos | ≥ 3 | Ninguna |
| **S3 Intelligent-Tiering** | Patrón desconocido o cambiante; mueve los objetos de nivel automáticamente | ≥ 3 | Ninguna |
| **S3 Express One Zone** | Latencia de milisegundos de un dígito, en una zona | 1 | Ninguna |
| **S3 Standard-IA** | Infrecuente (una vez al mes), milisegundos | ≥ 3 | 30 días |
| **S3 One Zone-IA** | Infrecuente y **recreable**; más barata, pero se pierde si se destruye la zona | 1 | 30 días |
| **S3 Glacier Instant Retrieval** | Archivo que se consulta una vez al trimestre, en milisegundos | ≥ 3 | 90 días |
| **S3 Glacier Flexible Retrieval** | Archivo consultado una vez al año; recuperación en minutos u horas | ≥ 3 | 90 días |
| **S3 Glacier Deep Archive** | Archivo consultado menos de una vez al año; recuperación en horas | ≥ 3 | 180 días |

Las clases infrecuentes y de archivo cobran además por GB recuperado; en Flexible Retrieval y Deep Archive hay que **restaurar** el objeto antes de leerlo.

> **Nombres vigentes.** La guía cita «Amazon S3 Glacier». Hoy son las **clases Glacier de S3** de la tabla. El servicio original de Amazon Glacier con bóvedas (*vaults*) y su API propia **no admite clientes nuevos** ([fuente](https://docs.aws.amazon.com/amazonglacier/latest/dev/introduction.html)).

**Ejemplo numérico.** Un despacho de abogados guarda 10 TB de expedientes cerrados que debe conservar 10 años y casi nunca consulta: S3 Glacier Deep Archive. Si los consultara una vez al trimestre y necesitara verlos al instante: Glacier Instant Retrieval. Si borra un objeto de Deep Archive a los 60 días, paga igualmente los 180 días mínimos.

**Trampa típica.** Elegir One Zone-IA para la única copia de datos que no se pueden recrear: hay que usar Standard-IA.

#### Almacenamiento de bloques

| Opción | Qué es | Persistencia |
|---|---|---|
| **Amazon EBS** | Volúmenes de bloques escalables para instancias EC2; se pueden hacer instantáneas ([fuente](https://docs.aws.amazon.com/ebs/latest/userguide/what-is-ebs.html)) | Persiste aunque se pare la instancia |
| **Almacén de instancia** (*instance store*) | Disco **temporal** físicamente conectado al anfitrión ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html)) | Datos temporales: búferes, cachés, datos de trabajo |

**Ejemplo de negocio.** El disco de la base de datos de una instancia EC2 va en un volumen EBS. Un proceso de renderizado usa el almacén de instancia para ficheros intermedios que puede volver a generar.

**Trampa típica.** Guardar datos importantes en el almacén de instancia: es temporal.

#### Servicios de archivos

| Servicio | Qué es | Cuándo |
|---|---|---|
| **Amazon EFS** | Sistema de archivos **compartido**, sin servidor y elástico, que crece y decrece solo ([fuente](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)) | Varias instancias Linux comparten ficheros |
| **Amazon FSx for Windows File Server** | Servidores de ficheros Windows gestionados ([fuente](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html)) | Aplicaciones Windows que necesitan carpetas compartidas |
| **Amazon FSx for Lustre** | Sistema de archivos de alto rendimiento ([fuente](https://docs.aws.amazon.com/fsx/latest/LustreGuide/what-is.html)) | ML, HPC, vídeo, modelos financieros |

Amazon FSx tiene otras variantes para otros sistemas de archivos conocidos.

**Ejemplo de negocio.** Diez servidores web Linux que deben ver las mismas imágenes subidas por los usuarios: EFS. Un despacho que migra sus carpetas compartidas de Windows: FSx for Windows File Server.

**Trampa típica.** Elegir EBS para compartir ficheros entre muchas instancias: un sistema de archivos compartido es EFS o FSx.

#### Almacenamiento híbrido con caché

**AWS Storage Gateway** conecta un dispositivo de software en las instalaciones del cliente con el almacenamiento en la nube. Ofrece soluciones de ficheros (S3 File Gateway), de volúmenes (Volume Gateway) y de cintas (Tape Gateway) ([fuente](https://docs.aws.amazon.com/storagegateway/latest/vgw/WhatIsStorageGateway.html)). Mantiene una **caché local** de los datos usados con frecuencia para acceder rápido, mientras los datos completos están en AWS.

> **Disponibilidad.** Amazon FSx File Gateway **no admite clientes nuevos** ([fuente](https://docs.aws.amazon.com/filegateway/latest/filefsxw/what-is-file-fsxw.html)). Para proyectos nuevos se usan los otros tipos de gateway.

**Ejemplo de negocio.** Un estudio de arquitectura sigue trabajando con una carpeta de red local, pero los ficheros se guardan en S3 a través de S3 File Gateway; los proyectos en curso están en la caché local y abren al instante. Otra empresa sustituye sus cintas físicas de copia por Tape Gateway.

**Trampa típica.** Pensar que Storage Gateway sirve para migrar una vez y desaparecer: es para un uso **híbrido continuo**. Para una migración de datos puntual hay otros servicios de transferencia.

#### Políticas de ciclo de vida

Una **configuración de ciclo de vida** de S3 aplica reglas automáticas a los objetos ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)):

- **Transiciones**: pasar los objetos a otra clase pasado un tiempo (por ejemplo, a Standard-IA a los 30 días y a Glacier Flexible Retrieval al año).
- **Expiraciones**: borrar los objetos pasado un tiempo (por ejemplo, al terminar el plazo legal).

```mermaid
flowchart LR
    A["📄 <b>S3 Standard</b><br/>días 0-30"] --> B["🗂️ <b>S3 Standard-IA</b><br/>días 30-365"]
    B --> C["🧊 <b>S3 Glacier Flexible Retrieval</b><br/>años 1-7"]
    C --> D["🗑️ <b>Expiración</b><br/>borrado a los 7 años"]
    class A,B,C servicio
    class D accion
```

```nodos
A:
  concepto: clases-de-almacenamiento-s3
B:
  titulo: S3 Standard-IA
  texto: Acceso infrecuente en milisegundos, en al menos tres zonas, con duración mínima de 30 días y cargo por GB recuperado.
  enlaces: [{texto: "Clases de almacenamiento", url: "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html"}]
C:
  titulo: S3 Glacier Flexible Retrieval
  texto: Archivo consultado una vez al año, con recuperación en minutos u horas tras restaurar el objeto; duración mínima de 90 días.
  enlaces: [{texto: "Clases de almacenamiento", url: "https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html"}]
D:
  concepto: ciclo-de-vida-s3
```

**Ejemplo de negocio.** Una gestoría guarda facturas escaneadas: se consultan el primer mes, casi nunca después, y la ley obliga a guardarlas siete años. Una regla de ciclo de vida las mueve solas y las borra al final, sin trabajo manual.

**Trampa típica.** Mover a Glacier datos que se consultan a diario: las recuperaciones cuestan y tardan.

#### AWS Backup

**AWS Backup** centraliza y automatiza la protección de datos de los servicios de AWS, en la nube y en las instalaciones: el cliente define **planes de copia** (frecuencia, retención) y vigila la actividad en un solo sitio ([fuente](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)).

**Criterio de decisión.** Copias programadas y centralizadas de muchos recursos (EBS, RDS, DynamoDB, EFS…): AWS Backup. Recuperar servidores completos en otra Región en minutos tras un desastre: AWS Elastic Disaster Recovery. Mover objetos de S3 a clases más baratas: ciclo de vida.

**Ejemplo de negocio.** Una empresa con 40 bases de datos y 200 volúmenes crea un plan de AWS Backup: copia diaria, retención de 35 días y copia mensual guardada un año.

**Trampa típica.** Confundir copia de seguridad con alta disponibilidad: la copia permite recuperar datos; la alta disponibilidad evita la parada.

### Tarea 3.7: IA, aprendizaje automático y analítica

#### Servicios de IA y aprendizaje automático

| Servicio | Tarea | Fuente |
|---|---|---|
| **Amazon SageMaker AI** (antes Amazon SageMaker) | Crear, entrenar y desplegar modelos de ML propios con infraestructura gestionada | [SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html) |
| **Amazon Lex** | Interfaces conversacionales (chatbots) de voz y texto | [Lex](https://docs.aws.amazon.com/lexv2/latest/dg/what-is.html) |
| **Amazon Comprehend** | Procesamiento del lenguaje natural: entidades, frases clave, idioma, sentimiento | [Comprehend](https://docs.aws.amazon.com/comprehend/latest/dg/what-is.html) |
| **Amazon Polly** | Convertir texto en voz | [Polly](https://docs.aws.amazon.com/polly/latest/dg/what-is.html) |
| **Amazon Transcribe** | Convertir voz en texto | [Transcribe](https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html) |
| **Amazon Translate** | Traducir texto | [Translate](https://docs.aws.amazon.com/translate/latest/dg/what-is.html) |
| **Amazon Rekognition** | Analizar imágenes y vídeo | [Rekognition](https://docs.aws.amazon.com/rekognition/latest/dg/what-is.html) |
| **Amazon Textract** | Extraer texto y datos de documentos | [Textract](https://docs.aws.amazon.com/textract/latest/dg/what-is.html) |
| **Amazon Q** | Asistentes de IA generativa; Amazon Q Developer ayuda a programar | [Q Developer](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/what-is.html) |

> **Nombres vigentes.** **Amazon Q Business no admite clientes nuevos** y AWS remite a AWS Quick ([fuente](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/what-is.html)). Los complementos de Amazon Q Developer para entornos de desarrollo dejan de tener soporte el 30 de abril de 2027 y AWS remite a Kiro ([fuente](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/what-is.html)).

**Criterio de decisión.** Si un servicio de IA ya hace la tarea (traducir, transcribir, reconocer imágenes), úsalo: no hace falta saber de ML. Si necesitas un modelo propio con tus datos, SageMaker AI.

**Ejemplo de negocio.** Un centro de atención al cliente transcribe las llamadas con Transcribe, analiza el sentimiento con Comprehend y atiende las preguntas frecuentes con un bot de Lex.

**Trampa típica.** Elegir SageMaker AI para traducir textos: Translate lo hace sin entrenar nada.

#### Servicios de analítica

| Servicio | Qué hace | Fuente |
|---|---|---|
| **Amazon Athena** | Consultas SQL interactivas directamente sobre datos en S3, sin servidor | [Athena](https://docs.aws.amazon.com/athena/latest/ug/what-is.html) |
| **Amazon Kinesis** (Kinesis Data Streams) | Recoger y procesar flujos de datos en tiempo real | [Kinesis](https://docs.aws.amazon.com/streams/latest/dev/introduction.html) |
| **AWS Glue** | Integración de datos sin servidor: descubrir, preparar, mover e integrar datos (ETL y catálogo) | [Glue](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html) |
| **AWS Quick** (en la guía, «Amazon Quick») | Servicio con IA para analizar datos, automatizar tareas e investigar; incluye **AWS Quick Sight** (paneles e inteligencia de negocio), evolución de Amazon QuickSight | [Quick](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html) |
| **Amazon Redshift** | Almacén de datos (*data warehouse*) gestionado a escala de petabytes | [Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html) |
| **Amazon EMR** | Clústeres gestionados de *big data* con Apache Hadoop y Spark | [EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-what-is-emr.html) |
| **Amazon OpenSearch Service** | Búsqueda y análisis de registros con clústeres OpenSearch gestionados | [OpenSearch](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html) |

**Criterio de decisión.** Preguntar con SQL a ficheros en S3 sin cargar nada: Athena. Datos que llegan sin parar (clics, sensores): Kinesis. Preparar y transformar datos: Glue. Paneles para dirección: Quick Sight. Almacén de datos para informes sobre años de ventas: Redshift.

**Ejemplo de negocio.** Una cadena de tiendas recibe las ventas en tiempo real con Kinesis, las guarda en S3, Glue las cataloga y limpia, los analistas las consultan con Athena y la dirección ve los paneles en Quick Sight.

**Trampa típica.** Confundir Athena (consulta datos en S3 sin servidor) con Redshift (almacén de datos donde se cargan los datos para analizarlos).

### Tarea 3.8: otras categorías

#### Mensajes y notificaciones

| Servicio | Modelo | Cuándo |
|---|---|---|
| **Amazon SNS** | Publicar/suscribir: un mensaje a un *topic* llega a todos los suscriptores (colas, funciones, correo, SMS…) ([fuente](https://docs.aws.amazon.com/sns/latest/dg/welcome.html)) | Avisar a muchos a la vez; alertas y notificaciones |
| **Amazon SQS** | Cola duradera que **desacopla** componentes: uno deja mensajes y otro los procesa a su ritmo ([fuente](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)) | Absorber picos; que un fallo no pierda pedidos |
| **Amazon EventBridge** | Bus de eventos sin servidor para arquitecturas dirigidas por eventos ([fuente](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html)) | Reaccionar a eventos de AWS, de aplicaciones propias o de SaaS |
| **AWS Step Functions** | Flujos de trabajo con pasos (máquinas de estado) ([fuente](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)) | Coordinar varios pasos en orden |

Para **alertas de supervisión**, una alarma de Amazon CloudWatch envía la notificación a un *topic* de SNS.

**Ejemplo de negocio.** Una tienda online deja cada pedido en una cola SQS; el almacén los procesa a su ritmo aunque llegue un pico. Cuando se envía un pedido, SNS avisa a la vez al cliente por correo y al sistema de facturación.

**Trampa típica.** Confundir SNS (empuja un mensaje a muchos suscriptores) con SQS (guarda mensajes para que un consumidor los recoja).

#### Aplicaciones de negocio

| Servicio | Qué hace | Fuente |
|---|---|---|
| **Amazon Connect** | Centro de contacto en la nube. Hoy el producto de centro de contacto se llama **Amazon Connect Customer**, y «Amazon Connect» agrupa soluciones de IA para varias funciones de negocio | [Connect](https://docs.aws.amazon.com/connect/latest/adminguide/what-is-amazon-connect.html) |
| **Amazon SES** | Enviar y recibir correo electrónico con direcciones y dominios propios | [SES](https://docs.aws.amazon.com/ses/latest/dg/Welcome.html) |

**Ejemplo de negocio.** Una aseguradora monta su centro de atención telefónica con Amazon Connect y envía las pólizas y los recordatorios de pago por correo con Amazon SES.

**Trampa típica.** Elegir SNS para campañas de correo con dominio propio: el servicio de correo es SES.

#### Asistencia y soporte

| Opción | Qué ofrece |
|---|---|
| **AWS Support** (planes de soporte) | Soporte técnico de AWS según el plan; el plan Basic incluye respuestas sobre cuenta y facturación. Se estudia en el [módulo 04](../04-facturacion-soporte/README.md#planes-de-soporte) ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)) |
| **AWS re:Post** | Comunidad de preguntas y respuestas y Knowledge Center ([re:Post](https://repost.aws/)) |
| **AWS Professional Services** | Equipo de expertos de AWS que ayuda en proyectos de transformación ([página](https://aws.amazon.com/professional-services/)) |
| **AWS Partner Network** | Empresas socias de AWS (consultoras e integradores) ([página](https://aws.amazon.com/partners/)) |
| **AWS Managed Services** | Operación continua de la infraestructura de AWS del cliente ([fuente](https://docs.aws.amazon.com/managedservices/latest/userguide/what-is-ams.html)) |

> **Cambios en curso.** AWS retira los planes Developer, Business y Enterprise On-Ramp el 1 de enero de 2027; los planes vigentes son Basic, Business Support+, Enterprise Support y Unified Operations ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)). AWS Managed Services anuncia el fin del soporte de AMS Advanced el 30 de junio de 2027.

**Criterio de decisión.** Una duda técnica puntual: re:Post o un caso de soporte según el plan. Un proyecto grande de migración: Professional Services o un socio de la Partner Network. Externalizar la operación diaria: Managed Services o un socio.

**Ejemplo de negocio.** Una mutua sin experiencia en la nube contrata a un socio de la AWS Partner Network para la migración y usa re:Post para dudas del día a día.

**Trampa típica.** Pensar que el plan Basic incluye soporte técnico por casos: cubre cuenta, facturación y aumentos de cuotas.

#### Herramientas para desarrolladores

| Servicio | Para qué | Fuente |
|---|---|---|
| **AWS CLI** | Usar AWS desde la terminal | [CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html) |
| **AWS CodeBuild** | Compilar, ejecutar pruebas y generar artefactos, sin servidores de compilación propios | [CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/welcome.html) |
| **AWS CodePipeline** | Entrega continua: modelar y automatizar los pasos para publicar el software | [CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html) |
| **AWS X-Ray** | Recoger datos de las peticiones para ver por dónde pasan y dónde fallan o se retrasan (depuración) | [X-Ray](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html) |
| **AWS CloudShell** | Terminal en el navegador con credenciales ya cargadas, sin coste adicional | [CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) |

> **Disponibilidad.** **AWS Cloud9 no admite clientes nuevos**; AWS remite a CloudShell o a los kits de herramientas para IDE ([fuente](https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html)).

**Ejemplo de negocio.** Cada vez que un desarrollador sube código, CodePipeline lanza CodeBuild para compilar y probar, y despliega si todo va bien. Cuando una petición tarda demasiado, X-Ray muestra qué servicio la frena.

**Trampa típica.** Confundir X-Ray (sigue peticiones para depurar) con CloudTrail (audita llamadas a la API).

#### Escritorios y aplicaciones virtuales

| Servicio | Qué muestra al usuario | Fuente |
|---|---|---|
| **Amazon WorkSpaces** | Escritorios virtuales completos (Windows o Linux) | [WorkSpaces](https://docs.aws.amazon.com/workspaces/latest/adminguide/amazon-workspaces.html) |
| **Amazon WorkSpaces Applications** (en la guía, «Amazon AppStream 2.0») | Aplicaciones de escritorio por *streaming*, sin el escritorio entero | [WorkSpaces Applications](https://docs.aws.amazon.com/appstream2/latest/developerguide/what-is-appstream.html) |
| **Amazon WorkSpaces Secure Browser** | Un navegador seguro para acceder a sitios web y aplicaciones internas | [Secure Browser](https://docs.aws.amazon.com/workspaces-web/latest/adminguide/) |

**Ejemplo de negocio.** Una gestoría da a 50 empleados en teletrabajo un escritorio de WorkSpaces; una universidad publica un programa de diseño con WorkSpaces Applications para que los alumnos lo usen desde cualquier portátil.

**Trampa típica.** Elegir WorkSpaces cuando solo hace falta una aplicación: WorkSpaces Applications la entrega sin el escritorio completo.

#### Frontend web y móvil

**AWS Amplify** reúne en una cuenta el alojamiento, una base de datos y el inicio de sesión para desplegar aplicaciones web y móviles desde la terminal o desde Git, con vistas previas de cada cambio ([fuente](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html)). Para APIs, **Amazon API Gateway** crea y protege APIs REST, HTTP y WebSocket ([fuente](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)).

**Ejemplo de negocio.** Una startup publica su web en React y su app móvil con Amplify, con usuarios que inician sesión y datos en la nube, sin montar servidores.

**Trampa típica.** Elegir Amazon EC2 con todo configurado a mano para una web sencilla con el menor esfuerzo: Amplify (o Amazon Lightsail para un servidor sencillo) lo resuelve con mucho menos trabajo.

#### Internet de las cosas

**AWS IoT Core** conecta los dispositivos IoT con la nube y con otros servicios de AWS, y ofrece software para los dispositivos ([fuente](https://docs.aws.amazon.com/iot/latest/developerguide/what-is-aws-iot.html)).

**Ejemplo de negocio.** Una empresa de frigoríficos industriales recibe en IoT Core la temperatura de miles de equipos y dispara una alerta si alguno se calienta.

**Trampa típica.** Pensar que Kinesis gestiona los dispositivos: procesa flujos de datos, pero la conexión y gestión de los dispositivos es de IoT Core.

## Puntos clave para el examen

- Consola para lo puntual; CLI, SDK e IaC (CloudFormation) para lo repetible. Modelos: nube, híbrido (con Outposts, Direct Connect, VPN, Storage Gateway) y local.
- Varias zonas = alta disponibilidad (no comparten puntos únicos de fallo). Varias Regiones = desastres, continuidad, latencia global y soberanía de los datos.
- EC2: uso general, cómputo, memoria, almacenamiento, aceleradas. Contenedores: ECS, EKS (Kubernetes), ECR (imágenes). Sin servidor: Lambda (funciones) y Fargate (contenedores).
- Auto Scaling cambia el número de instancias (elasticidad); el balanceador reparte el tráfico entre las sanas.
- RDS y Aurora (relacionales), DynamoDB (NoSQL sin servidor), ElastiCache (memoria), Neptune (grafos), DocumentDB (documentos). DMS migra; SCT convierte esquemas.
- VPC: subredes públicas y privadas, internet gateway, NAT gateway, tablas de rutas. Grupo de seguridad con estado; ACL de red sin estado.
- Route 53: DNS, dominios y comprobaciones de estado. VPN cifrada por internet; Direct Connect dedicado.
- S3 (objetos) y sus clases; EBS (bloques persistentes) e instance store (temporal); EFS y FSx (archivos); Storage Gateway (híbrido con caché); ciclo de vida; AWS Backup.
- SageMaker AI para modelos propios; servicios de IA listos para usar. Athena, Kinesis, Glue, Quick, Redshift, EMR, OpenSearch.
- SNS (difundir), SQS (cola), EventBridge (eventos), Step Functions (flujos); Connect y SES; WorkSpaces y sus variantes; Amplify; IoT Core.

## Referencias

- AWS, [tipos de computación en la nube](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/types-of-cloud-computing.html) y [Regiones y zonas de disponibilidad](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/).
- AWS, [tipos de instancias de EC2](https://docs.aws.amazon.com/ec2/latest/instancetypes/instance-types.html), [EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html) y [Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html).
- AWS, [cómo funciona Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html), [Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/Welcome.html) y [Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html).
- AWS, [clases de almacenamiento de S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html), [ciclo de vida](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) y [AWS Backup](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html).
- AWS, [SageMaker AI](https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html), [Athena](https://docs.aws.amazon.com/athena/latest/ug/what-is.html), [AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html), [SNS](https://docs.aws.amazon.com/sns/latest/dg/welcome.html) y [SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html).
