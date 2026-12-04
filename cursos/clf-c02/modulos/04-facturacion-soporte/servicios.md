# Servicios del módulo 04

Servicios, opciones de compra y recursos de la lista de alcance que aparecen en este dominio. La última columna indica cuándo no conviene y qué usar en su lugar. Disponibilidad y condiciones consultadas el 4 de diciembre de 2026.

| Servicio | Caso de uso | Cuándo NO usarlo |
|---|---|---|
| Instancias bajo demanda | Cargas cortas, imprevisibles o de prueba, sin compromiso | Uso estable durante años: Savings Plans |
| Savings Plans | Uso estable de cómputo (EC2, Fargate, Lambda) con compromiso en USD por hora a 1 o 3 años | Cargas interrumpibles: instancias Spot |
| Instancias reservadas | Uso estable de una configuración fija a 1 o 3 años | Si la configuración puede cambiar, AWS recomienda Savings Plans |
| Instancias Spot | Lotes, análisis y procesos que admiten interrupciones | Cargas que no se pueden cortar: bajo demanda o compromiso |
| Hosts dedicados | Licencias por socket, núcleo o máquina virtual y control del servidor físico | Solo aislamiento físico: instancias dedicadas |
| Instancias dedicadas | Hardware dedicado a una sola cuenta, sin control de colocación | Licencias ligadas al servidor: hosts dedicados |
| Reservas de capacidad | Asegurar capacidad en una zona para un evento o carga crítica | Solo buscas descuento: Savings Plans |
| AWS Budgets | Fijar presupuestos y recibir avisos (o aplicar acciones) | Para analizar a fondo el gasto pasado: AWS Cost Explorer |
| AWS Cost Explorer | Ver y analizar el gasto y el uso, con previsión | Para avisos al superar un límite: AWS Budgets; para estimar algo nuevo: AWS Pricing Calculator |
| AWS Pricing Calculator | Estimar el coste de una solución antes de construirla | Para el gasto real: AWS Cost Explorer |
| AWS Organizations | Gestionar varias cuentas con facturación consolidada | En una cuenta del plan gratuito pasa la cuenta al plan de pago; para practicar, una cuenta independiente |
| AWS Cost and Usage Reports | El detalle más completo de coste y uso, entregado en S3 | Para consultas rápidas en pantalla: AWS Cost Explorer |
| AWS Data Exports | Crear exportaciones de datos de facturación (incluido CUR 2.0) | Para ver el gasto en gráficos: AWS Cost Explorer |
| AWS Trusted Advisor | Recomendaciones de costes, seguridad, tolerancia a fallos y límites | Para incidencias de AWS que afectan a tus recursos: AWS Health Dashboard |
| AWS Health Dashboard | Eventos de AWS que afectan a tus recursos y servicios | Para métricas de tus recursos: Amazon CloudWatch |
| AWS Health API | Integrar los eventos de AWS Health con herramientas propias | Con el plan Basic, recibir los eventos con Amazon EventBridge |
| AWS Support Center | Abrir y seguir casos de soporte | Para denunciar abusos de recursos de AWS: el formulario de AWS Trust & Safety |
| AWS Prescriptive Guidance | Guías y patrones para planificar migraciones y modernizaciones | Para una duda concreta: AWS Knowledge Center o AWS re:Post |
| AWS Knowledge Center | Artículos sobre las preguntas más frecuentes | Si no está tu caso: AWS re:Post o un caso de soporte |
| AWS Professional Services | Proyectos de transformación con expertos de AWS | Para una incidencia puntual: un caso de soporte |
| AWS Partner Network | Encontrar ISV e integradores de sistemas | Para comprar software ya hecho: AWS Marketplace |
| Private Marketplace | Limitar las compras de Marketplace a productos aprobados | Para controlar el gasto en general: AWS Budgets |
