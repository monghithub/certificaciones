# Trampas habituales del módulo 04

| Objetivo | Trampa | Lo correcto |
|---|---|---|
| 4.1.1 | Una instancia reservada es una máquina apartada para ti | Es un descuento de facturación; para asegurar capacidad, reservas de capacidad o una reserva zonal |
| 4.1.1 | Usar Spot para una base de datos de producción | Spot se puede interrumpir con dos minutos de aviso; solo para cargas que lo admiten |
| 4.1.1 | Hosts dedicados e instancias dedicadas son lo mismo | Los hosts dan control del servidor y admiten licencias por socket o núcleo; las instancias dedicadas solo aíslan |
| 4.1.2 | Una reserva Standard se intercambia por otra familia | Solo se modifica en parte o se vende en el Reserved Instance Marketplace; el intercambio es de las Convertible |
| 4.1.2 | Una reserva se renueva sola al acabar el plazo | No se renueva: la instancia sigue a precio bajo demanda |
| 4.1.3 | Las reservas sobrantes de una cuenta se pierden | Con el uso compartido activado, el descuento sobrante pasa a otras cuentas de la organización |
| 4.1.4 | Subir datos a AWS es caro | La entrada desde internet no se cobra; se paga la salida y el tráfico entre zonas y Regiones |
| 4.1.4 | El tráfico entre zonas de la misma Región es gratis | Se cobra en cada sentido; solo es gratis dentro de la misma zona con direcciones privadas |
| 4.1.5 | La clase con menor precio por GB es siempre la más barata | Las duraciones mínimas, el tamaño mínimo y la recuperación pueden encarecerla |
| 4.2.1 | Cost Explorer envía alertas al superar un límite | Eso es AWS Budgets; Cost Explorer analiza |
| 4.2.1 | Un presupuesto detiene el gasto | Solo avisa, salvo que configures una acción de presupuesto |
| 4.2.2 | Estimar un proyecto nuevo con Cost Explorer | Cost Explorer muestra el gasto real; para estimar, AWS Pricing Calculator |
| 4.2.3 | La facturación consolidada tiene coste o mezcla recursos | Es gratis y cada cuenta conserva sus recursos; solo se unifica el pago |
| 4.2.4 | Las etiquetas aparecen solas en Cost Explorer | Hay que activarlas como etiquetas de asignación de costes, y tardan hasta 24 horas |
| 4.3.1 | Fiarse de un tutorial antiguo | Prevalece la documentación vigente del servicio |
| 4.3.2 | re:Post da respuestas con plazo garantizado | Es una comunidad; los plazos son de los planes de soporte de pago |
| 4.3.3 | El plan Basic incluye casos técnicos | Solo cuenta, facturación y cuotas; los casos técnicos empiezan en Business Support+ |
| 4.3.3 | Business Support+ incluye un TAM | El TAM empieza en Enterprise Support |
| 4.3.3 | Recomendar Developer o Business a un cliente nuevo | Se retiran el 1-1-2027; la opción es Business Support+ |
| 4.3.4 | Las comprobaciones de costes de Trusted Advisor vienen con Basic | Basic solo da límites de servicio y una selección de seguridad y tolerancia a fallos |
| 4.3.4 | El Health Dashboard es de pago | Es gratis para todos; la Health API requiere un plan de pago |
| 4.3.5 | Denunciar un abuso con un caso de soporte | Se denuncia a AWS Trust & Safety con el formulario de abusos |
| 4.3.6 | Los socios son parte de AWS | Son empresas independientes (ISV, integradores) reconocidas en la APN |
| 4.3.7 | Los planes de soporte son una ventaja de ser socio | Son para clientes; las ventajas de socio son formación, eventos y programas |
| 4.3.8 | Marketplace solo vende AMI | También SaaS, contenedores, datos y servicios; con gobierno (Private Marketplace) y derechos de uso |
| 4.3.8 | Las compras de Marketplace llegan en una factura aparte | Van en la factura de AWS |
| 4.3.9 | Pedir a AWS Support que diseñe un proyecto | El diseño y la ejecución son de Professional Services, arquitectos de soluciones o socios |
