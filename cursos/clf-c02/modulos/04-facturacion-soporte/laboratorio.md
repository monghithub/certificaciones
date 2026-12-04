# Laboratorio: controlar y estimar el gasto de una cuenta

**Objetivo:** usar las herramientas de gestión de costes del dominio 4 en tu propia cuenta: crear un presupuesto con avisos (objetivo 4.2.1), analizar el gasto con Cost Explorer (4.2.1), estimar una arquitectura con Pricing Calculator (4.2.2), etiquetar un recurso y activar la etiqueta de asignación de costes (4.2.4), y localizar el plan de soporte, Trusted Advisor y el AWS Health Dashboard (4.3.3 y 4.3.4).

> **Este laboratorio no se ha ejecutado al redactarlo.** Los pasos parten de la documentación oficial, consultada el 4 de diciembre de 2026. **Replicarlos y validarlos es parte de la práctica.** Si la pantalla o el resultado no coinciden con lo descrito, anota la diferencia, busca la causa en la documentación enlazada y quédate con lo que diga la versión vigente.

## Requisitos previos

- **Cuenta.** Tu cuenta de pruebas, idealmente asegurada con el [laboratorio del módulo 02](../02-seguridad-cumplimiento/laboratorio.md). Si hiciste el [laboratorio del módulo 03](../03-tecnologia-servicios/laboratorio.md), Cost Explorer tendrá algo de gasto que mostrar.
- **Permisos.** El usuario `admin-lab` necesita acceso a la facturación: en el módulo 02 se activó el acceso de IAM a la información de facturación con el usuario raíz. Si la consola de Billing and Cost Management muestra «acceso denegado», revisa ese paso.
- **No crees una organización.** En una cuenta del plan gratuito, crear una organización de AWS Organizations pasa la cuenta al plan de pago y los créditos caducan. La facturación consolidada se estudia en la teoría.

## Estimación de coste y aviso de facturación

| Herramienta | Condiciones vigentes | Fuente |
|---|---|---|
| AWS Budgets | Supervisar es gratis; los dos primeros presupuestos con acciones son gratis y cada informe por correo cuesta 0,01 USD. Este laboratorio no usa acciones ni informes | [Precios de Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/) |
| AWS Cost Explorer | La consola es gratis; solo se cobran las llamadas a su API (0,01 USD por solicitud paginada), que este laboratorio no usa | [Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html) |
| AWS Pricing Calculator | Gratuita | [Pricing Calculator](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html) |
| Bucket de S3 vacío para la etiqueta | Un bucket vacío no almacena datos | [Precios de S3](https://aws.amazon.com/s3/pricing/) |

**Coste previsto:** ninguno, si no usas la API de Cost Explorer ni los informes de Budgets.

> **Aviso de facturación.** Eres responsable de lo que uses en tu cuenta. Ninguna de estas herramientas detiene el gasto por sí sola: avisan o estiman.

## Parte 1: un presupuesto mensual con avisos

1. Abre **Billing and Cost Management** → **Budgets** → **Create budget**.
2. Elige **Use a template (simplified)** y la plantilla **Monthly cost budget**, que avisa si superas el importe o si la previsión indica que lo vas a superar ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html)).
3. Nombre `mensual-lab`, importe **5 USD** y tu correo como destinatario. Pulsa **Create budget**.
4. Abre el presupuesto y mira sus **alertas**: anota qué umbrales trae la plantilla y si son de gasto **real** o **previsto**.

**Comprueba:** en la lista aparecen el presupuesto *Zero spend* del módulo 02 y `mensual-lab`. Recuerda que Budgets se actualiza hasta tres veces al día ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)), así que un aviso puede llegar horas después del gasto.

## Parte 2: analizar el gasto con Cost Explorer

1. Abre **Billing and Cost Management** → **Cost Explorer**. Si es la primera vez, se activa al abrirlo y los datos tardan hasta 24 horas en aparecer ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-enable.html)). Al activarlo, AWS configura también Cost Anomaly Detection.
2. Cuando haya datos, elige un periodo de los últimos 3 meses, granularidad **Monthly** y agrupa por **Service**.
3. Cambia la agrupación a **Region** y después a **Usage type**. Busca líneas con `DataTransfer`.
4. Activa la **previsión** (*forecast*) para ver el gasto estimado del mes.

**Comprueba:** ves qué servicios generaron coste (si hiciste el laboratorio 03, EC2 y la dirección IPv4 pública) y la previsión. Anota qué diferencia hay entre lo que muestra Cost Explorer y lo que hace Budgets.

## Parte 3: estimar una arquitectura con Pricing Calculator

1. Abre [calculator.aws](https://calculator.aws/) (no hace falta iniciar sesión) y pulsa **Create estimate**.
2. Añade **Amazon EC2**: una Región europea, una instancia de uso general pequeña Linux encendida todo el mes, con un volumen `gp3` de 8 GB. Compara el precio **On-Demand** con el de un **Compute Savings Plan** a 1 año sin pago por adelantado.
3. Añade **Amazon S3**: 50 GB en S3 Standard, unas miles de solicitudes PUT y GET, y 10 GB de salida a internet al mes.
4. Crea un **grupo** llamado `web` y mete los dos servicios dentro.
5. Revisa el resumen (coste inicial, mensual y anual) y **exporta** la estimación en CSV o PDF ([fuente](https://docs.aws.amazon.com/pricing-calculator/latest/userguide/what-is-pricing-calculator.html)).

**Comprueba:** la estimación muestra los cálculos de cada servicio. Anota cuánto ahorra el Savings Plan frente a bajo demanda en tu Región y qué peso tiene la salida de datos.

## Parte 4: etiquetar y activar una etiqueta de asignación de costes

1. En **S3**, crea un bucket vacío `lab-costes-<tus-iniciales>-<número>` y, en **Tags**, añade la etiqueta `Proyecto = lab-clf`.
2. Espera: la clave puede tardar **hasta 24 horas** en aparecer en la página de etiquetas de asignación de costes ([fuente](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/activating-tags.html)).
3. Abre **Billing and Cost Management** → **Cost allocation tags**, pestaña de etiquetas definidas por el usuario, selecciona `Proyecto` y pulsa **Activate**. La activación puede tardar otras 24 horas.
4. Mira también la pestaña de etiquetas **generadas por AWS** (por ejemplo, `aws:createdBy`), que se activan aparte.

**Comprueba:** `Proyecto` aparece como **Active**. Más adelante podrás agrupar por esa etiqueta en Cost Explorer.

## Parte 5: soporte, Trusted Advisor y AWS Health

1. Abre **Support Center** (búscalo en la barra de búsqueda de la consola) y mira qué plan tienes (normalmente Basic) y qué tipos de caso puedes abrir.
2. Abre **Trusted Advisor**: con Basic verás las comprobaciones de límites de servicio y una selección de las de seguridad y tolerancia a fallos; las de **optimización de costes** aparecen bloqueadas ([fuente](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)).
3. Abre el [AWS Health Dashboard](https://health.aws.amazon.com/health/home) y revisa **Your account health** y **Service health** ([fuente](https://docs.aws.amazon.com/health/latest/ug/what-is-aws-health.html)).
4. Abre **Billing and Cost Management** → **Free Tier** y revisa cuánto crédito y tiempo de plan gratuito te queda.

**Comprueba:** sabes qué plan tienes, qué comprobaciones de Trusted Advisor te faltan por él y dónde mirarías si AWS tuviera una incidencia.

## Preguntas para reflexionar

1. **¿Por qué el presupuesto no evitó por sí solo el gasto del laboratorio 03?** *Orientación:* Budgets avisa; para frenar habría que configurar una acción de presupuesto (por ejemplo, una política de IAM que impida crear recursos) y, aun así, los datos se actualizan pocas veces al día.
2. **Si tu empresa tuviera diez cuentas, ¿cómo verías el gasto de todas en una sola factura?** *Orientación:* con AWS Organizations y su facturación consolidada, gratis, y con etiquetas de asignación de costes para repartir el gasto por proyecto.
3. **¿Qué opción de compra elegirías para un servidor web que estará encendido tres años sin cambios?** *Orientación:* Savings Plans (o una instancia reservada) a 3 años; si pudiera interrumpirse, Spot.
4. **¿Qué herramienta usarías para presentar a dirección el coste de un proyecto que aún no existe?** *Orientación:* AWS Pricing Calculator, exportando la estimación; Cost Explorer solo ve lo ya gastado.
5. **¿Qué plan de soporte necesitarías para tener todas las comprobaciones de Trusted Advisor y usar la AWS Health API?** *Orientación:* Business Support+ como mínimo.

## Limpieza de recursos

1. **Budgets** → selecciona `mensual-lab` → **Delete** (mantén el *Zero spend* del módulo 02).
2. **S3** → borra el bucket `lab-costes-…` (está vacío).
3. Si quieres, desactiva la etiqueta `Proyecto` en **Cost allocation tags**; no tiene coste.
4. Las estimaciones de Pricing Calculator no generan costes; guarda el enlace o el PDF si quieres conservarlas.
5. Al día siguiente, revisa **Billing and Cost Management** → **Bills** para confirmar que no hay cargos inesperados.
