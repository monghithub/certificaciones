# Conceptos de la nube

Este módulo desarrolla el primer dominio del examen, el **24 %** del contenido puntuable: qué ventajas tiene la nube de AWS, con qué principios se diseña, cómo se planifica una migración y cómo cambia la economía de la informática al pasar a la nube.

## El examen

| Dato | Valor |
|---|---|
| Código y versión de la guía | CLF-C02, versión 1.3 (29 de octubre de 2026) |
| Duración | 90 minutos |
| Preguntas | 65: 50 puntuables y 15 sin puntuar, que no se distinguen |
| Tipos | Opción múltiple (una correcta y tres distractores) y respuesta múltiple (dos o más correctas de cinco o más opciones) |
| Resultado | Aprobado o no aprobado, con una puntuación de 100 a 1 000; se aprueba con **700** |
| Modelo | Compensatorio: no hace falta aprobar cada dominio por separado. Las preguntas en blanco cuentan como fallos y no se penaliza contestar |
| Precio | 100 USD, más los impuestos y el cambio de divisa que correspondan |
| Modalidad | En un centro de Pearson VUE o en línea con supervisión |

Fuentes: [guía del examen](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) y [página de la certificación](https://aws.amazon.com/certification/certified-cloud-practitioner/), consultadas el 4 de diciembre de 2026. El examen se ofrece en español de España; la página anuncia que las versiones en italiano y alemán se retiran después del 31 de diciembre de 2026.

**Perfil del candidato.** Hasta seis meses de contacto con el diseño, la implantación o la operación en la nube de AWS. La guía deja **fuera de alcance** programar, diseñar arquitecturas, resolver incidencias, implantar y hacer pruebas de carga o de rendimiento.

## Objetivos de aprendizaje

- **Task 1.1.** Definir las ventajas de la nube de AWS.
- **Task 1.2.** Identificar los principios de diseño de la nube de AWS.
- **Task 1.3.** Entender las ventajas y las estrategias de la migración a la nube de AWS.
- **Task 1.4.** Entender los conceptos de la economía de la nube.

## Mapa de cobertura

| Objetivo | Descripción | Sección |
|---|---|---|
| 1.1.1 | Ventajas de la infraestructura global | [Infraestructura global](#infraestructura-global) |
| 1.1.2 | Alta disponibilidad, elasticidad y agilidad | [Alta disponibilidad, elasticidad y agilidad](#alta-disponibilidad-elasticidad-y-agilidad) |
| 1.2.1 | Pilares del Well-Architected Framework | [Los seis pilares](#los-seis-pilares) |
| 1.2.2 | Diferencias entre los pilares | [Distinguir los pilares](#distinguir-los-pilares) |
| 1.3.1 | Componentes del AWS CAF | [AWS Cloud Adoption Framework](#aws-cloud-adoption-framework) |
| 1.3.2 | Estrategias de migración | [Estrategias de migración](#estrategias-de-migración) |
| 1.4.1 | Costes fijos frente a variables | [Costes fijos y variables](#costes-fijos-y-variables) |
| 1.4.2 | Costes de un entorno local | [Costes de un entorno local](#costes-de-un-entorno-local) |
| 1.4.3 | Estrategias de licencias | [Licencias: BYOL o incluidas](#licencias-byol-o-incluidas) |
| 1.4.4 | Ajuste del tamaño | [Ajuste del tamaño](#ajuste-del-tamaño) |
| 1.4.5 | Ventajas de la automatización | [Automatización](#automatización) |
| 1.4.6 | Economías de escala | [Economías de escala](#economías-de-escala) |

## Teoría

### Tarea 1.1: ventajas de la nube de AWS

La **computación en la nube** es el uso de recursos informáticos (servidores, almacenamiento, bases de datos, red, software) a través de internet y bajo demanda, pagando por lo que se usa. AWS resume su propuesta de valor en [seis ventajas](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html):

| Ventaja (nombre en inglés) | Qué significa |
|---|---|
| Cambiar gasto fijo por gasto variable (*trade fixed expense for variable expense*) | Pagas solo cuando consumes, y solo lo que consumes |
| Aprovechar economías de escala masivas (*benefit from massive economies of scale*) | Consigues un coste variable más bajo del que obtendrías por tu cuenta |
| Dejar de adivinar la capacidad (*stop guessing capacity*) | Usas tanta o tan poca capacidad como necesites y la cambias en minutos |
| Ganar velocidad y agilidad (*increase speed and agility*) | Los recursos nuevos están «a un clic» |
| Dejar de gastar en mantener centros de datos | Te concentras en lo que diferencia a tu negocio, no en la infraestructura |
| Ser global en minutos (*go global in minutes*) | Despliegas tu aplicación en varias Regiones del mundo con pocos clics |

#### Infraestructura global

La infraestructura de AWS se organiza en [Regiones y zonas de disponibilidad](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html):

- **Región** (*AWS Region*): una ubicación física del mundo donde AWS tiene varias zonas de disponibilidad. La [página de infraestructura global](https://aws.amazon.com/about-aws/global-infrastructure/) indica que cada Región tiene **al menos tres** zonas de disponibilidad, independientes y físicamente separadas.
- **Zona de disponibilidad** (*Availability Zone*, AZ): uno o más centros de datos separados, cada uno con alimentación eléctrica, red y conectividad redundantes, en instalaciones distintas.
- **Ubicación de borde** (*edge location*): punto de presencia cercano a los usuarios que usan servicios como Amazon CloudFront para entregar contenido con poca latencia. Se trata con detalle en el módulo 03.

```mermaid
flowchart TB
    subgraph G["🌍 <b>Infraestructura global de AWS</b>"]
        subgraph R["🗺️ <b>Región</b><br/>ubicación física"]
            subgraph A1["🏢 <b>Zona de disponibilidad A</b>"]
                D1["🖥️ <b>Centro de datos</b>"]
            end
            subgraph A2["🏢 <b>Zona de disponibilidad B</b>"]
                D2["🖥️ <b>Centro de datos</b>"]
            end
            subgraph A3["🏢 <b>Zona de disponibilidad C</b>"]
                D3["🖥️ <b>Centro de datos</b>"]
            end
        end
        E["📡 <b>Ubicación de borde</b><br/>cerca de los usuarios"]
    end
    class D1,D2,D3 dato
    class E servicio
```

```nodos
G:
  titulo: Infraestructura global de AWS
  texto: Regiones repartidas por el mundo, cada una con varias zonas de disponibilidad, más ubicaciones de borde cerca de los usuarios.
  enlaces: [{texto: "Infraestructura global", url: "https://aws.amazon.com/about-aws/global-infrastructure/"}]
R:
  concepto: region
A1:
  concepto: zona-de-disponibilidad
A2:
  concepto: zona-de-disponibilidad
A3:
  concepto: zona-de-disponibilidad
D1:
  titulo: Centro de datos
  texto: Una zona de disponibilidad tiene uno o más centros de datos, con alimentación, red y conectividad redundantes.
D2:
  titulo: Centro de datos
  texto: Cada zona está en instalaciones separadas, para que un fallo en una no afecte a las demás.
D3:
  titulo: Centro de datos
  texto: Cada Región tiene al menos tres zonas de disponibilidad.
E:
  concepto: ubicacion-de-borde
```

**Ventajas que pide la guía.** La **velocidad de despliegue** (montar un entorno en otra parte del mundo es cuestión de minutos, no de meses comprando y enviando servidores) y el **alcance global** (servir a los clientes desde una Región cercana, con menos latencia, y cumplir requisitos de residencia de datos eligiendo dónde se guardan).

> 🔎 **Investiga tú:** el número de Regiones y zonas cambia a menudo y las páginas oficiales no coinciden. El 4 de diciembre de 2026, la [página de infraestructura global](https://aws.amazon.com/about-aws/global-infrastructure/) hablaba de 124 zonas de disponibilidad en 39 Regiones geográficas, y la [lista de Regiones](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html) decía que «hay actualmente 34 Regiones» para una cuenta estándar. Mira las dos páginas, averigua a qué se debe la diferencia y no memorices cifras: el examen pregunta por los conceptos.

**Criterio de decisión.**

| Escenario | Qué aprovechar |
|---|---|
| Abrir la tienda online en Japón en una semana | Una Región cercana a los clientes japoneses: alcance global y velocidad de despliegue |
| Los datos de los clientes alemanes deben quedarse en la UE | Elegir una Región de la UE (los datos se guardan donde tú decides) |
| Servir imágenes con poca latencia a todo el mundo | Ubicaciones de borde con Amazon CloudFront |

**Ejemplo de negocio.** Una editorial española lanza su app en México. En su centro de datos propio habría tenido que comprar servidores, esperar la entrega y alquilar espacio en un proveedor local. En AWS despliega la misma configuración en una Región de América en una tarde.

**Trampa típica.** Confundir Región con zona de disponibilidad: la Región es la ubicación geográfica y contiene varias zonas; la zona es uno o más centros de datos.

#### Alta disponibilidad, elasticidad y agilidad

| Concepto | Qué significa | Cómo se consigue en AWS |
|---|---|---|
| **Alta disponibilidad** (*high availability*) | El sistema sigue dando servicio aunque falle una parte | Repartir la aplicación entre **varias zonas de disponibilidad**: AWS indica que así es más disponible y tolerante a fallos que en un solo centro de datos |
| **Elasticidad** (*elasticity*) | La capacidad crece y se reduce con la demanda, de forma automática | AWS Auto Scaling añade o quita recursos según la carga (módulo 03) |
| **Agilidad** (*agility*) | Probar, lanzar y cambiar rápido y con poco coste | Los recursos están disponibles en minutos y se borran cuando ya no hacen falta |

**Ejemplo resuelto de elasticidad.** Una tienda necesita 4 servidores en un día normal y 20 durante el Black Friday (3 días al año).

- **En local**, compra para el pico: 20 servidores todo el año. Usa de media `(4 × 362 + 20 × 3) / 365 ≈ 4,1` servidores, así que la mayor parte de la capacidad está parada.
- **En la nube**, con elasticidad, paga unos `4 × 362 + 20 × 3 = 1 508` servidores-día en lugar de `20 × 365 = 7 300`: alrededor de una quinta parte.

**Criterio de decisión.**

| Escenario | Concepto |
|---|---|
| «Si se cae un centro de datos, la web debe seguir funcionando» | Alta disponibilidad (varias zonas) |
| «La demanda se multiplica por cinco en campaña» | Elasticidad |
| «Queremos probar una idea esta semana y tirarla si no funciona» | Agilidad |

**Trampa típica.** Confundir elasticidad con escalabilidad a secas: la escalabilidad es poder crecer; la elasticidad es crecer **y decrecer** automáticamente según la demanda. Y la alta disponibilidad no la da tener muchos servidores en la misma zona: hay que repartirlos entre zonas.

### Tarea 1.2: principios de diseño

#### Los seis pilares

El [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html) reúne buenas prácticas y un conjunto de preguntas para evaluar si una arquitectura se ajusta a ellas. Se basa en **seis pilares**:

| Pilar | Definición de AWS (resumida) | Pregunta que responde |
|---|---|---|
| **Excelencia operativa** (*operational excellence*) | Dar soporte al desarrollo, ejecutar las cargas de trabajo de forma eficaz, entender su operación y mejorar continuamente los procesos | ¿Cómo operamos y mejoramos el sistema? |
| **Seguridad** (*security*) | Usar la nube para proteger datos, sistemas y activos | ¿Cómo protegemos la información? |
| **Fiabilidad** (*reliability*) | Que la carga de trabajo haga su función correcta y consistentemente cuando se espera | ¿Se recupera de los fallos y funciona como debe? |
| **Eficiencia del rendimiento** (*performance efficiency*) | Usar los recursos con eficiencia para cumplir los requisitos y mantenerla cuando cambian la demanda y la tecnología | ¿Usamos el recurso adecuado para la carga? |
| **Optimización de costes** (*cost optimization*) | Ofrecer valor de negocio al menor precio | ¿Pagamos solo lo necesario? |
| **Sostenibilidad** (*sustainability*) | Reducir el consumo de energía y aumentar la eficiencia, maximizando el aprovechamiento de lo aprovisionado y minimizando los recursos totales | ¿Reducimos el impacto ambiental? |

La herramienta **AWS Well-Architected Tool**, gratuita en la consola, revisa una carga de trabajo contra estas buenas prácticas con preguntas por pilar ([fuente](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html)).

#### Distinguir los pilares

Las preguntas del examen describen una preocupación y piden el pilar. Fíjate en la palabra clave:

| Escenario | Pilar |
|---|---|
| Automatizar los despliegues y aprender de cada incidencia | Excelencia operativa |
| Cifrar los datos y dar a cada persona solo los permisos que necesita | Seguridad |
| Recuperarse sola si falla una zona de disponibilidad | Fiabilidad |
| Cambiar a un tipo de instancia más adecuado para la carga | Eficiencia del rendimiento |
| Apagar los entornos de pruebas por la noche para no pagar | Optimización de costes |
| Usar menos recursos para reducir la huella energética | Sostenibilidad |

**Compromisos entre pilares.** AWS explica que los pilares pueden entrar en conflicto: en un entorno de desarrollo se puede sacrificar fiabilidad para ahorrar costes, y en uno crítico se acepta más coste para ganar fiabilidad. La seguridad y la excelencia operativa, en general, no se sacrifican.

**Ejemplo de negocio.** Una aseguradora revisa su aplicación de partes con la Well-Architected Tool. Salen tres riesgos: todo está en una sola zona (**fiabilidad**), los servidores de pruebas funcionan 24 horas (**costes**) y varios empleados comparten un usuario con permisos de administrador (**seguridad**).

**Trampa típica.** Confundir **fiabilidad** con **eficiencia del rendimiento**: la primera trata de funcionar bien y recuperarse de los fallos; la segunda, de usar los recursos adecuados con eficiencia. Y recordar que son **seis** pilares: la sostenibilidad también cuenta.

### Tarea 1.3: migración a la nube

#### AWS Cloud Adoption Framework

El [AWS Cloud Adoption Framework](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html) (AWS CAF) reúne la experiencia y las buenas prácticas de AWS para ayudar a una organización a transformarse digitalmente con la nube. Sus componentes:

| Componente | Contenido |
|---|---|
| **Resultados de negocio** | Menor riesgo de negocio; mejor desempeño ambiental, social y de gobierno (ESG); más ingresos; más eficiencia operativa |
| **Dominios de transformación** | Tecnología → procesos → organización → producto: cada uno habilita el siguiente |
| **Seis perspectivas** | Negocio, personas y gobierno (capacidades de negocio); plataforma, seguridad y operaciones (capacidades técnicas) |
| **Cuatro fases** | *Envision* (visualizar), *Align* (alinear), *Launch* (lanzar) y *Scale* (escalar), iterativas |

```mermaid
flowchart LR
    T["⚙️ <b>Tecnología</b><br/>migrar y modernizar"] --> P["🔁 <b>Procesos</b><br/>digitalizar y automatizar"]
    P --> O["👥 <b>Organización</b><br/>modelo operativo"]
    O --> PR["📦 <b>Producto</b><br/>nuevos modelos de negocio"]
    PR --> RES["🎯 <b>Resultados de negocio</b><br/>menos riesgo, ESG, ingresos, eficiencia"]
    class T,P,O,PR proceso
    class RES decision
```

```nodos
T:
  titulo: Transformación tecnológica
  texto: Usar la nube para migrar y modernizar la infraestructura, las aplicaciones y las plataformas de datos y analítica antiguas.
  enlaces: [{texto: "Acelerar los resultados de negocio (AWS CAF)", url: "https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/accelerating-business-outcomes.html"}]
P:
  titulo: Transformación de procesos
  texto: Digitalizar, automatizar y optimizar las operaciones del negocio, por ejemplo con analítica o aprendizaje automático.
O:
  titulo: Transformación organizativa
  texto: Repensar el modelo operativo, con equipos organizados por productos y flujos de valor y métodos ágiles.
PR:
  titulo: Transformación del producto
  texto: Repensar el modelo de negocio con nuevas propuestas de valor y nuevos modelos de ingresos.
RES:
  concepto: aws-caf
```

| Perspectiva | De qué se ocupa | Partes interesadas habituales |
|---|---|---|
| **Negocio** | Que las inversiones en la nube aceleren la transformación y los resultados de negocio | CEO, CFO, COO, CIO, CTO |
| **Personas** | Puente entre tecnología y negocio: cultura, estructura, liderazgo y plantilla | CIO, COO, CTO, director de nube |
| **Gobierno** | Orquestar las iniciativas maximizando beneficios y reduciendo riesgos | CIO, CTO, CFO, responsable de datos, responsable de riesgos |
| **Plataforma** | Una plataforma de nube híbrida escalable, modernizar y crear soluciones nativas | CTO, arquitectos, ingenieros |
| **Seguridad** | Confidencialidad, integridad y disponibilidad de los datos y cargas | CISO, responsable de cumplimiento, auditoría interna |
| **Operaciones** | Que los servicios en la nube se presten al nivel que necesita el negocio | Responsables de infraestructura y operaciones, SRE |

Fuentes: [capacidades fundacionales](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/foundational-capabilities.html) y [recorrido de transformación](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/your-cloud-transformation-journey.html) (publicación del 22 de noviembre de 2021, consultada el 4 de diciembre de 2026).

**Criterio de decisión.**

| Escenario | Perspectiva |
|---|---|
| La plantilla teme perder su puesto y necesita formación | Personas |
| El CFO quiere un caso de negocio de la migración | Negocio |
| Hay que controlar el gasto y los riesgos de las iniciativas | Gobierno |
| Hay que cumplir requisitos de cifrado y auditoría | Seguridad |
| Hay que acordar niveles de servicio y vigilar la operación | Operaciones |

**Ejemplo de negocio.** Una cadena de supermercados empieza en *Envision* identificando que la venta online es la prioridad; en *Align* descubre que nadie sabe operar en la nube (personas) y que falta una política de costes (gobierno); en *Launch* lanza un piloto con una sola tienda online; en *Scale* lo extiende a todo el país.

**Trampa típica.** Confundir las seis **perspectivas del CAF** con los seis **pilares del Well-Architected**: el CAF trata de cómo adoptar la nube como organización; el Well-Architected, de cómo diseñar bien una carga de trabajo. Solo la seguridad aparece en los dos.

#### Estrategias de migración

AWS define [siete estrategias de migración](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html), las **7 R**:

| Estrategia | Qué se hace | Cuándo |
|---|---|---|
| **Retire** (retirar) | Dar de baja o archivar la aplicación | No aporta valor; por ejemplo, aplicaciones sin conexiones en 90 días |
| **Retain** (mantener) | Dejarla donde está, de momento | Residencia de datos, riesgo alto, dependencias, se renovó hace poco |
| **Rehost** (*lift and shift*) | Moverla tal cual, sin cambios | Migrar muchos servidores rápido |
| **Relocate** (reubicar) | Trasladar muchos servidores de una plataforma local a su versión en la nube, o mover recursos a otra VPC, Región o cuenta, sin comprar hardware, reescribir ni cambiar la operación | Es la vía más rápida porque no cambia la arquitectura |
| **Repurchase** (*drop and shop*) | Cambiarla por otra versión u otro producto, a menudo SaaS | Reducir mantenimiento, infraestructura y licencias |
| **Replatform** (*lift, tinker, and shift*) | Moverla con alguna optimización, como pasar a una base de datos gestionada | Aprovechar algo de la nube sin rediseñar |
| **Refactor** (rearquitecturar) | Cambiar la arquitectura para usar capacidades nativas de la nube | Agilidad, rendimiento y escalabilidad; es la más compleja |

AWS recomienda, en migraciones grandes, **rehost, replatform, relocate y retire**, y modernizar después: refactorizar durante la migración es lo más complejo.

**Replicación de bases de datos.** La guía la cita como estrategia de migración. **AWS Database Migration Service** (AWS DMS) migra bases de datos relacionales, almacenes de datos, NoSQL y otros, y puede hacer migraciones de una vez o **replicar los cambios en curso** para mantener origen y destino sincronizados ([fuente](https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html)). Así, la base de datos de origen sigue en servicio mientras se migra y el corte final es breve. Si el motor cambia (por ejemplo, de Oracle a PostgreSQL), **AWS Schema Conversion Tool** (AWS SCT) convierte el esquema.

**Recursos para el viaje de migración** (servicios de la lista de alcance):

| Recurso | Para qué | Disponibilidad (4-12-2026) |
|---|---|---|
| **Migration Evaluator** | Caso de negocio: compara el coste total del entorno local con el coste previsto en AWS; sin coste | Disponible |
| **AWS Application Migration Service**, ahora **AWS Transform MGN** | Servicio que automatiza el *lift and shift* de servidores físicos, virtuales o de otra nube, con cortes de minutos | Disponible; renombrado en junio de 2026 |
| **AWS DMS** y **AWS SCT** | Migrar y replicar bases de datos; convertir esquemas | Disponibles |
| **AWS Migration Hub** | Seguimiento centralizado de la migración | **Cerrado a clientes nuevos** desde el 7-11-2025; AWS remite a AWS Transform |
| **AWS Application Discovery Service** | Descubrir los servidores y sus dependencias | **Cerrado a clientes nuevos**; AWS remite a AWS Transform |

> **Nombres vigentes (consultado el 4 de diciembre de 2026).** Las páginas de [Migration Hub](https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html) y de [Application Discovery Service](https://docs.aws.amazon.com/application-discovery/latest/userguide/what-is-appdiscovery.html) avisan de que no admiten clientes nuevos y remiten a **AWS Transform**, un servicio que acelera la migración y la modernización con IA agéntica. Los dos siguen en la lista de alcance del examen: si una pregunta los describe, son la respuesta esperada; para un proyecto nuevo, mira AWS Transform. Además, [AWS Application Migration Service pasó a llamarse **AWS Transform MGN**](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-transform-mgn-rebrand/) en junio de 2026, sin cambiar sus capacidades: la guía del examen aún no usa ninguno de los dos nombres, y en las preguntas puede aparecer el antiguo.

**Ejemplo de principio a fin.** Una empresa de logística tiene 300 servidores. Con Migration Evaluator prepara el caso de negocio. Retira 40 aplicaciones sin uso, mantiene 10 que dependen de una máquina del almacén, mueve 200 tal cual con AWS Transform MGN, antes Application Migration Service (rehost) y pasa su base de datos de pedidos a Amazon RDS con AWS DMS replicando los cambios en curso (replatform), con un corte de minutos un domingo de madrugada. Un año después refactoriza el módulo de rutas.

**Trampa típica.** Elegir **refactor** porque «es lo más moderno» cuando el enunciado pide migrar rápido y con poco riesgo: ahí encaja rehost. Y confundir **repurchase** (cambiar a un SaaS) con **replatform** (mover con pequeñas optimizaciones).

### Tarea 1.4: economía de la nube

#### Costes fijos y variables

- **Gasto de capital** (*CapEx*): inversión por adelantado en activos (comprar servidores, construir una sala). Es un **coste fijo**: se paga aunque no se use.
- **Gasto operativo** (*OpEx*): se paga a medida que se usa. En la nube los costes son **variables**: pagas solo cuando consumes, y solo lo que consumes.

AWS lo resume como «cambiar gasto fijo por gasto variable», y añade que, gracias a las economías de escala, el gasto variable es mucho menor que el que tendrías haciéndolo por tu cuenta ([fuente](https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/key-principles.html); *whitepaper* marcado por AWS como de referencia histórica).

**Ejemplo resuelto.** Un estudio de diseño necesita un servidor potente para renderizar 10 días al mes.

- Comprarlo cuesta lo mismo se use o no: un coste fijo.
- En la nube paga solo las horas de esos 10 días. Si el precio por hora fuera 2 € y lo usa 8 horas al día: `10 × 8 × 2 = 160 €` al mes, y 0 € el mes que no tiene encargos. (Precio de ejemplo para el cálculo, no una tarifa real.)

**Trampa típica.** Pensar que la nube elimina todos los costes fijos o que siempre es más barata: elimina la inversión por adelantado, pero hay que gestionar el consumo, y AWS también ofrece descuentos por compromiso (módulo 04).

#### Costes de un entorno local

Un entorno propio (*on-premises*) tiene costes que no se ven en el precio del servidor. Migration Evaluator los agrupa así al comparar el coste total de propiedad (TCO) a 1 y 3 años ([fuente](https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html)):

| Grupo | Ejemplos |
|---|---|
| Servidores y almacenamiento | Compra, renovación cada pocos años, discos |
| Software, licencias y soporte | Sistemas operativos, bases de datos, contratos de mantenimiento |
| Instalaciones y mantenimiento | Armarios (*rack*), infraestructura, electricidad y espacio (*real estate*) |

A eso se suman las personas que instalan, parchean y vigilan el hardware, y la capacidad comprada para el pico que pasa la mayor parte del año parada.

**Ejemplo de negocio.** Una gestoría compara solo el precio de un servidor nuevo con la factura mensual de AWS y concluye que la nube es cara. Al sumar la electricidad, la refrigeración, el alquiler del cuarto de servidores y las horas de su técnico, el resultado cambia.

**Trampa típica.** Comparar solo el precio del hardware: el TCO incluye instalaciones, energía, licencias, soporte y personal.

#### Licencias: BYOL o incluidas

| Modelo | Qué es | Cuándo conviene |
|---|---|---|
| **Trae tu propia licencia** (*Bring Your Own License*, BYOL) | Reutilizar en la nube licencias que ya se tienen | Hay licencias compradas que se pueden aprovechar y su contrato lo permite |
| **Licencia incluida** (*license included*) | El precio de la instancia incluye la licencia, por ejemplo de Windows Server o SQL Server en Amazon EC2 o Amazon RDS | No hay licencias o se quiere pagar por uso sin gestionarlas |

AWS indica que BYOL permite ahorrar reaprovechando el inventario de licencias, y **AWS License Manager** ayuda a gestionar las licencias y sus reglas ([fuente](https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html)).

**Ejemplo de negocio.** Un despacho tiene licencias de SQL Server compradas hace un año: si sus condiciones lo permiten, las trae a AWS (BYOL). Una startup sin licencias elige instancias con licencia incluida y paga por hora.

**Trampa típica.** Suponer que cualquier licencia local se puede llevar a la nube: depende de las condiciones del fabricante.

> 🔎 **Investiga tú:** las condiciones de BYOL dependen del producto y de su contrato de licencia. Consulta las [preguntas frecuentes de Microsoft en AWS](https://aws.amazon.com/windows/faq/) y averigua qué versiones de Windows Server se pueden traer con BYOL y con qué requisitos.

#### Ajuste del tamaño

El **ajuste del tamaño** (*rightsizing*) consiste en adaptar el tipo y el tamaño de los recursos a lo que la carga de trabajo necesita de verdad. **AWS Compute Optimizer** analiza la configuración y las métricas de uso y da recomendaciones de ajuste del tamaño y detecta recursos ociosos, para decidir si mover, redimensionar, parar o borrar ([fuente](https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html)).

**Ejemplo resuelto.** Un servidor con 16 vCPU usa de media el 10 % de la CPU, con picos del 25 %. Un tamaño de 8 vCPU lo dejaría al 20 % de media y al 50 % en los picos, con margen. Si el precio es proporcional al tamaño, el coste se reduce a la mitad.

**Trampa típica.** Ajustar mirando solo la media: hay que mirar los picos para no quedarse corto.

#### Automatización

Automatizar es definir y ejecutar las tareas con código en lugar de a mano. Con **infraestructura como código** (*IaC*), por ejemplo con AWS CloudFormation, una plantilla describe los recursos y el servicio los crea y configura ([fuente](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)). Ventajas que destaca AWS:

- **Menos tiempo de gestión** y más tiempo para la aplicación.
- **Repetible y coherente:** la misma plantilla crea los mismos recursos en varias Regiones.
- **Control de cambios:** las plantillas son texto y se versionan como el código.
- **Menos errores manuales** y entornos que se crean y se borran enteros, lo que también ahorra costes.

**Ejemplo de negocio.** Una agencia crea para cada cliente el mismo entorno de pruebas. Con una plantilla lo levanta en minutos, sin olvidar pasos, y lo borra al acabar el proyecto para no pagarlo.

**Trampa típica.** Pensar que automatizar solo sirve para ir más rápido: también da coherencia, trazabilidad y ahorro.

#### Economías de escala

AWS compra y opera infraestructura para cientos de miles de clientes, y ese volumen le permite costes por unidad más bajos. Por eso afirma que con la nube «consigues un coste variable más bajo del que obtendrías por tu cuenta» ([fuente](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html)). Además, el precio por unidad de algunos servicios baja cuanto más se usa (por ejemplo, la transferencia de datos de salida por GB).

**Ejemplo de negocio.** Un hospital pequeño no puede negociar el precio de la electricidad, del hardware ni de la seguridad física que consigue un proveedor que compra a escala mundial; al usar la nube, se beneficia indirectamente de esos precios.

**Trampa típica.** Confundir las economías de escala (el proveedor es más barato por su tamaño) con la **elasticidad** (tu capacidad sigue a tu demanda).

## Puntos clave para el examen

- Seis ventajas de la nube: gasto variable, economías de escala, no adivinar la capacidad, velocidad y agilidad, no mantener centros de datos, global en minutos.
- Región → varias zonas de disponibilidad (al menos tres) → uno o más centros de datos. Alta disponibilidad: repartir entre zonas.
- Elasticidad: crecer **y** decrecer con la demanda.
- Well-Architected: seis pilares (excelencia operativa, seguridad, fiabilidad, eficiencia del rendimiento, optimización de costes y sostenibilidad).
- CAF: seis perspectivas (negocio, personas, gobierno, plataforma, seguridad, operaciones) y fases *Envision*, *Align*, *Launch* y *Scale*.
- 7 R: retire, retain, rehost, relocate, repurchase, replatform y refactor. Rehost es el más rápido; refactor, el más complejo.
- AWS DMS replica los cambios en curso para migrar con poco corte; AWS SCT convierte el esquema si cambia el motor.
- CapEx (fijo, por adelantado) frente a OpEx (variable, por uso). El TCO local incluye instalaciones, energía, licencias y personal.
- BYOL reutiliza licencias; licencia incluida paga la licencia con el recurso. Compute Optimizer recomienda el ajuste del tamaño.

## Referencias

- AWS, [guía del examen CLF-C02](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) y [página de la certificación](https://aws.amazon.com/certification/certified-cloud-practitioner/).
- AWS, [seis ventajas de la nube](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/six-advantages-of-cloud-computing.html) e [infraestructura global](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/global-infrastructure.html).
- AWS, [pilares del Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html).
- AWS, [AWS Cloud Adoption Framework](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html).
- AWS Prescriptive Guidance, [estrategias de migración](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html) y [Migration Evaluator](https://docs.aws.amazon.com/prescriptive-guidance/latest/migration-tools/business-case-migration-evaluator.html).
- AWS, [AWS DMS](https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html), [AWS License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/license-manager.html), [AWS Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html) y [AWS CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).
