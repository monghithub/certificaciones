# Laboratorio: asegurar una cuenta nueva de AWS

**Objetivo:** aplicar en una cuenta propia lo que enseña el módulo: proteger el usuario raíz (objetivos 2.3.4 y 2.3.5), dar permisos con el privilegio mínimo a través de grupos y políticas (2.3.1 y 2.3.3), y usar los servicios de auditoría, cumplimiento y recomendaciones (2.2.1, 2.2.5 y 2.4.4).

> **Este laboratorio no se ha ejecutado al redactarlo.** Los pasos parten de la documentación oficial, consultada el 4 de diciembre de 2026. **Replicarlos y validarlos es parte de la práctica.** Si la pantalla o el resultado no coinciden con lo descrito, anota la diferencia, busca la causa en la documentación enlazada y quédate con lo que diga la versión vigente.

## Requisitos previos

- **Cuenta.** Una cuenta de AWS propia, de pruebas, a la que puedas entrar con el usuario raíz. No uses la cuenta de tu empresa: el laboratorio cambia la configuración de seguridad de la cuenta.
- **Región.** Cualquiera; IAM, Artifact y Trusted Advisor son globales y el historial de eventos de CloudTrail es por Región (usa la misma en todo el laboratorio).
- **Una aplicación de autenticación** en el móvil (cualquier aplicación TOTP) o una llave de seguridad FIDO.
- **Permisos.** Las partes 1 y 2 se hacen con el **usuario raíz**, porque son tareas que lo exigen o que crean el primer administrador. El resto, con el usuario administrativo que crearás en la parte 2.

## Estimación de coste y aviso de facturación

| Servicio | Coste | Fuente |
|---|---|---|
| IAM (usuarios, grupos, políticas, política de contraseñas, informe de credenciales) | Sin coste adicional | [IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html) |
| Historial de eventos de CloudTrail | Sin coste | [CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html) |
| AWS Artifact | Documentos y acuerdos gratuitos | [Artifact](https://docs.aws.amazon.com/artifact/latest/ug/what-is-aws-artifact.html) |
| AWS Budgets | Supervisar presupuestos y recibir avisos es gratis; solo cobran las acciones de presupuesto a partir de la tercera y los informes por correo | [Precios de Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/pricing/) |
| Trusted Advisor | Con el plan de soporte Basic, una selección de comprobaciones de seguridad sin coste | [Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html) |

**Coste previsto: 0 USD.** El laboratorio no crea recursos que se cobren por hora.

> **Aviso de facturación.** Eres responsable de lo que uses en tu cuenta. Revisa la página de facturación al terminar.
>
> **Capa gratuita en cuentas nuevas.** Las cuentas nuevas eligen entre un **plan gratuito** (hasta seis meses o hasta agotar los créditos, sin cargos) y un **plan de pago**, y reciben 100 USD en créditos, ampliables con otros 100 USD completando actividades ([fuente](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html)).
>
> **No actives AWS Organizations en este laboratorio.** Según la documentación de IAM Identity Center, en una cuenta del plan gratuito, crear una organización **pasa la cuenta al plan de pago y los créditos caducan inmediatamente** ([fuente](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html)). Por eso este laboratorio usa usuarios de IAM y no la instancia de organización de IAM Identity Center, que es lo que AWS recomienda en un entorno real.

## Parte 0: presupuesto con alerta (antes de nada)

1. Entra en la consola con el usuario raíz y abre **Billing and Cost Management** → **Budgets** → **Create budget**.
2. Elige **Use a template (simplified)** y la plantilla **Zero spend budget**, que avisa cuando el gasto supera los límites de la capa gratuita ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/budget-templates.html)).
3. Escribe tu correo en los destinatarios y pulsa **Create budget**.

**Comprueba:** el presupuesto aparece en la lista. Ten en cuenta que Budgets se actualiza hasta tres veces al día, así que **el aviso puede llegar con retraso** y no detiene el gasto ([fuente](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)).

## Parte 1: proteger el usuario raíz

1. En la barra de navegación, abre el menú con el nombre de la cuenta → **Security credentials**.
2. En **Multi-factor authentication (MFA)**, comprueba si ya hay un dispositivo: AWS exige MFA para el usuario raíz ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html)). Si no lo hay, pulsa **Assign MFA device**, elige **Authenticator app** (o una llave de seguridad), escanea el código QR y escribe **dos códigos seguidos** ([pasos oficiales](https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-virt-mfa-for-root.html)).
3. **Registra un segundo dispositivo** si puedes: se admiten hasta ocho, y así no te quedas fuera si pierdes el móvil.
4. En **Access keys**, comprueba que **no hay ninguna clave de acceso** del usuario raíz. Si la hay y no sabes para qué es, desactívala y bórrala ([buenas prácticas](https://docs.aws.amazon.com/IAM/latest/UserGuide/root-user-best-practices.html)).
5. Tarea exclusiva del usuario raíz: en **Account**, sección **IAM User and Role Access to Billing Information**, pulsa **Edit**, marca **Activate IAM Access** y guarda ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-account-iam.html)). Sin esto, ninguna identidad de IAM ve la facturación, aunque tenga permisos.

**Comprueba:** cierra la sesión y vuelve a entrar como usuario raíz; te debe pedir el código MFA.

## Parte 2: un administrador para el día a día

1. Abre la consola de **IAM** → **Account settings** → **Password policy** → **Edit**. Elige una política propia (por ejemplo, longitud mínima de 14 caracteres y que exija mayúsculas, minúsculas, números y símbolos) y guarda ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html)).
2. **User groups** → **Create group**: nombre `Administradores`, con la política administrada por AWS `AdministratorAccess`.
3. **Users** → **Create user**: nombre `admin-lab`, con acceso a la consola y contraseña propia. Añádelo al grupo `Administradores`. **No** crees claves de acceso.
4. Cierra la sesión del usuario raíz y entra con `admin-lab` usando la URL de inicio de sesión de la cuenta que muestra el panel de IAM. Asígnale MFA desde su página de **Security credentials**.

**Comprueba:** con `admin-lab` puedes abrir IAM y la facturación. Desde aquí, usa solo este usuario.

## Parte 3: privilegio mínimo con grupos y políticas

1. Crea el grupo `Auditores` y adjúntale la política administrada por AWS `SecurityAudit`. Abre la política y fíjate en que solo tiene acciones de lectura (`Get`, `List`, `Describe`).
2. Crea una **política administrada por el cliente** llamada `LeerFacturacion` con el editor visual: servicio **Billing**, nivel de acceso **Read**. Revisa el JSON que genera.
3. Crea el usuario `auditor-lab` con acceso a la consola, sin claves de acceso, y añádelo al grupo `Auditores`. Adjunta la política `LeerFacturacion` **al grupo**, no al usuario.
4. Entra en una ventana privada con `auditor-lab` e intenta crear un usuario de IAM.

**Comprueba:** el intento falla con un error de permisos. Es el privilegio mínimo en acción: el auditor puede leer, pero no cambiar nada.

## Parte 4: auditar y generar informes

1. Con `admin-lab`, abre **CloudTrail** → **Event history**. Filtra por **User name** = `auditor-lab` y localiza el intento fallido de crear un usuario (`CreateUser`, con un código de error). El historial guarda 90 días de eventos de administración por Región ([fuente](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)).
2. En **IAM** → **Credential report**, descarga el informe. Comprueba en el CSV qué usuarios tienen MFA activado y cuáles tienen claves de acceso ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html)).
3. Abre el grupo `Auditores` → pestaña **Last accessed** y mira qué servicios se han usado de verdad ([fuente](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html)).

**Comprueba:** puedes contestar con evidencias «quién intentó crear un usuario y cuándo» (CloudTrail) y «qué usuarios no tienen MFA» (informe de credenciales).

## Parte 5: cumplimiento y recomendaciones

1. Abre **AWS Artifact** → **View reports**. Busca un informe SOC, ábrelo y descárgalo. Puede pedirte aceptar unas condiciones: léelas antes. Cada informe lleva una marca de agua única, así que **compártelo solo con quien deba verlo** ([fuente](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html)).
2. Abre **Trusted Advisor** → **Security**. Revisa comprobaciones como **MFA on root account**, **Root User Access Key** o **Security Groups – Specific Ports Unrestricted** ([lista de comprobaciones de seguridad](https://docs.aws.amazon.com/awssupport/latest/user/security-checks.html)). Con el plan Basic tendrás que **actualizarlas a mano** con el botón de refresco.

**Comprueba:** la comprobación de MFA del usuario raíz sale en verde gracias a la parte 1.

## Equivalente con la AWS CLI (opcional)

La CLI necesita credenciales. **No** crees claves de acceso para practicar: usa **AWS CloudShell** desde la consola con `admin-lab`, que ya tiene credenciales temporales. La CLI usa permisos de IAM igual que la consola, pero la consola además necesita permisos de lectura para mostrar las listas y los paneles.

```bash
# Política de contraseñas de la cuenta
aws iam update-account-password-policy --minimum-password-length 14 \
  --require-symbols --require-numbers --require-uppercase-characters --require-lowercase-characters

# Grupo con una política administrada por AWS
aws iam create-group --group-name Auditores
aws iam attach-group-policy --group-name Auditores \
  --policy-arn arn:aws:iam::aws:policy/SecurityAudit

# Informe de credenciales (se genera y después se descarga en Base64)
aws iam generate-credential-report
aws iam get-credential-report --query Content --output text | base64 --decode
```

Referencia: [AWS CLI para IAM](https://docs.aws.amazon.com/cli/latest/reference/iam/).

## Preguntas para reflexionar

1. **¿Por qué no se crean claves de acceso para el usuario raíz?** *Orientación:* son credenciales de larga duración con acceso total; si se filtran, no hay permiso que las limite. Para la CLI se usa otra identidad con permisos justos o credenciales temporales.
2. **¿Qué parte de este laboratorio es responsabilidad del cliente en el modelo compartido?** *Orientación:* todo: identidades, MFA, permisos y configuración son «seguridad en la nube». AWS protege la infraestructura donde corre IAM.
3. **¿Por qué adjuntar la política al grupo y no al usuario?** *Orientación:* cuando llegue otro auditor, basta con añadirlo al grupo; los permisos se gestionan en un solo sitio.
4. **En una empresa con 40 cuentas, ¿cómo cambiaría la parte 2?** *Orientación:* se usaría AWS Organizations con IAM Identity Center y un proveedor de identidades, en lugar de usuarios de IAM en cada cuenta; y se eliminarían las credenciales raíz de las cuentas miembro.
5. **¿Qué diferencia hay entre lo que viste en CloudTrail y en Trusted Advisor?** *Orientación:* CloudTrail audita lo que pasó (quién hizo qué); Trusted Advisor recomienda qué mejorar según las buenas prácticas.

## Limpieza de recursos

Nada de lo creado se cobra, pero conviene no dejar identidades sin uso:

1. Borra el usuario `auditor-lab` y el grupo `Auditores` (primero quita el usuario del grupo y desvincula las políticas).
2. Borra la política administrada por el cliente `LeerFacturacion`.
3. Decide si conservas `admin-lab` como administrador de tu cuenta de pruebas. Si lo borras, vuelve a necesitar el usuario raíz para crear otro.
4. **Conserva** el MFA del usuario raíz, la política de contraseñas y el presupuesto *Zero spend*: son buenas prácticas permanentes.
5. Si descargaste informes de Artifact, guárdalos de forma segura o bórralos.
