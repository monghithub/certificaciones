# Facturación, precios y soporte

Este módulo desarrolla el cuarto dominio del examen, el **12 %** del contenido puntuable: cómo se paga AWS (opciones de compra, transferencia de datos y almacenamiento), con qué herramientas se controla el gasto y qué recursos de ayuda, soporte y socios ofrece AWS. Al nivel *foundational* basta con saber **qué opción o herramienta encaja en cada caso**. Toda la documentación citada se consultó el 4 de diciembre de 2026.

> **Cambios en curso.** AWS retira los planes de soporte Developer, Business y Enterprise On-Ramp el **1 de enero de 2027**. Los planes vigentes son Basic, Business Support+, Enterprise Support y Unified Operations, que son también los que cita la guía del examen 1.3 ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)).

## Objetivos de aprendizaje

- **Task 4.1.** Comparar los modelos de precios de AWS.
- **Task 4.2.** Conocer los recursos de facturación, presupuestos y gestión de costes.
- **Task 4.3.** Identificar los recursos técnicos y las opciones de soporte de AWS.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 4.1.1 | Cuándo usar cada opción de compra de cómputo | [Opciones de compra de cómputo](#opciones-de-compra-de-cómputo) |
| 4.1.2 | Flexibilidad de las instancias reservadas | [Flexibilidad de las instancias reservadas](#flexibilidad-de-las-instancias-reservadas) |
| 4.1.3 | Instancias reservadas en AWS Organizations | [Instancias reservadas en AWS Organizations](#instancias-reservadas-en-aws-organizations) |
| 4.1.4 | Costes de transferencia de datos de entrada y salida | [Transferencia de datos](#transferencia-de-datos) |
| 4.1.5 | Precios de las opciones y clases de almacenamiento | [Precios del almacenamiento](#precios-del-almacenamiento) |
| 4.2.1 | Usos de AWS Budgets y AWS Cost Explorer | [AWS Budgets y AWS Cost Explorer](#aws-budgets-y-aws-cost-explorer) |
| 4.2.2 | Usos de AWS Pricing Calculator | [AWS Pricing Calculator](#aws-pricing-calculator) |
| 4.2.3 | Facturación consolidada y reparto de costes | [Facturación consolidada](#facturación-consolidada) |
| 4.2.4 | Etiquetas de asignación de costes e informes de facturación | [Etiquetas de asignación de costes](#etiquetas-de-asignación-de-costes) |
| 4.3.1 | Dónde están los whitepapers, blogs y documentación | [Documentación, whitepapers y blogs](#documentación-whitepapers-y-blogs) |
| 4.3.2 | Recursos técnicos de AWS | [Recursos técnicos](#recursos-técnicos) |
| 4.3.3 | Opciones de soporte de AWS | [Planes de soporte](#planes-de-soporte) |
| 4.3.4 | Trusted Advisor, AWS Health Dashboard y AWS Health API | [Trusted Advisor y AWS Health](#trusted-advisor-y-aws-health) |
| 4.3.5 | Equipo AWS Trust & Safety | [Informar de abusos](#informar-de-abusos) |
| 4.3.6 | Papel de los socios de AWS | [Socios de AWS](#socios-de-aws) |
| 4.3.7 | Ventajas de ser socio de AWS | [Ventajas de ser socio](#ventajas-de-ser-socio) |
| 4.3.8 | Servicios clave de AWS Marketplace | [AWS Marketplace](#aws-marketplace) |
| 4.3.9 | Asistencia técnica de AWS | [Asistencia técnica de AWS](#asistencia-técnica-de-aws) |

## Teoría

### Tarea 4.1: modelos de precios

#### Opciones de compra de cómputo

Amazon EC2 ofrece varias formas de pagar las mismas instancias ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html)):

| Opción | Qué es | Cuándo usarla | Cuándo no (y qué usar) |
|---|---|---|---|
| **Bajo demanda** (*On-Demand Instances*) | Pagas por segundo las instancias que lanzas, sin compromiso | Cargas cortas, imprevisibles o de prueba | Uso estable durante años: Savings Plans o instancias reservadas |
| **Savings Plans** | Compromiso de gasto en USD por hora durante 1 o 3 años; ahorro de hasta el 72 %. Los Compute Savings Plans valen para cualquier familia, tamaño, sistema operativo, tenencia y Región, y también para Fargate y Lambda ([fuente](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html)) | Uso estable, aunque cambies de tipo de instancia o de servicio | Cargas que se pueden interrumpir: Spot |
| **Instancias reservadas** (*Reserved Instances*) | Compromiso con una configuración (tipo de instancia, Región, tenencia y plataforma) durante 1 o 3 años. No son instancias físicas, sino un **descuento de facturación** ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html)) | Uso estable de una configuración conocida | Si quieres flexibilidad, AWS recomienda Savings Plans |
| **Spot** | Capacidad sobrante de EC2 con grandes descuentos (hasta el 90 % según la [página de Spot](https://aws.amazon.com/ec2/spot/)); EC2 puede interrumpirla con un aviso de dos minutos ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html)) | Análisis de datos, lotes, procesos en segundo plano: cargas flexibles e interrumpibles | Cargas que no se pueden cortar: bajo demanda o compromiso |
| **Hosts dedicados** (*Dedicated Hosts*) | Un servidor físico entero para ti, con control de dónde se colocan las instancias y soporte para traer licencias por socket, núcleo o máquina virtual ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html)) | Licencias ligadas al hardware o requisitos de control del servidor | Si solo necesitas aislamiento sin control del host: instancias dedicadas |
| **Instancias dedicadas** (*Dedicated Instances*) | Instancias en hardware dedicado a una sola cuenta, sin visibilidad ni control de la colocación ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-instance.html)) | Aislamiento físico de otras cuentas | Licencias por socket o núcleo: hosts dedicados |
| **Reservas de capacidad** (*Capacity Reservations*) | Reservan capacidad en una zona de disponibilidad concreta, para el tiempo que quieras; las inmediatas se cancelan cuando quieras ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html)) | Debes asegurar que habrá capacidad para un evento o una carga crítica | Solo buscas descuento: Savings Plans |

> **Importante.** AWS recomienda Savings Plans frente a instancias reservadas: dan descuentos parecidos (hasta el 72 % sobre bajo demanda) con más flexibilidad ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html)).

```mermaid
flowchart TD
    D1{"❓ <b>¿Admite interrupciones?</b>"} -->|"sí"| SP["💸 <b>Spot</b><br/>hasta 90 % menos"]
    D1 -->|"no"| D2{"❓ <b>¿Uso estable 1 o 3 años?</b>"}
    D2 -->|"no"| OD["⏱️ <b>Bajo demanda</b><br/>sin compromiso"]
    D2 -->|"sí"| D3{"❓ <b>¿Licencias ligadas al servidor?</b>"}
    D3 -->|"sí"| DH["🖥️ <b>Hosts dedicados</b><br/>BYOL por socket o núcleo"]
    D3 -->|"no"| SV["📉 <b>Savings Plans</b><br/>compromiso en USD por hora"]
    class D1,D2,D3 decision
    class SP,OD,DH,SV servicio
```

```nodos
D1:
  titulo: ¿Admite interrupciones?
  texto: Las instancias Spot pueden interrumpirse con un aviso de dos minutos cuando EC2 necesita la capacidad.
  seccion: 04-facturacion-soporte/teoria#opciones-de-compra-de-cómputo
D2:
  titulo: ¿Uso estable durante 1 o 3 años?
  texto: Si el uso es previsible, un compromiso a 1 o 3 años abarata el precio frente a bajo demanda.
  seccion: 04-facturacion-soporte/teoria#opciones-de-compra-de-cómputo
D3:
  titulo: ¿Licencias ligadas al servidor?
  texto: Las licencias por socket, núcleo o máquina virtual exigen un servidor físico dedicado y visible.
  seccion: 04-facturacion-soporte/teoria#opciones-de-compra-de-cómputo
SP:
  concepto: instancias-spot
OD:
  concepto: instancias-bajo-demanda
DH:
  concepto: hosts-dedicados
SV:
  concepto: savings-plans
```

**Ejemplo numérico.** Una tienda online necesita 4 instancias todo el año y hasta 10 en campañas, y por las noches procesa informes que pueden esperar. Una opción razonable: Savings Plans para la base estable de 4, bajo demanda para el pico de campañas y Spot para los informes nocturnos. Así paga con descuento lo seguro, sin compromiso lo variable y al menor precio lo que admite cortes.

**Trampa típica.** Pensar que una instancia reservada es una máquina apartada para ti: es un descuento de facturación que se aplica a instancias que coinciden con sus atributos. Para asegurar capacidad hay que usar una reserva de capacidad o una instancia reservada zonal.

#### Flexibilidad de las instancias reservadas

Las instancias reservadas tienen dos clases de oferta ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reserved-instances-types.html)):

| | Standard | Convertible |
|---|---|---|
| Descuento | Mayor | Menor |
| Modificar algunos atributos | Sí | Sí |
| Intercambiar por otra con distinta familia, tipo, plataforma, ámbito o tenencia | No | Sí |
| Vender o comprar en el Reserved Instance Marketplace | Sí | No |

Además, una instancia reservada **regional** (comprada para una Región) da flexibilidad de **zona** y de **tamaño**: el descuento se aplica a cualquier tamaño de la misma familia según un factor de normalización (`small` = 1, `medium` = 2, `large` = 4, `xlarge` = 8…). La flexibilidad de tamaño no existe en las instancias reservadas **zonales** ni, entre otras, en las de Windows Server, RHEL o SUSE ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/apply_ri.html)). Hay tres formas de pago: todo por adelantado, parte por adelantado o nada por adelantado; en general, cuanto más se paga por adelantado, más se ahorra. Una instancia reservada no se puede cancelar, y al terminar el plazo no se renueva sola: la instancia sigue funcionando a precio bajo demanda ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html)).

**Ejemplo numérico.** Compras una instancia reservada regional `t2.medium` Linux (factor 2). Si tienes en marcha dos `t2.small` (factor 1 cada una), el descuento las cubre por completo. Si tienes una `t2.large` (factor 4), cubre la mitad de su uso y la otra mitad se paga a precio bajo demanda.

**Criterio de decisión.** Necesitas el máximo descuento y la configuración no cambiará: Standard. Prevés cambiar de familia o de sistema operativo durante el plazo: Convertible (o, mejor, Savings Plans).

**Trampa típica.** Creer que una instancia reservada Standard se puede cambiar por otra familia: solo se puede modificar en parte o vender en el Reserved Instance Marketplace; el intercambio es exclusivo de las Convertible.

#### Instancias reservadas en AWS Organizations

En una organización con facturación consolidada, la cuenta de administración controla si los descuentos de instancias reservadas y Savings Plans se comparten entre las cuentas ([fuente](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ri-turn-off.html)):

- El descuento se aplica **primero a la cuenta que compró** el compromiso.
- El descuento sobrante se comparte con las demás cuentas que tengan el uso compartido activado (modo de organización completa), o solo con un grupo de cuentas (modo prioritario o restringido).
- Tanto la cuenta que compra como la que recibe deben tener el uso compartido activado.
- Si la cuenta dueña de un Savings Plan sale de la organización, el plan deja de aplicarse a la factura consolidada.

**Ejemplo de negocio.** El departamento de ventas compró 10 instancias reservadas y solo usa 7. Con el uso compartido activado, las 3 que sobran rebajan las instancias iguales de la cuenta de marketing.

**Trampa típica.** Pensar que cada cuenta de la organización desaprovecha sus reservas sin remedio: con el uso compartido, el descuento sobrante pasa a otras cuentas. Y al revés: si un departamento no quiere compartir, la cuenta de administración puede desactivarlo para esa cuenta.

#### Transferencia de datos

En AWS, mover datos tiene un coste que depende de **hacia dónde** van ([precios de EC2](https://aws.amazon.com/ec2/pricing/on-demand/) y [de S3](https://aws.amazon.com/s3/pricing/)):

| Movimiento | Coste |
|---|---|
| **Entrada** desde internet a AWS | Sin cargo (en S3, «Data transferred in from the internet» está en la lista de lo que no se cobra) |
| **Salida** de AWS a internet | Se cobra por GB; los primeros **100 GB al mes** son gratis, sumando todos los servicios y Regiones (salvo China y GovCloud) |
| Entre **Regiones** | Se cobra |
| Entre **zonas de disponibilidad** de la misma Región (EC2, RDS, Redshift, ElastiCache…) | 0,01 USD por GB **en cada sentido**, según la página de precios de EC2 |
| Dentro de la **misma zona** con direcciones privadas | Sin cargo |
| Entre EC2 y servicios como S3, DynamoDB o SQS en la **misma Región** | Sin cargo, si no hay otros servicios en el camino |

> 🔎 **Investiga tú:** los precios por GB de salida a internet y entre Regiones cambian según la Región y el volumen. Búscalos en la página de precios de EC2 de tu Región o calcúlalos con AWS Pricing Calculator.

**Ejemplo numérico.** Una aplicación replica cada mes 500 GB entre dos instancias de zonas distintas. Con 0,01 USD por GB en cada sentido, la salida de una zona cuesta 5 USD y la entrada en la otra, otros 5 USD: 10 USD al mes. Si las dos instancias estuvieran en la misma zona y usaran direcciones privadas, no pagaría nada, pero perdería la alta disponibilidad.

**Trampa típica.** Suponer que subir datos a AWS es caro: la entrada desde internet no se cobra. Lo que se paga es la **salida** y el tráfico entre zonas y Regiones.

#### Precios del almacenamiento

Amazon S3 cobra por varios conceptos: **almacenamiento** (GB al mes, según la clase), **solicitudes** (PUT, GET…), **recuperación** en las clases de acceso infrecuente y de archivo, y **transferencia de datos** de salida ([fuente](https://aws.amazon.com/s3/pricing/)). Las clases más baratas por GB tienen condiciones:

| Clase | Duración mínima cobrada | Otras condiciones |
|---|---|---|
| S3 Standard | Ninguna | Sin cargo por recuperación |
| S3 Standard-IA y S3 One Zone-IA | 30 días | Tamaño mínimo cobrable de 128 KB por objeto; cargo por GB recuperado |
| S3 Glacier Instant Retrieval y Flexible Retrieval | 90 días | Cargo por recuperación |
| S3 Glacier Deep Archive | 180 días | Recuperación en horas |
| S3 Intelligent-Tiering | — | Cuota de supervisión por objeto; los objetos de menos de 128 KB no se mueven de nivel |

Si borras un objeto antes de su duración mínima, se cobra el resto de días ([fuente](https://aws.amazon.com/s3/pricing/)). En **Amazon EBS** se paga, en general, el almacenamiento **aprovisionado** (los GB del volumen, aunque estén vacíos) y, en algunos tipos, el rendimiento aprovisionado; los volúmenes *adaptive* (gp3a e io2a) cobran en cambio los datos guardados ([precios de EBS](https://aws.amazon.com/ebs/pricing/)). En **Amazon EFS** se paga lo que se usa.

**Ejemplo numérico.** Una empresa guarda copias que borra a los 15 días en S3 Standard-IA. Como la duración mínima es de 30 días, paga 30 días por cada copia aunque solo exista 15: en este caso S3 Standard puede salir más barato.

**Trampa típica.** Elegir siempre la clase con el menor precio por GB. Con objetos pequeños, borrados pronto o leídos a menudo, los mínimos y los cargos de recuperación pueden hacer más cara una clase «barata».

### Tarea 4.2: facturación, presupuestos y gestión de costes

#### AWS Budgets y AWS Cost Explorer

| | AWS Budgets | AWS Cost Explorer |
|---|---|---|
| Para qué | **Controlar**: fijar un límite y recibir alertas (o aplicar acciones) | **Analizar**: ver y estudiar el gasto y el uso |
| Qué hace | Presupuestos de coste, de uso, de utilización y cobertura de instancias reservadas y Savings Plans, y de coste de IA; avisos por correo o Amazon SNS al superar un umbral real o previsto ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)) | Gráficos e informes de coste y uso, datos de los 13 meses anteriores y previsión de los 18 siguientes; recomendaciones de Savings Plans ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html)) |
| Actualización | Hasta tres veces al día | Al menos una vez cada 24 horas |
| Coste | Supervisar es gratis; los dos primeros presupuestos con acciones son gratis y luego cada uno cuesta 0,10 USD al día; cada informe por correo, 0,01 USD ([precios](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/)) | La consola es gratis; cada solicitud paginada a su API cuesta 0,01 USD |

Una **acción de presupuesto** puede, por ejemplo, aplicar una política de IAM que impida crear más recursos al llegar al 80 % del presupuesto. Sin acciones, el presupuesto avisa pero **no detiene el gasto**.

**Ejemplo de negocio.** Un equipo de innovación fija con Budgets un presupuesto mensual de 500 USD con avisos al 80 % real y al 100 % previsto; cuando llega el aviso, abre Cost Explorer, agrupa el gasto por servicio y descubre una base de datos de pruebas olvidada.

**Trampa típica.** Confundir las dos: Cost Explorer no envía alertas por superar un límite (eso es Budgets), y Budgets no es la herramienta para explorar a fondo el histórico (eso es Cost Explorer).

#### AWS Pricing Calculator

**AWS Pricing Calculator** es una herramienta web gratuita para **estimar** el coste de una solución **antes de construirla**: modelas los servicios, ves los cálculos, agrupas por partes de la arquitectura y exportas la estimación en CSV o PDF, o la compartes con un enlace ([fuente](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html)). No hace falta experiencia en AWS para usarla.

**Criterio de decisión.** ¿Cuánto **costará** algo que aún no existe? Pricing Calculator. ¿Cuánto **ha costado** lo que ya uso? Cost Explorer. ¿Quiero un **aviso** si me paso? Budgets.

**Ejemplo de negocio.** Antes de migrar, una aseguradora estima con Pricing Calculator el coste mensual de 20 servidores, una base de datos y 5 TB en S3, y presenta el PDF al comité de inversiones.

**Trampa típica.** Usar Cost Explorer para estimar un proyecto nuevo: solo muestra el gasto real y su previsión a partir del histórico.

#### Facturación consolidada

La **facturación consolidada** de **AWS Organizations** reúne la facturación de varias cuentas: la **cuenta de administración** paga los cargos de todas las **cuentas miembro** ([fuente](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/consolidated-billing.html)). Ventajas:

- **Una factura** para varias cuentas.
- **Seguimiento sencillo** de los cargos de cada cuenta.
- **Uso combinado**: se suman los usos para los descuentos por volumen y se comparten los de instancias reservadas y Savings Plans.
- **Sin coste adicional**.

```mermaid
flowchart TB
    subgraph ORG["🏢 <b>Organización de AWS</b>"]
        GA["💳 <b>Cuenta de administración</b><br/>paga una sola factura"]
        subgraph MIEM["👥 <b>Cuentas miembro</b>"]
            M1["🛒 <b>Ventas</b><br/>uso propio"]
            M2["📣 <b>Marketing</b><br/>uso propio"]
        end
    end
    M1 -->|"cargos"| GA
    M2 -->|"cargos"| GA
    M1 -.->|"descuento sobrante"| M2
    class GA servicio
    class M1,M2 dato
```

```nodos
ORG:
  concepto: aws-organizations
GA:
  titulo: Cuenta de administración
  texto: Paga los cargos de las cuentas miembro y controla si se comparten los descuentos de instancias reservadas y Savings Plans.
  concepto: facturacion-consolidada
MIEM:
  titulo: Cuentas miembro
  texto: Cada una tiene sus recursos y su informe de costes, pero no paga por separado.
  seccion: 04-facturacion-soporte/teoria#facturación-consolidada
M1:
  titulo: Cuenta de ventas
  texto: Compró instancias reservadas; el descuento se aplica primero a su propio uso.
  seccion: 04-facturacion-soporte/teoria#instancias-reservadas-en-aws-organizations
M2:
  titulo: Cuenta de marketing
  texto: Recibe el descuento sobrante si las dos cuentas tienen activado el uso compartido.
  seccion: 04-facturacion-soporte/teoria#instancias-reservadas-en-aws-organizations
```

Para **repartir** los costes entre áreas se usan las cuentas (una por departamento o proyecto) y las etiquetas de asignación de costes del apartado siguiente.

**Ejemplo numérico.** Tres cuentas guardan 30 TB cada una en S3. Por separado, cada una paga sus 30 TB en el primer tramo de precio; con facturación consolidada se suman 90 TB y la parte que supera el primer tramo (50 TB al mes en la página de precios de S3 Standard) se cobra a la tarifa más baja del siguiente.

**Trampa típica.** Pensar que la facturación consolidada cuesta dinero o que mezcla los recursos de las cuentas: es gratis y cada cuenta conserva sus recursos; solo se unifica el pago.

> ⚠️ En una cuenta del plan gratuito, crear una organización pasa la cuenta al plan de pago y los créditos caducan. Por eso los laboratorios del curso no la crean (ver el [laboratorio del módulo 02](../02-seguridad-cumplimiento/laboratorio.md)).

#### Etiquetas de asignación de costes

Una **etiqueta** es una pareja clave-valor que se asigna a un recurso (por ejemplo, `CentroDeCoste = Marketing`). Hay dos tipos de **etiquetas de asignación de costes** ([fuente](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html)):

- **Generadas por AWS** (por ejemplo, `createdBy`, quién creó el recurso).
- **Definidas por el usuario** (las que crea el cliente).

Las dos hay que **activarlas** en la consola de Billing and Cost Management antes de que aparezcan en Cost Explorer o en los informes, y pueden tardar hasta 24 horas en aparecer. Solo la cuenta de administración de una organización (o una cuenta independiente) gestiona su activación. Una vez activas, sirven para agrupar y filtrar el gasto en Cost Explorer, en el informe de asignación de costes y en **AWS Cost and Usage Reports (CUR)**, el conjunto de datos de coste y uso más completo, que AWS entrega en un bucket de S3 por hora, día o mes, desglosado por producto, recurso o etiqueta ([fuente](https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html)). Hoy estas exportaciones se crean con **AWS Data Exports**, que incluye el formato CUR 2.0 ([fuente](https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html)).

**Ejemplo de negocio.** Una agencia etiqueta cada recurso con `Cliente = <nombre>`, activa la etiqueta y, a fin de mes, factura a cada cliente lo que han costado sus recursos según el informe.

**Trampa típica.** Etiquetar los recursos y esperar verlos en Cost Explorer sin más: hay que **activar** las etiquetas como etiquetas de asignación de costes, y pueden tardar hasta 24 horas en aparecer. Tampoco se deben poner datos sensibles en las etiquetas.

### Tarea 4.3: recursos técnicos y soporte

#### Documentación, whitepapers y blogs

| Recurso | Dónde |
|---|---|
| Documentación técnica de cada servicio | [docs.aws.amazon.com](https://docs.aws.amazon.com/) |
| Whitepapers y guías | [aws.amazon.com/whitepapers](https://aws.amazon.com/whitepapers/) |
| Blogs de AWS | [aws.amazon.com/blogs](https://aws.amazon.com/blogs/) |
| Precios de cada servicio | Página de precios de cada servicio y [AWS Pricing Calculator](https://calculator.aws/) |

**Ejemplo de negocio.** Un arquitecto junior que diseña su primera arquitectura lee el whitepaper del AWS Well-Architected Framework y la guía del usuario de cada servicio que va a usar.

**Trampa típica.** Fiarse de un tutorial antiguo de un blog: la documentación vigente del servicio prevalece, porque los nombres y las condiciones cambian (este curso tiene varios ejemplos).

#### Recursos técnicos

| Recurso | Qué ofrece |
|---|---|
| **AWS Prescriptive Guidance** | Estrategias, guías y patrones de expertos de AWS para acelerar la adopción y la modernización ([página](https://aws.amazon.com/prescriptive-guidance/)) |
| **AWS re:Post** | Comunidad de preguntas y respuestas ([re:Post](https://repost.aws/)) |
| **AWS Knowledge Center** | Artículos con las preguntas más frecuentes de los clientes; hoy se publica dentro de re:Post ([Knowledge Center](https://repost.aws/knowledge-center)) |

**Criterio de decisión.** ¿Cómo planifico una migración o una modernización? Prescriptive Guidance. ¿Una duda concreta («cómo hago X»)? Knowledge Center y, si no está, preguntar en re:Post.

**Ejemplo de negocio.** Un equipo prepara la migración de su ERP siguiendo una guía de Prescriptive Guidance y resuelve un error de permisos con un artículo del Knowledge Center.

**Trampa típica.** Pensar que re:Post es un canal de soporte con plazos de respuesta: es una comunidad; los plazos solo existen en los casos de los planes de soporte de pago.

#### Planes de soporte

| Plan | Lo esencial |
|---|---|
| **Basic** | Incluido para todos los clientes. Respuestas sobre cuenta y facturación y aumentos de cuotas, foros, comprobaciones de estado de los servicios y documentación. **Sin casos técnicos** |
| **AWS Business Support+** | Respuestas con IA generativa, ingenieros de soporte 24x7 por teléfono, web y chat, menos de 30 minutos para casos de sistema crítico caído, más de 500 comprobaciones de Trusted Advisor, AWS Support API y casos ilimitados. Desde 29 USD al mes |
| **AWS Enterprise Support** | Todo lo de Business Support+ más un **Technical Account Manager (TAM)** asignado, respuesta de hasta 15 minutos en casos críticos de producción, AWS Security Incident Response y revisiones estratégicas |
| **AWS Unified Operations** | TAM e ingeniero especialista asignados, guía de arquitectura, gestión de eventos críticos y revisiones de cargas críticas |

Fuente: [planes de soporte de AWS](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html). Los casos y la gestión de soporte se abren en el **AWS Support Center** de la consola. Para problemas de cuenta y facturación (atención al cliente), cualquier plan sirve.

> ⚠️ **Planes que desaparecen.** Developer y Business se retiran el 1 de enero de 2027 (sus clientes pueden pasar a Business Support+), y Enterprise On-Ramp también, con paso automático a Enterprise Support durante 2026 ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html)). Si un material antiguo habla de ellos, no los presentes como opción para clientes nuevos.

**Criterio de decisión.** Solo dudas de facturación: Basic. Producción con necesidad de ayuda técnica 24x7: Business Support+. Cargas críticas que necesitan un TAM: Enterprise Support. Operación conjunta con AWS de cargas muy críticas: Unified Operations.

**Ejemplo de negocio.** Una startup con su tienda en producción contrata Business Support+ para tener ingenieros 24x7 y todas las comprobaciones de Trusted Advisor; un banco con cargas críticas elige Enterprise Support por su TAM.

**Trampa típica.** Elegir Basic para recibir ayuda técnica en un caso: no incluye casos técnicos. Y otra: buscar un TAM en Business Support+; el TAM empieza en Enterprise Support.

#### Trusted Advisor y AWS Health

- **AWS Trusted Advisor** revisa el entorno y recomienda cómo **ahorrar dinero**, mejorar la disponibilidad y el rendimiento y cerrar brechas de seguridad. Con Basic solo se ven las comprobaciones de límites de servicio y una selección de las de seguridad y tolerancia a fallos; con Business Support+, Enterprise Support o Unified Operations se ven **todas**, incluidas las de **optimización de costes**, y su API ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)).
- **AWS Health Dashboard** muestra los eventos de AWS que pueden afectar a tus recursos y servicios (incidencias, mantenimientos programados). Está disponible para todos los clientes sin coste y sin configuración, y los eventos llegan también a Amazon EventBridge sin coste ([fuente](https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html)).
- **AWS Health API** permite integrar esos eventos con sistemas propios o de terceros; requiere Business Support+, Enterprise Support o Unified Operations.

**Criterio de decisión.** ¿Dónde ahorrar (instancias infrautilizadas, recursos sin uso)? Trusted Advisor. ¿Hay una incidencia de AWS que afecta a mis recursos? AWS Health Dashboard. ¿Quiero que mi herramienta de incidencias reciba esos eventos? AWS Health API o EventBridge.

**Ejemplo de negocio.** Una empresa con Business Support+ revisa cada mes las comprobaciones de costes de Trusted Advisor y apaga los volúmenes EBS sin usar; cuando AWS programa un mantenimiento, el aviso le llega por el Health Dashboard.

**Trampa típica.** Esperar las comprobaciones de costes de Trusted Advisor con el plan Basic: no las incluye. Y confundir el Health Dashboard con CloudWatch: el primero informa de eventos de AWS; CloudWatch, de las métricas de tus recursos.

#### Informar de abusos

El equipo **AWS Trust & Safety** investiga el **uso indebido de recursos de AWS**: contenido inapropiado o que infringe derechos alojado en AWS, correo abusivo o *spam* enviado desde AWS, tráfico de red abusivo (intrusiones, DDoS, escaneo de puertos) y reclamaciones de derechos de autor. Se le informa con el **formulario de abusos de AWS** o, si no se puede usar, por correo a `trustandsafety@support.aws.com`. AWS Support no atiende estos informes ([Knowledge Center](https://repost.aws/knowledge-center/report-aws-abuse); [formulario](https://aws.amazon.com/contact-us/report-abuse/)).

**Ejemplo de negocio.** El servidor de una empresa recibe un escaneo de puertos desde una dirección IP de AWS; el responsable de seguridad lo comunica con el formulario de abusos, indicando la IP, la hora y los registros.

**Trampa típica.** Abrir un caso de soporte para denunciar un abuso: el canal es el equipo Trust & Safety. Y no confundirlo con AWS Shield, que protege **tus** recursos de un DDoS; Trust & Safety actúa cuando el abuso **sale** de recursos de AWS.

#### Socios de AWS

La **AWS Partner Network (APN)** reúne a las empresas que trabajan con AWS ([página](https://aws.amazon.com/partners/)):

- **Proveedores independientes de software** (*independent software vendors*, ISV): crean software que funciona en AWS o con AWS y lo venden, a menudo en AWS Marketplace.
- **Integradores de sistemas** (*system integrators*, SI) y consultoras: diseñan, migran y gestionan soluciones para los clientes.
- **AWS Marketplace**: el catálogo donde los ISV y otros vendedores publican sus productos ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html)).

**Criterio de decisión.** Comprar un producto de software ya hecho: AWS Marketplace o un ISV. Necesitar manos expertas para un proyecto: un integrador de sistemas o consultora de la APN (o AWS Professional Services).

**Ejemplo de negocio.** Un hospital contrata a un integrador de sistemas de la APN para migrar su historia clínica y compra en Marketplace un cortafuegos de un ISV.

**Trampa típica.** Pensar que los socios son parte de AWS: son empresas independientes que AWS reconoce en sus programas.

#### Ventajas de ser socio

Ser socio de AWS da acceso a programas y beneficios para crecer con AWS: **formación y certificación** para socios ([página](https://aws.amazon.com/partners/training/)), **eventos** para socios (por ejemplo, eventos de *matchmaking*) y programas de negocio y de comercialización ([programas](https://aws.amazon.com/partners/programs/)), además de vender a los clientes de AWS a través de AWS Marketplace.

> 🔎 **Investiga tú:** la guía del examen cita los «descuentos por volumen para socios» como ventaja. Las páginas públicas consultadas no detallan esos descuentos. Búscalos en AWS Partner Central o en la página de la [AWS Partner Network](https://aws.amazon.com/partners/).

**Ejemplo de negocio.** Una consultora se une a la APN, forma y certifica a sus técnicos con la formación para socios y conoce clientes nuevos en un evento para socios.

**Trampa típica.** Confundir las ventajas de un socio con las de un cliente: los planes de soporte o la capa gratuita son para clientes; la formación para socios y los eventos de *matchmaking* son ventajas de pertenecer a la APN.

#### AWS Marketplace

**AWS Marketplace** es un catálogo digital seleccionado para encontrar, comprar, desplegar y gestionar software, datos y servicios de terceros. Los cargos van en la **factura de AWS** ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html)). Servicios clave que cita la guía:

| Servicio | Qué ofrece |
|---|---|
| **Gestión de costes** | El panel de *procurement insights* con el coste y los acuerdos de todas las cuentas de la organización, y etiquetas de asignación de costes para seguir el gasto de Marketplace en Cost Explorer ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/cost-and-procurement-insights.html)) |
| **Gobierno** | **Private Marketplace**: catálogos de productos aprobados por cuenta, unidad organizativa u organización; los usuarios solo compran lo autorizado y pueden pedir más ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/private-marketplace-current.html)) |
| **Derechos de uso** (*entitlements*) | Al suscribirte se crean licencias que dan derecho a usar el producto; se pueden ver, seguir su uso y compartir con otras cuentas de la organización ([fuente](https://docs.aws.amazon.com/marketplace/latest/buyerguide/managing-licenses.html)) |

Los precios son variados: prueba gratuita, por hora, mensual, anual o plurianual, y ofertas privadas con precio negociado.

**Ejemplo de negocio.** Un banco crea un Private Marketplace con el software aprobado por seguridad; sus equipos compran allí, el gasto aparece en la factura de AWS y Compras lo sigue en *procurement insights*.

**Trampa típica.** Pensar que Marketplace solo vende AMI: también hay SaaS, contenedores, datos y servicios profesionales. Y que los cargos llegan en una factura aparte del vendedor: van en la factura de AWS (con algunos vendedores de fuera de EE. UU. también llega una factura de impuestos del vendedor).

#### Asistencia técnica de AWS

| Opción | Qué ofrece |
|---|---|
| **AWS Professional Services** | Equipo de AWS que ayuda a diseñar, construir, migrar y gestionar cargas en AWS, con experiencia por sector y soluciones empaquetadas ([página](https://aws.amazon.com/professional-services/)) |
| **Arquitectos de soluciones de AWS** (*solutions architects*) | Expertos de AWS que asesoran sobre cómo diseñar soluciones en AWS |
| **Technical Account Manager** | Contacto técnico asignado, incluido en Enterprise Support y Unified Operations |
| **AWS Partner Network** | Socios que prestan servicios profesionales |

> 🔎 **Investiga tú:** la documentación consultada no describe cómo se asigna un arquitecto de soluciones a un cliente. Pregúntalo en el formulario de [contacto con ventas de AWS](https://aws.amazon.com/contact-us/) y anota la respuesta.

**Criterio de decisión.** Proyecto de transformación con expertos de AWS: Professional Services. Consejo de diseño previo a la compra: un arquitecto de soluciones. Seguimiento técnico continuo: el TAM de tu plan Enterprise. Ayuda puntual con un problema: un caso de soporte.

**Ejemplo de negocio.** Una aerolínea contrata a AWS Professional Services para migrar su sistema de reservas, consulta el diseño con un arquitecto de soluciones y, ya en producción, trabaja con su TAM.

**Trampa típica.** Pedir a AWS Support que diseñe la arquitectura de un proyecto nuevo: Support resuelve incidencias; el diseño y la ejecución de proyectos son de Professional Services o de un socio.

## Puntos clave para el examen

- Bajo demanda (sin compromiso), Savings Plans (USD por hora, 1 o 3 años, recomendado), instancias reservadas (configuración fija), Spot (interrumpible, hasta 90 %), hosts dedicados (licencias ligadas al servidor), instancias dedicadas (aislamiento), reservas de capacidad (capacidad en una zona).
- Reservas Standard: más descuento, no se intercambian, se venden en el Reserved Instance Marketplace. Convertible: se intercambian. Las regionales tienen flexibilidad de zona y tamaño.
- En Organizations, los descuentos se aplican primero a la cuenta compradora y el sobrante se comparte si el uso compartido está activado.
- Entrada de datos: gratis. Salida a internet: se paga (100 GB/mes gratis). Entre Regiones y entre zonas: se paga.
- S3 cobra almacenamiento, solicitudes, recuperación y salida; las clases baratas tienen duración mínima. EBS cobra, en general, lo aprovisionado.
- Budgets avisa (y puede actuar); Cost Explorer analiza; Pricing Calculator estima antes de construir.
- Facturación consolidada: una factura, uso combinado y sin coste. Etiquetas de asignación de costes: generadas por AWS y definidas por el usuario, hay que activarlas; CUR o Data Exports da el detalle.
- Planes: Basic, Business Support+, Enterprise Support (TAM) y Unified Operations. Developer, Business y Enterprise On-Ramp se retiran el 1-1-2027.
- Trusted Advisor completo (incluido costes) desde Business Support+; Health Dashboard para todos; Health API con planes de pago.
- Abusos: AWS Trust & Safety. Socios: ISV, integradores, Marketplace (costes, gobierno con Private Marketplace, derechos de uso). Ayuda experta: Professional Services y arquitectos de soluciones.

## Referencias

- AWS, [opciones de compra de EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html), [Savings Plans](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html) e [instancias reservadas](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html).
- AWS, [precios de EC2 bajo demanda](https://aws.amazon.com/ec2/pricing/on-demand/) y [precios de S3](https://aws.amazon.com/s3/pricing/).
- AWS, [AWS Budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html), [Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html), [Pricing Calculator](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html), [facturación consolidada](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/consolidated-billing.html) y [etiquetas de asignación de costes](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html).
- AWS, [planes de soporte](https://docs.aws.amazon.com/awssupport/latest/user/aws-support-plans.html), [Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html), [AWS Health](https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html) y [AWS Marketplace](https://docs.aws.amazon.com/marketplace/latest/buyerguide/what-is-marketplace.html).
