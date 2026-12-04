# Seguridad y cumplimiento

Este módulo desarrolla el segundo dominio del examen, el **30 %** del contenido puntuable y el segundo más pesado: quién responde de qué en la nube, cómo se demuestra el cumplimiento normativo, cómo se gestionan las identidades y los accesos, y qué servicios y recursos de seguridad ofrece AWS. Toda la documentación citada se consultó el 4 de diciembre de 2026.

## Objetivos de aprendizaje

- **Task 2.1.** Entender el modelo de responsabilidad compartida de AWS.
- **Task 2.2.** Entender los conceptos de seguridad, gobierno y cumplimiento de la nube de AWS.
- **Task 2.3.** Identificar las capacidades de gestión de accesos de AWS.
- **Task 2.4.** Identificar los componentes y los recursos de seguridad.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 2.1.1 | Componentes del modelo de responsabilidad compartida | [Los dos lados del modelo](#los-dos-lados-del-modelo) |
| 2.1.2 | Responsabilidades del cliente | [Responsabilidades del cliente](#responsabilidades-del-cliente) |
| 2.1.3 | Responsabilidades de AWS | [Responsabilidades de AWS](#responsabilidades-de-aws) |
| 2.1.4 | Responsabilidades compartidas | [Controles compartidos](#controles-compartidos) |
| 2.1.5 | Cómo cambian las responsabilidades según el servicio | [Cómo cambia según el servicio](#cómo-cambia-según-el-servicio) |
| 2.2.1 | Dónde encontrar información de cumplimiento | [Información de cumplimiento: AWS Artifact](#información-de-cumplimiento-aws-artifact) |
| 2.2.2 | Cumplimiento según el país o el sector | [Cumplimiento según el país o el sector](#cumplimiento-según-el-país-o-el-sector) |
| 2.2.3 | Cómo protegen sus recursos los clientes | [Proteger los recursos](#proteger-los-recursos) |
| 2.2.4 | Opciones de cifrado | [Cifrado en tránsito y en reposo](#cifrado-en-tránsito-y-en-reposo) |
| 2.2.5 | Servicios de gobierno y cumplimiento | [Supervisar, auditar e informar](#supervisar-auditar-e-informar) |
| 2.2.6 | Requisitos de cumplimiento que varían entre servicios | [El cumplimiento varía por servicio](#el-cumplimiento-varía-por-servicio) |
| 2.3.1 | Claves de acceso, políticas de contraseñas y almacén de credenciales | [Credenciales y dónde guardarlas](#credenciales-y-dónde-guardarlas) |
| 2.3.2 | Métodos de autenticación | [Métodos de autenticación](#métodos-de-autenticación) |
| 2.3.3 | Grupos, usuarios y políticas con privilegio mínimo | [Usuarios, grupos y políticas](#usuarios-grupos-y-políticas) |
| 2.3.4 | Tareas que solo puede hacer el usuario raíz | [Tareas exclusivas del usuario raíz](#tareas-exclusivas-del-usuario-raíz) |
| 2.3.5 | Cómo proteger el usuario raíz | [Proteger el usuario raíz](#proteger-el-usuario-raíz) |
| 2.3.6 | Tipos de gestión de identidades | [Tipos de gestión de identidades](#tipos-de-gestión-de-identidades) |
| 2.4.1 | Funciones y servicios de seguridad | [Servicios de seguridad de red y de amenazas](#servicios-de-seguridad-de-red-y-de-amenazas) |
| 2.4.2 | Productos de seguridad de terceros en AWS Marketplace | [Productos de terceros: AWS Marketplace](#productos-de-terceros-aws-marketplace) |
| 2.4.3 | Dónde encontrar información de seguridad | [Dónde informarse sobre seguridad](#dónde-informarse-sobre-seguridad) |
| 2.4.4 | Servicios para identificar problemas de seguridad | [Detectar problemas: AWS Trusted Advisor](#detectar-problemas-aws-trusted-advisor) |

## Teoría

### Tarea 2.1: modelo de responsabilidad compartida

#### Los dos lados del modelo

En la nube, la seguridad y el cumplimiento son una **responsabilidad compartida** entre AWS y el cliente. AWS lo resume en dos expresiones que el examen usa literalmente ([modelo de responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/)):

- **Seguridad *de* la nube** (*security of the cloud*): la responsabilidad de AWS. Proteger la infraestructura que ejecuta todos sus servicios: hardware, software, red e instalaciones.
- **Seguridad *en* la nube** (*security in the cloud*): la responsabilidad del cliente. Depende de los servicios que elija y abarca sus datos, sus identidades y la configuración que hace.

```mermaid
flowchart TB
    subgraph M["🤝 <b>Modelo de responsabilidad compartida</b>"]
        subgraph C["👤 <b>Cliente: seguridad EN la nube</b>"]
            C1["🗂️ <b>Datos</b><br/>clasificación y cifrado"]
            C2["🔑 <b>Identidades y permisos</b><br/>IAM"]
            C3["🧱 <b>Sistema operativo invitado</b><br/>parches, si usa Amazon EC2"]
            C4["🛡️ <b>Red y cortafuegos</b><br/>grupos de seguridad"]
        end
        subgraph A["☁️ <b>AWS: seguridad DE la nube</b>"]
            A1["⚙️ <b>Software</b><br/>cómputo, almacenamiento, bases de datos, red"]
            A2["🖥️ <b>Hardware e infraestructura global</b><br/>Regiones, zonas, ubicaciones de borde"]
            A3["🏢 <b>Instalaciones</b><br/>seguridad física y del entorno"]
        end
    end
    class C1 dato
    class C2,C3,C4 accion
    class A1,A2,A3 servicio
```

```nodos
M:
  concepto: responsabilidad-compartida
C:
  concepto: seguridad-en-la-nube
A:
  concepto: seguridad-de-la-nube
C1:
  titulo: Datos del cliente
  texto: El cliente gestiona sus datos, incluidas las opciones de cifrado, y clasifica sus activos, también en servicios abstractos como Amazon S3.
  seccion: 02-seguridad-cumplimiento/teoria#responsabilidades-del-cliente
C2:
  concepto: aws-iam
C3:
  titulo: Sistema operativo invitado
  texto: En Amazon EC2 el cliente gestiona el sistema operativo invitado, incluidos sus parches de seguridad, y el software que instala.
  seccion: 02-seguridad-cumplimiento/teoria#cómo-cambia-según-el-servicio
C4:
  concepto: grupo-de-seguridad
A1:
  titulo: Software de los servicios
  texto: AWS protege el software que ejecuta sus servicios de cómputo, almacenamiento, bases de datos y red.
A2:
  concepto: region
A3:
  titulo: Instalaciones
  texto: Los controles físicos y del entorno son controles heredados - el cliente los hereda por completo de AWS.
  seccion: 02-seguridad-cumplimiento/teoria#controles-compartidos
```

**Criterio de decisión.**

| Pregunta del escenario | Responde |
|---|---|
| ¿Quién protege los centros de datos, el hardware y la red global? | AWS |
| ¿Quién decide quién accede a los datos y si se cifran? | El cliente |
| ¿Quién aplica los parches al sistema operativo de una instancia de Amazon EC2? | El cliente |
| ¿Quién aplica los parches al motor de una base de datos de Amazon RDS? | AWS |

**Ejemplo de negocio.** Una mutua de salud sube sus informes a Amazon S3. AWS protege los discos, los servidores y los edificios; la mutua decide quién puede leer los informes, activa el cifrado que necesite y revisa sus permisos.

**Trampa típica.** Pensar que «está en AWS, luego AWS lo protege todo». AWS no configura tus permisos ni clasifica tus datos.

#### Responsabilidades del cliente

Lo que hace el cliente depende del servicio. AWS lo describe así ([fuente](https://aws.amazon.com/compliance/shared-responsibility-model/)):

- En un servicio de infraestructura como **Amazon EC2** (IaaS), el cliente hace «toda la configuración y gestión de seguridad necesaria»: el **sistema operativo invitado** (actualizaciones y parches de seguridad), el software que instala y la configuración del cortafuegos que proporciona AWS, el **grupo de seguridad** (*security group*).
- En los servicios abstractos como **Amazon S3** y **Amazon DynamoDB**, AWS opera la infraestructura, el sistema operativo y la plataforma; el cliente gestiona sus **datos** (también las opciones de cifrado), **clasifica sus activos** y usa **IAM** para dar los permisos adecuados.

En todos los casos son del cliente: sus datos, las identidades y los permisos, la configuración de los servicios que usa y el cumplimiento de las leyes que le afectan.

**Ejemplo de negocio.** Una academia en línea deja público por error un *bucket* de S3 con los datos de sus alumnos. Es un fallo de configuración del cliente, no de AWS.

**Trampa típica.** Creer que el cliente debe revisar los centros de datos de AWS: no tiene acceso físico; para comprobar los controles de AWS usa los informes de auditoría de [AWS Artifact](#información-de-cumplimiento-aws-artifact).

#### Responsabilidades de AWS

AWS protege «la infraestructura que ejecuta todos los servicios de la nube de AWS», compuesta por **hardware, software, red e instalaciones** ([fuente](https://aws.amazon.com/compliance/shared-responsibility-model/)). Incluye la infraestructura global (Regiones, zonas de disponibilidad y ubicaciones de borde), la seguridad física de los centros de datos, la virtualización y el sistema operativo del anfitrión. En los servicios gestionados, AWS se encarga además de la plataforma: por ejemplo, Amazon RDS «gestiona las copias de seguridad, la aplicación de parches de software, la detección automática de fallos y la recuperación» ([fuente](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)).

**Ejemplo de negocio.** Un disco de un servidor de AWS se avería: sustituirlo y destruir el antiguo de forma segura es responsabilidad de AWS.

**Trampa típica.** Confundir el sistema operativo **anfitrión** (de AWS) con el sistema operativo **invitado** de una instancia de EC2 (del cliente).

#### Controles compartidos

AWS clasifica los controles de TI en tres grupos ([fuente](https://aws.amazon.com/compliance/shared-responsibility-model/)):

| Tipo de control | Quién | Ejemplos de AWS |
|---|---|---|
| **Heredados** (*inherited*) | El cliente los hereda por completo de AWS | Controles físicos y del entorno |
| **Compartidos** (*shared*) | Los dos, cada uno en su capa | Gestión de parches, gestión de la configuración, concienciación y formación |
| **Específicos del cliente** (*customer specific*) | Solo el cliente | Proteger y segmentar las comunicaciones de su aplicación |

En un control compartido, cada uno lo aplica en su capa:

- **Parches**: AWS corrige los fallos de la infraestructura; el cliente parchea su sistema operativo invitado y sus aplicaciones.
- **Configuración**: AWS mantiene la de sus dispositivos; el cliente configura sus sistemas operativos, bases de datos y aplicaciones.
- **Formación**: AWS forma a sus empleados; el cliente, a los suyos.

**Ejemplo de negocio.** Un auditor pregunta a una fintech quién forma al personal en seguridad. La respuesta correcta: AWS forma a su plantilla y la fintech a la suya; es un control compartido.

**Trampa típica.** Pensar que «compartido» significa que los dos hacen la misma tarea. Cada uno la aplica en su propia capa.

#### Cómo cambia según el servicio

Cuanto más gestionado es el servicio, **más asume AWS** y menos configura el cliente. Los tres ejemplos de la guía:

```mermaid
flowchart LR
    E["🖥️ <b>Amazon EC2</b><br/>el cliente gestiona el SO invitado"] --> R["🗄️ <b>Amazon RDS</b><br/>AWS parchea el SO y el motor"]
    R --> L["⚡ <b>AWS Lambda</b><br/>AWS gestiona servidores y entorno"]
    L --> D["📈 <b>Más responsabilidad de AWS</b><br/>el cliente sigue con datos, código y permisos"]
    class E,R,L servicio
    class D decision
```

```nodos
E:
  concepto: amazon-ec2
R:
  concepto: amazon-rds
L:
  concepto: aws-lambda
D:
  titulo: Más responsabilidad de AWS
  texto: Con los servicios gestionados y sin servidor, AWS asume el sistema operativo, los parches y la plataforma. El cliente conserva sus datos, su código, la configuración y los permisos.
  enlaces: [{texto: "Modelo de responsabilidad compartida", url: "https://aws.amazon.com/compliance/shared-responsibility-model/"}]
```

| Tarea | Amazon EC2 | Amazon RDS | AWS Lambda |
|---|---|---|---|
| Parches del sistema operativo | Cliente | AWS | AWS |
| Parches del motor o del entorno de ejecución | Cliente (si instala la base de datos) | AWS, en la ventana de mantenimiento | AWS, con los entornos gestionados |
| Copias de seguridad | Cliente | AWS las automatiza; el cliente fija la retención | No aplica (el cliente guarda sus datos donde los use) |
| Datos, permisos y configuración | Cliente | Cliente | Cliente |
| Código de la aplicación | Cliente | Cliente | Cliente |

Fuentes: [modelo de responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/), [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html) y [actualizaciones de los entornos de Lambda](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html). En Lambda, con los entornos gestionados por Lambda, este aplica las actualizaciones automáticamente por defecto; si la función usa una **imagen de contenedor**, el cliente debe reconstruirla con la imagen base actualizada.

**Ejemplo de negocio.** Un equipo pequeño sin administradores de sistemas pasa su base de datos de un servidor EC2 a Amazon RDS: deja de parchear el sistema operativo y el motor, pero sigue decidiendo quién se conecta y si cifra los datos.

**Trampa típica.** Pensar que con Lambda el cliente ya no responde de nada: sigue siendo responsable de su código, de sus datos y de los permisos de la función.

### Tarea 2.2: seguridad, gobierno y cumplimiento

#### Información de cumplimiento: AWS Artifact

**AWS Artifact** ofrece descargas bajo demanda de los documentos de seguridad y cumplimiento de AWS: informes ISO, PCI y SOC, y certificaciones de organismos acreditados. También permite **revisar, aceptar y seguir los acuerdos** con AWS para una cuenta o una organización. Los documentos y acuerdos son **gratuitos** ([fuente](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html)). El cliente puede entregarlos a sus auditores o reguladores para demostrar la seguridad de la infraestructura de AWS que usa.

**Criterio de decisión.**

| Necesidad | Dónde |
|---|---|
| Descargar el informe SOC 2 o el certificado ISO 27001 de AWS | AWS Artifact (informes) |
| Aceptar un acuerdo con AWS para la cuenta | AWS Artifact (acuerdos) |
| Saber qué servicios cubre un programa de cumplimiento | [Servicios de AWS en el ámbito de cada programa](https://aws.amazon.com/compliance/services-in-scope/) |
| Ver qué programas de cumplimiento tiene AWS | [Programas de cumplimiento](https://aws.amazon.com/compliance/programs/) |

**Ejemplo de negocio.** El auditor de una aseguradora pide el informe SOC de los centros de datos donde están sus pólizas. La aseguradora lo descarga de AWS Artifact y se lo entrega.

**Trampa típica.** Buscar en Artifact el estado de cumplimiento de **tus** recursos: Artifact da los informes de **AWS**. Para evaluar tus recursos contra un marco, AWS remite hoy a los **paquetes de conformidad** (*conformance packs*) de AWS Config; AWS Audit Manager, que hacía esa función, está en modo de mantenimiento y no admite cuentas nuevas desde el 30 de abril de 2026 ([aviso](https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html)).

#### Cumplimiento según el país o el sector

Las obligaciones cambian según el país (por ejemplo, el RGPD en la Unión Europea) y el sector (sanidad, pagos con tarjeta, administraciones públicas). AWS mantiene [programas de cumplimiento](https://aws.amazon.com/compliance/programs/) agrupados en certificaciones y atestaciones, leyes y regulaciones, y marcos de referencia, por país y por sector, y un [centro del RGPD](https://aws.amazon.com/compliance/gdpr-center/). Dos ideas para el examen:

- El cliente elige la **Región** donde se guardan sus datos, lo que le ayuda a cumplir requisitos de residencia de los datos (ver el [módulo 01](../01-conceptos-nube/README.md#infraestructura-global)).
- Que AWS tenga una certificación **no convierte** en conforme la aplicación del cliente: el cliente responde del cumplimiento de lo que construye.

**Ejemplo de negocio.** Una empresa de pagos española necesita cumplir PCI DSS. Comprueba que los servicios que usará están en el ámbito de PCI DSS, descarga de Artifact el informe de AWS y sigue siendo responsable de que su aplicación cumpla.

**Trampa típica.** «Si uso AWS, ya cumplo el RGPD.» AWS ofrece infraestructura conforme y herramientas; el cumplimiento de la aplicación es del cliente.

> 🔎 **Investiga tú:** abre la página de [programas de cumplimiento](https://aws.amazon.com/compliance/programs/) y localiza dos programas de España o de la Unión Europea (por ejemplo, el Esquema Nacional de Seguridad). Anota qué tipo de programa es cada uno.

#### Proteger los recursos

La guía cita cuatro servicios; conviene distinguir qué protege cada uno.

| Servicio | Qué hace | Fuente |
|---|---|---|
| **Amazon Inspector** | Gestión de vulnerabilidades: descubre las cargas (instancias EC2, imágenes de contenedor en Amazon ECR y funciones Lambda) y las analiza continuamente en busca de vulnerabilidades de software y de exposición de red no deseada | [Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html) |
| **Amazon GuardDuty** | Detección de amenazas: analiza continuamente fuentes de datos y registros con inteligencia de amenazas y aprendizaje automático, por ejemplo, credenciales robadas o exfiltración de datos | [GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html) |
| **AWS Security Hub** | Vista unificada que prioriza los problemas críticos: correlaciona los hallazgos de la gestión de la postura (Security Hub CSPM), de Inspector, de Macie y de GuardDuty | [Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub-v2.html) |
| **AWS Shield** | Protección frente a ataques de denegación de servicio distribuida (DDoS); Shield Standard es automática y sin coste adicional | [Shield](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html) |
| **Amazon Macie** | Descubre datos sensibles (por ejemplo, datos personales en S3) con aprendizaje automático y patrones | [Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html) |
| **Amazon Detective** | Investiga la causa raíz de un hallazgo de seguridad con visualizaciones de los registros | [Detective](https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html) |

**Nombres vigentes.** La documentación actual llama **AWS Security Hub CSPM** (*Cloud Security Posture Management*) a la parte que evalúa el entorno contra estándares como AWS Foundational Security Best Practices, CIS, PCI DSS o NIST, y **AWS Security Hub** a la solución unificada que correlaciona los hallazgos de varios servicios ([Security Hub CSPM](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)). En el examen, «Security Hub» es el servicio que **centraliza** los hallazgos y comprueba las buenas prácticas.

**Criterio de decisión.**

| Escenario | Servicio |
|---|---|
| Buscar CVE en las instancias y en las imágenes de contenedor | Amazon Inspector |
| Detectar llamadas desde direcciones IP maliciosas o credenciales comprometidas | Amazon GuardDuty |
| Ver en un solo panel los hallazgos de varios servicios y cuentas | AWS Security Hub |
| Defender una web de un ataque DDoS | AWS Shield |
| Encontrar datos personales en *buckets* de S3 | Amazon Macie |
| Investigar el origen de un hallazgo de GuardDuty | Amazon Detective |

**Ejemplo de negocio.** Una tienda online activa GuardDuty y recibe un hallazgo: una de sus instancias se comunica con un servidor de minería de criptomonedas conocido. Inspector le había avisado de una vulnerabilidad sin parchear en esa instancia, y Security Hub muestra los dos hallazgos juntos.

**Trampa típica.** Confundir **Inspector** (busca vulnerabilidades en tus cargas) con **GuardDuty** (detecta actividad sospechosa en tu cuenta y tu red).

#### Cifrado en tránsito y en reposo

- **En tránsito**: los datos viajan cifrados por la red, con SSL/TLS (por ejemplo, HTTPS).
- **En reposo**: los datos se guardan cifrados en disco. Desde el 5 de enero de 2023, Amazon S3 cifra automáticamente los objetos nuevos con claves gestionadas por S3 (SSE-S3), sin coste adicional ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html)).
- **En el lado del servidor o del cliente**: el servicio cifra antes de guardar, o el cliente cifra antes de enviar.

Servicios que ayudan:

| Servicio | Para qué |
|---|---|
| **AWS KMS** (*Key Management Service*) | Crear y controlar las claves de cifrado y firma; están protegidas por módulos de seguridad de hardware validados FIPS 140-3 nivel 3 ([fuente](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)) |
| **AWS CloudHSM** | Módulos de seguridad de hardware de un solo inquilino bajo el control total del cliente ([fuente](https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html)) |
| **AWS Certificate Manager (ACM)** | Crear, guardar y renovar certificados SSL/TLS para cifrar en tránsito ([fuente](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html)) |

**Criterio de decisión.** Para cifrar en reposo con claves gestionadas por un servicio, AWS KMS. Si una norma exige un HSM dedicado y bajo tu control, AWS CloudHSM. Para HTTPS en una web, un certificado de ACM.

**Ejemplo de negocio.** Una clínica sirve su portal de pacientes por HTTPS con un certificado de ACM (en tránsito) y guarda los informes en S3 cifrados con una clave de KMS que controla ella (en reposo).

**Trampa típica.** Pensar que cifrar en reposo protege los datos mientras viajan por internet: son dos protecciones distintas y suelen hacer falta las dos.

#### Supervisar, auditar e informar

La guía agrupa los servicios de gobierno en tres funciones:

| Función | Servicio | Qué responde |
|---|---|---|
| **Supervisar** | Amazon CloudWatch | ¿Cómo funcionan mis recursos y aplicaciones ahora? Métricas, registros y alarmas en tiempo real ([fuente](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)) |
| **Auditar** | AWS CloudTrail | ¿Quién hizo qué y cuándo? Registra como eventos las acciones de usuarios, roles y servicios desde la consola, la CLI, los SDK y las API ([fuente](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)) |
| **Auditar** | AWS Config | ¿Cómo estaba configurado un recurso y cumple mis reglas? Guarda el historial de configuración y marca como no conformes los recursos que incumplen una regla ([fuente](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)) |
| **Informar** | Informe de credenciales de IAM | Lista los usuarios de la cuenta y el estado de sus contraseñas, claves de acceso y dispositivos MFA ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html)) |
| **Informar** | Información de último acceso de IAM | Muestra qué permisos no se usan para poder quitarlos ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html)) |

CloudTrail ofrece sin coste el **historial de eventos**: un registro consultable e inmutable de los eventos de administración de los **últimos 90 días** en cada Región. Para guardarlos más tiempo se crea un *trail* o un almacén de eventos.

**Ejemplo de negocio.** Alguien borró el sábado una base de datos de pruebas. CloudTrail dice qué usuario lo hizo y a qué hora; AWS Config muestra cómo estaba configurada; CloudWatch habría avisado de la caída de conexiones.

**Trampa típica.** Confundir **CloudTrail** (quién hizo la llamada a la API) con **CloudWatch** (métricas y registros del funcionamiento).

#### El cumplimiento varía por servicio

No todos los servicios están en el ámbito de todos los programas de cumplimiento. AWS publica, por programa (SOC, PCI, HIPAA, ISO, FedRAMP…), [qué servicios están en su ámbito](https://aws.amazon.com/compliance/services-in-scope/). Antes de usar un servicio con datos regulados, el cliente comprueba que el servicio está en el ámbito del programa que le aplica. Además, cada servicio tiene sus propios controles de seguridad que el cliente configura: la propia documentación de cada servicio tiene un capítulo de seguridad que explica su parte del modelo compartido (por ejemplo, [Lambda](https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html)).

**Ejemplo de negocio.** Un hospital quiere usar un servicio nuevo para procesar historias clínicas. Antes, comprueba en la lista de servicios en el ámbito de HIPAA que el servicio está incluido.

**Trampa típica.** Suponer que, como AWS cumple un programa, todos sus servicios están en su ámbito.

> 🔎 **Investiga tú:** en la página de [servicios en el ámbito](https://aws.amazon.com/compliance/services-in-scope/), elige un programa y busca un servicio que no aparezca en él. ¿Qué haría una empresa sujeta a ese programa que quisiera usarlo?

### Tarea 2.3: gestión de accesos

#### Credenciales y dónde guardarlas

- **Claves de acceso** (*access keys*): credenciales de **larga duración** de un usuario de IAM o del usuario raíz para firmar peticiones a la CLI o a la API. Tienen dos partes, el identificador y la clave secreta. AWS recomienda usar **credenciales temporales** (roles de IAM) en lugar de claves de acceso ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html)).
- **Política de contraseñas** (*password policy*): reglas de complejidad y de rotación obligatoria para las contraseñas de los usuarios de IAM de la cuenta. Si no se define, se aplica la política por defecto de AWS ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html)).
- **Almacén de credenciales**: las contraseñas de bases de datos, las claves de API o los tokens no se escriben en el código.

| Necesidad | Servicio |
|---|---|
| Guardar y **rotar** credenciales de bases de datos, claves de API o tokens OAuth durante su ciclo de vida | **AWS Secrets Manager** ([fuente](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)) |
| Guardar parámetros de configuración (textos, identificadores, claves de licencia), también cifrados | **Parameter Store**, de **AWS Systems Manager** ([fuente](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html)) |

**Ejemplo de negocio.** Un desarrollador dejó la contraseña de la base de datos en el código de un repositorio. La empresa la cambia, la guarda en Secrets Manager con rotación automática y la aplicación la lee de allí.

**Trampa típica.** Elegir Parameter Store cuando el escenario pide **rotación automática** de credenciales: lo que la ofrece integrada es Secrets Manager.

#### Métodos de autenticación

- **MFA** (*multi-factor authentication*, autenticación multifactor): además de la contraseña, un segundo factor. AWS admite **llaves de acceso y llaves de seguridad** (*passkeys*, FIDO, resistentes a la suplantación), **aplicaciones de autenticación virtuales** y **tokens TOTP de hardware**. Cada usuario raíz o de IAM puede registrar hasta ocho dispositivos ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html)).
- **IAM Identity Center**: la solución de AWS para dar a la plantilla acceso a varias cuentas y aplicaciones con un único inicio de sesión. Puede conectarse a un proveedor de identidades existente o gestionar los usuarios directamente ([fuente](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)).
- **Roles de IAM entre cuentas** (*cross-account roles*): un usuario o una aplicación de una cuenta **asume** un rol de otra y recibe credenciales temporales, sin crear usuarios duplicados ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html)).

**Criterio de decisión.**

| Escenario | Método |
|---|---|
| Proteger el inicio de sesión de una persona aunque roben la contraseña | MFA |
| 300 empleados que entran en 20 cuentas con su usuario corporativo | IAM Identity Center |
| El equipo de auditoría de una cuenta revisa recursos de otra | Rol de IAM entre cuentas |

**Ejemplo de negocio.** El grupo de auditoría interna tiene su propia cuenta y debe leer los registros de las cuentas de producción. Se crea en cada cuenta de producción un rol de solo lectura que la cuenta de auditoría puede asumir.

**Trampa típica.** Crear usuarios de IAM duplicados en cada cuenta en vez de usar roles entre cuentas o IAM Identity Center.

#### Usuarios, grupos y políticas

- **Usuario de IAM**: identidad con credenciales de larga duración. AWS recomienda limitarlos a casos concretos y usar la federación para las personas.
- **Grupo de usuarios**: conjunto de usuarios que reciben los permisos del grupo. Un usuario puede estar en varios grupos; un grupo no puede ser *principal* de una política ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups.html)).
- **Rol de IAM**: identidad que se **asume** y da credenciales temporales.
- **Políticas**: documentos JSON que permiten o deniegan acciones. Tres tipos de políticas de identidad ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html)):

| Tipo | Quién la gestiona | ¿Se puede modificar? | ¿A cuántas identidades? |
|---|---|---|---|
| Administrada por AWS (*AWS managed*) | AWS | No | Muchas |
| Administrada por el cliente (*customer managed*, «personalizada») | El cliente | Sí | Muchas |
| En línea (*inline*) | El cliente | Sí | Una sola, relación uno a uno |

**Privilegio mínimo** (*least privilege*): dar solo los permisos necesarios para la tarea. AWS recomienda **empezar con políticas administradas por AWS y avanzar hacia el privilegio mínimo** con políticas propias, ayudándose de IAM Access Analyzer y de la información de último acceso ([buenas prácticas de IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)).

**Ejemplo de negocio.** Cinco analistas necesitan leer un *bucket* concreto. Se crea un grupo «Analistas» con una política administrada por el cliente que solo permite leer ese *bucket*, y se añaden los cinco usuarios al grupo.

**Trampa típica.** Dar la política `AdministratorAccess` «para que funcione»: incumple el privilegio mínimo. Si una política administrada por AWS da de más, crea una administrada por el cliente más restrictiva.

#### Tareas exclusivas del usuario raíz

El **usuario raíz** es la identidad que se crea con la cuenta y tiene acceso completo. Algunas tareas **solo** las puede hacer él ([lista oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#root-user-tasks)):

- Cambiar la configuración de la cuenta (correo, contraseña y claves de acceso del usuario raíz) en una cuenta independiente.
- Cerrar la cuenta y reabrirla dentro del periodo posterior al cierre (en una cuenta independiente).
- Restaurar los permisos de IAM si el único administrador se los quitó por error.
- Activar el acceso de IAM a la consola de facturación (Billing and Cost Management).
- Registrarse como vendedor en el Reserved Instance Marketplace.
- Configurar la eliminación con MFA (*MFA delete*) en un *bucket* de S3.
- Editar o borrar una política de un *bucket* de S3 o de una cola de SQS que deniega el acceso a todos.
- Darse de alta en AWS GovCloud (US).

En **AWS Organizations**, la cuenta de administración o un administrador delegado pueden cerrar cuentas miembro, cambiar su configuración y hacer algunas de estas tareas de forma centralizada.

**Ejemplo de negocio.** El único administrador de una pyme se quita sin querer todos los permisos. Para restaurarlos hay que entrar con el usuario raíz.

**Trampa típica.** Pensar que crear instancias o usuarios de IAM requiere el usuario raíz: cualquier identidad con permisos puede hacerlo, y AWS recomienda no usar el usuario raíz para el día a día.

#### Proteger el usuario raíz

Buenas prácticas de AWS para el usuario raíz ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html)):

1. Usarlo **solo** para las tareas que lo exigen; para el día a día, un usuario administrativo en IAM Identity Center.
2. Contraseña robusta.
3. **MFA**: AWS la exige ya para el usuario raíz de todos los tipos de cuenta ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html)).
4. **No crear claves de acceso** para el usuario raíz.
5. Aprobación por varias personas para iniciar sesión cuando sea posible, y una dirección de correo de grupo.
6. Restringir los mecanismos de recuperación de la cuenta.
7. En Organizations, **eliminar las credenciales raíz de las cuentas miembro** y gestionar el acceso raíz de forma centralizada.
8. Vigilar su uso (por ejemplo, alertas sobre los inicios de sesión del usuario raíz).

**Ejemplo de negocio.** Una startup crea su cuenta, activa MFA con una llave de seguridad en el usuario raíz, guarda la llave en una caja fuerte, crea un usuario administrativo para el trabajo diario y no vuelve a usar el usuario raíz.

**Trampa típica.** Crear claves de acceso del usuario raíz «para la CLI». Hay que usar otra identidad con los permisos justos.

#### Tipos de gestión de identidades

| Tipo | Qué es | Cuándo |
|---|---|---|
| **Usuarios de IAM** | Identidades locales de la cuenta con credenciales de larga duración | Casos concretos que no admiten otra opción |
| **Federación** (*federated*) | Las identidades se gestionan fuera de AWS, en un proveedor de identidades (IdP) compatible con SAML 2.0 u OIDC, y reciben credenciales temporales | Personas de la empresa: es la opción que AWS recomienda ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html)) |
| **IAM Identity Center** | Gestión centralizada de la plantilla y acceso a varias cuentas, con su propio directorio o conectado a un IdP externo | Muchas cuentas de AWS Organizations |
| **Amazon Cognito** | Directorio de usuarios, autenticación y autorización para los **clientes** de una aplicación web o móvil ([fuente](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html)) | Usuarios finales de tus aplicaciones, no tu plantilla |
| **AWS Directory Service** | Microsoft Active Directory en AWS o conectado a uno local ([fuente](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/what_is.html)) | Aplicaciones que necesitan Active Directory |

**Ejemplo de negocio.** Una empresa con Microsoft Entra ID federa su directorio con IAM Identity Center: los empleados entran en AWS con su usuario corporativo y, al salir de la empresa, pierden el acceso al darlos de baja en un solo sitio.

**Trampa típica.** Elegir Cognito para los empleados que administran AWS: Cognito es para los usuarios de tus aplicaciones; para la plantilla, IAM Identity Center.

### Tarea 2.4: componentes y recursos de seguridad

#### Servicios de seguridad de red y de amenazas

```mermaid
flowchart LR
    U["🌐 <b>Tráfico de internet</b>"] --> S["🛡️ <b>AWS Shield</b><br/>ataques DDoS"]
    S --> W["🧱 <b>AWS WAF</b><br/>peticiones HTTP(S) maliciosas"]
    W --> APP["🖥️ <b>Aplicación</b>"]
    FM["🗂️ <b>AWS Firewall Manager</b><br/>reglas en todas las cuentas"] -.-> W
    FM -.-> S
    G["🔍 <b>Amazon GuardDuty</b><br/>detecta amenazas en registros"] -.-> APP
    class U dato
    class S,W,FM,G servicio
    class APP proceso
```

```nodos
U:
  titulo: Tráfico de internet
  texto: Las peticiones de los usuarios, legítimas o no, llegan al perímetro de la aplicación (por ejemplo, Amazon CloudFront o un balanceador).
S:
  concepto: aws-shield
W:
  concepto: aws-waf
APP:
  titulo: Aplicación
  texto: La carga de trabajo del cliente, que recibe solo el tráfico que superan Shield y WAF.
FM:
  concepto: aws-firewall-manager
G:
  concepto: amazon-guardduty
```

| Servicio | Qué hace | Fuente |
|---|---|---|
| **AWS WAF** | Cortafuegos de aplicaciones web: vigila las peticiones HTTP(S) a los recursos protegidos y, según sus reglas (por ejemplo, inyección SQL o direcciones IP), las deja pasar o las bloquea | [WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html) |
| **AWS Shield** | Protección DDoS. **Shield Standard** protege a todos los clientes de forma automática y sin coste adicional frente a los ataques más comunes de las capas de red y transporte; **Shield Advanced** añade detección, mitigación y respuesta | [Shield](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html) |
| **AWS Firewall Manager** | Administra de forma centralizada, en varias cuentas y recursos, protecciones como AWS WAF, Shield Advanced, grupos de seguridad, listas de control de acceso de red y AWS Network Firewall | [Firewall Manager](https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html) |
| **Amazon GuardDuty** | Detecta amenazas analizando registros y fuentes de datos | [GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html) |

**Criterio de decisión.** Un ataque que satura la web con volumen: Shield. Peticiones con inyección SQL o desde ciertos países: WAF. Aplicar las mismas reglas de WAF en 50 cuentas: Firewall Manager. Detectar actividad sospechosa ya dentro de la cuenta: GuardDuty.

**Ejemplo de negocio.** Una plataforma de venta de entradas sufre un pico de tráfico falso antes de un concierto (Shield Standard lo mitiga sin coste adicional) y, a la vez, intentos de inyección SQL en el formulario de búsqueda (los bloquea una regla de WAF).

**Trampa típica.** Pensar que Shield Standard hay que contratarlo: está activo para todos los clientes. Lo que se contrata es Shield Advanced.

#### Productos de terceros: AWS Marketplace

**AWS Marketplace** es un catálogo digital seleccionado para encontrar, comprar, desplegar y gestionar software, datos y servicios de terceros. Los cargos pasan a la factura de AWS, y AWS Marketplace paga después al vendedor ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html)). Tiene una [categoría de seguridad](https://aws.amazon.com/marketplace/solutions/security) con cortafuegos, antivirus, detección de intrusiones y gestión de identidades de terceros. Desde AWS Artifact también se pueden descargar documentos de seguridad de algunos de esos proveedores (*Vendor Insights*).

**Ejemplo de negocio.** Una empresa ya usa en su centro de datos el cortafuegos de un fabricante conocido y quiere el mismo en AWS. Lo busca en AWS Marketplace y lo paga en la factura de AWS.

**Trampa típica.** Creer que en AWS solo se pueden usar servicios de seguridad de AWS: los productos de terceros están en Marketplace.

#### Dónde informarse sobre seguridad

| Recurso | Qué ofrece |
|---|---|
| **AWS Knowledge Center** | Respuestas a las preguntas y solicitudes más frecuentes de los clientes. La antigua dirección redirige ahora a [AWS re:Post](https://repost.aws/knowledge-center) |
| **AWS Security Center** | La página de [seguridad de AWS](https://aws.amazon.com/security/), con los servicios, el modelo compartido, la conformidad y los [boletines de seguridad](https://aws.amazon.com/security/security-bulletins/) |
| **AWS Security Blog** | Artículos de AWS sobre novedades y buenas prácticas de seguridad ([blog](https://aws.amazon.com/blogs/security/)) |
| **Documentación de cada servicio** | Un capítulo de seguridad por servicio |

**Ejemplo de negocio.** Un administrador quiere saber si una vulnerabilidad muy publicada afecta a AWS. Consulta los boletines de seguridad de la página de seguridad de AWS.

**Trampa típica.** Buscar en AWS Artifact las guías de buenas prácticas: Artifact da informes de cumplimiento; las guías están en el blog, la documentación y el Knowledge Center.

#### Detectar problemas: AWS Trusted Advisor

**AWS Trusted Advisor** inspecciona el entorno y recomienda cuándo se puede ahorrar dinero, mejorar la disponibilidad y el rendimiento o cerrar brechas de seguridad ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)). Sus comprobaciones se agrupan en seis categorías: **optimización de costes, rendimiento, seguridad, tolerancia a fallos, límites de servicio y excelencia operativa** ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-check-reference.html)). Ejemplos de seguridad: puertos abiertos sin restricción en los grupos de seguridad o el usuario raíz sin MFA.

El alcance depende del plan de soporte: con el plan Basic se accede a todas las comprobaciones de límites de servicio y a una selección de las de seguridad y tolerancia a fallos; los planes superiores dan más comprobaciones (se estudian en el módulo 04).

**Criterio de decisión.** Para una revisión rápida de buenas prácticas de toda la cuenta en varias áreas, Trusted Advisor. Para hallazgos de seguridad continuos y centralizados de varios servicios, Security Hub. Para amenazas activas, GuardDuty.

**Ejemplo de negocio.** Una pyme abre Trusted Advisor y ve dos avisos de seguridad: un grupo de seguridad con el puerto 22 abierto a todo internet y el usuario raíz sin MFA. Corrige los dos en una tarde.

**Trampa típica.** Confundir Trusted Advisor (recomendaciones de buenas prácticas, también de coste) con Amazon Inspector (vulnerabilidades del software de las cargas).

> ⚠️ Los planes de soporte cambian el 1 de enero de 2027: AWS retira Developer, Business y Enterprise On-Ramp ([aviso](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)). Lo que da cada plan en Trusted Advisor se explica en el [módulo 04](../04-facturacion-soporte/README.md#trusted-advisor-y-aws-health).

## Puntos clave para el examen

- AWS: seguridad **de** la nube (hardware, software, red, instalaciones). Cliente: seguridad **en** la nube (datos, IAM, configuración, SO invitado en EC2).
- Controles heredados (físicos), compartidos (parches, configuración, formación) y específicos del cliente.
- EC2 → el cliente parchea el SO; RDS y Lambda → lo hace AWS. Los datos, los permisos y el código son siempre del cliente.
- AWS Artifact: informes de cumplimiento de AWS y acuerdos, gratis. Que AWS cumpla no hace conforme tu aplicación.
- Inspector (vulnerabilidades), GuardDuty (amenazas), Security Hub (vista unificada), Shield (DDoS), Macie (datos sensibles), Detective (investigar).
- CloudWatch supervisa, CloudTrail audita quién hizo qué, Config audita la configuración; el informe de credenciales y el último acceso informan.
- Secrets Manager rota secretos; Parameter Store guarda configuración. Mejor roles con credenciales temporales que claves de acceso.
- Privilegio mínimo; políticas administradas por AWS, por el cliente y en línea. Grupos para repartir permisos.
- Usuario raíz: MFA, sin claves de acceso, solo para sus tareas exclusivas (cerrar la cuenta, restaurar permisos de IAM, acceso de IAM a facturación…).
- Federación e IAM Identity Center para la plantilla; Cognito para los usuarios de tus aplicaciones. WAF (capa 7), Firewall Manager (centralizar), Trusted Advisor (buenas prácticas en seis categorías).

## Referencias

- AWS, [modelo de responsabilidad compartida](https://aws.amazon.com/compliance/shared-responsibility-model/), [programas de cumplimiento](https://aws.amazon.com/compliance/programs/) y [servicios en el ámbito](https://aws.amazon.com/compliance/services-in-scope/).
- AWS, [AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html), [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html), [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html), [AWS Security Hub](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub-v2.html) y [AWS Shield](https://docs.aws.amazon.com/waf/latest/developerguide/ddos-standard-summary.html).
- AWS, [AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html), [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html), [AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html) y [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html).
- AWS, [buenas prácticas de IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [usuario raíz](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html) y [buenas prácticas del usuario raíz](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html).
- AWS, [AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html), [AWS Firewall Manager](https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html), [AWS Marketplace](https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html) y [AWS Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html).
