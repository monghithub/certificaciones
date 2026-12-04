# Laboratorio: un servidor web en EC2 y un archivo en S3

**Objetivo:** ver con tus propios ojos las piezas básicas del dominio 3: la VPC por defecto y sus subredes en varias zonas (objetivos 3.2.1 y 3.5.1), un grupo de seguridad (3.5.2), una instancia de EC2 de uso general (3.3.1), un *bucket* de S3 con clases de almacenamiento y una regla de ciclo de vida (3.6.1, 3.6.2 y 3.6.6), y la diferencia entre hacerlo en la consola o con la CLI (3.1.1 y 3.1.2).

> **Este laboratorio no se ha ejecutado al redactarlo.** Los pasos parten de la documentación oficial, consultada el 4 de diciembre de 2026. **Replicarlos y validarlos es parte de la práctica.** Si la pantalla o el resultado no coinciden con lo descrito, anota la diferencia, busca la causa en la documentación enlazada y quédate con lo que diga la versión vigente.

## Requisitos previos

- **Cuenta.** Una cuenta de AWS de pruebas, idealmente asegurada con el [laboratorio del módulo 02](../02-seguridad-cumplimiento/laboratorio.md) (MFA en el usuario raíz, usuario `admin-lab` y presupuesto *Zero spend*).
- **Región.** Una sola durante todo el laboratorio (por ejemplo, Europa (Irlanda) o Europa (España)). Apúntala: la limpieza se hace en esa Región.
- **Permisos.** Entra con `admin-lab`. En un equipo real bastaría con permisos sobre EC2, VPC (lectura) y S3; la consola pide además permisos de lectura para mostrar las listas.

## Estimación de coste y aviso de facturación

| Recurso | Condiciones vigentes | Fuente |
|---|---|---|
| Instancia EC2 | Los tipos marcados como *Free tier eligible* (por ejemplo, `t3.micro` o `t4g.micro`) los cubre la capa gratuita, que dura 6 meses o hasta agotar los créditos (100 USD al crear la cuenta, ampliables hasta 200 USD) | [EC2 y la capa gratuita](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html) |
| Volumen EBS de la instancia | Los tipos `gp2` y `gp3` están marcados como *Free tier eligible* | [EC2 y la capa gratuita](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-free-tier-usage.html) |
| Dirección IPv4 pública | AWS cobra todas las direcciones IPv4 públicas, también las de las instancias en marcha | [Direcciones IP de la VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html) |
| Amazon S3 | Unos pocos ficheros pequeños durante una hora tienen un coste insignificante | [Precios de S3](https://aws.amazon.com/s3/pricing/) |

**Coste previsto:** unos céntimos como mucho, que cubren los créditos, **si limpias al terminar**. La instancia y su IP pública se cobran **por hora** mientras existan.

> **Aviso de facturación.** Eres responsable de lo que uses en tu cuenta. Comprueba antes de empezar que el presupuesto del laboratorio del módulo 02 sigue activo y, al terminar, revisa la página de facturación. La alerta avisa, pero no detiene el gasto.

## Parte 1: mirar la VPC por defecto

1. Abre la consola de **VPC** → **Your VPCs**. Verás una VPC marcada como **Default VPC**: cada Región tiene una, ya preparada ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html)).
2. Abre **Subnets** y filtra por esa VPC. Anota cuántas subredes hay y en qué **zona de disponibilidad** está cada una.
3. Abre **Route tables**, elige la de la VPC por defecto y mira sus rutas: una ruta local para la VPC y una ruta `0.0.0.0/0` hacia un **internet gateway** (`igw-…`).
4. Abre la VPC y su **Resource map** para ver el conjunto en un diagrama.

**Comprueba:** hay una subred por zona de disponibilidad, y todas son **públicas** porque su tabla de rutas tiene una ruta directa al internet gateway ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html)).

## Parte 2: un servidor web en EC2

1. Abre la consola de **EC2** → **Launch instance**. Nombre: `web-lab`.
2. **AMI:** Amazon Linux, la que esté marcada como *Free tier eligible*.
3. **Tipo de instancia:** uno marcado como *Free tier eligible*, de **uso general** (familia T). Fíjate en cuántas vCPU y cuánta memoria tiene.
4. **Par de claves:** *Proceed without a key pair*. No vas a entrar por SSH.
5. **Red:** la VPC por defecto, con **Auto-assign public IP** activado. En **Firewall (security groups)** crea un grupo de seguridad `web-lab-sg` con **una sola regla de entrada: HTTP (puerto 80) desde cualquier lugar**. Quita la regla de SSH si la consola la añade.
6. En **Advanced details** → **User data**, pega este *script*, que se ejecuta al arrancar la instancia ([fuente](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html)):

   ```bash
   #!/bin/bash
   dnf install -y httpd
   echo "<h1>Hola desde $(hostname -f)</h1>" > /var/www/html/index.html
   systemctl enable --now httpd
   ```

7. Lanza la instancia y espera a que su estado sea **Running** y pase las comprobaciones de estado.
8. Copia su **Public IPv4 address** y ábrela en el navegador con `http://` (no `https://`).

**Comprueba:** ves «Hola desde…». En la pestaña **Networking** de la instancia, anota la **subred** y la **zona de disponibilidad**: coinciden con una de las de la parte 1.

## Parte 3: el grupo de seguridad en acción

1. Edita las reglas de entrada de `web-lab-sg` y **borra la regla HTTP**.
2. Recarga la página en el navegador.
3. Vuelve a añadir la regla HTTP.

**Comprueba:** sin la regla, la página no carga; con ella, vuelve a cargar. No has tenido que añadir ninguna regla de salida para la respuesta, porque los grupos de seguridad **tienen estado** ([fuente](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html)).

## Parte 4: un bucket de S3 con ciclo de vida

1. Abre la consola de **S3** → **Create bucket**. El nombre debe ser único en todo AWS: por ejemplo, `lab-clf-<tus-iniciales>-<número>`. Deja **Block all public access** activado.
2. Sube un fichero de texto cualquiera. Abre el objeto y mira su **Storage class** (S3 Standard) y su **Server-side encryption** (SSE-S3, aplicado automáticamente) ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryption.html)).
3. Sube un segundo fichero eligiendo en **Properties** la clase **S3 Standard-IA**.
4. En el *bucket*, pestaña **Management** → **Create lifecycle rule**. Nombre `archivar`, aplicada a todos los objetos. Añade una **transición** a S3 Glacier Flexible Retrieval a los 365 días y una **expiración** a los 2 555 días (siete años) ([fuente](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html)).
5. Revisa el resumen gráfico que muestra la consola antes de crear la regla.

**Comprueba:** la regla aparece en **Lifecycle rules**. No verás ningún cambio en los objetos hoy, porque las transiciones ocurren al cumplirse los días.

## Equivalente con la AWS CLI (opcional)

Usa **AWS CloudShell** desde la consola con `admin-lab`: ya tiene credenciales temporales y la CLI instalada, sin coste adicional ([fuente](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html)). Hacer lo mismo con comandos es el primer paso hacia un proceso repetible (objetivo 3.1.2).

```bash
# Subredes de la VPC por defecto y su zona
aws ec2 describe-subnets --filters Name=default-for-az,Values=true \
  --query "Subnets[*].[SubnetId,AvailabilityZone]" --output table

# Tipos de instancia que cubre la capa gratuita
aws ec2 describe-instance-types --filters Name=free-tier-eligible,Values=true \
  --query "InstanceTypes[*].[InstanceType]" --output text | sort

# Objetos del bucket y su clase de almacenamiento
aws s3api list-objects-v2 --bucket NOMBRE-DE-TU-BUCKET \
  --query "Contents[*].[Key,StorageClass]" --output table
```

Referencias: [EC2 en la CLI](https://docs.aws.amazon.com/cli/latest/reference/ec2/) y [S3 en la CLI](https://docs.aws.amazon.com/cli/latest/reference/s3api/).

## Preguntas para reflexionar

1. **¿Qué tendrías que cambiar para que este servidor web fuera de alta disponibilidad?** *Orientación:* varias instancias en al menos dos zonas, un balanceador de carga delante y un grupo de Auto Scaling que las reponga.
2. **¿Por qué es mala idea poner aquí una base de datos con datos de clientes?** *Orientación:* está en una subred pública. La base de datos iría en una subred privada, mejor como servicio gestionado (Amazon RDS) y con un grupo de seguridad que solo admita tráfico desde los servidores web.
3. **Si tuvieras que crear este entorno cada lunes para un curso, ¿cómo lo harías?** *Orientación:* con una plantilla de AWS CloudFormation: el entorno sale igual cada vez y se borra entero al terminar.
4. **¿Qué clase de S3 elegirías para los ficheros de este laboratorio si debieras conservarlos diez años sin consultarlos?** *Orientación:* S3 Glacier Deep Archive, teniendo en cuenta su duración mínima de 180 días y que hay que restaurar los objetos antes de leerlos.
5. **¿Quién es responsable de parchear el sistema operativo de `web-lab`?** *Orientación:* tú, el cliente: en Amazon EC2 el sistema operativo invitado es seguridad en la nube.

## Limpieza de recursos

La instancia y su dirección IPv4 pública **se cobran por hora**. No dejes nada en marcha:

1. EC2 → **Instances** → `web-lab` → **Instance state** → **Terminate instance**. El volumen EBS se borra con ella si mantuviste la opción por defecto *Delete on termination*; compruébalo en **Volumes**.
2. Borra el grupo de seguridad `web-lab-sg` cuando la instancia esté terminada.
3. S3 → tu *bucket* → **Empty** (escribe la confirmación) y después **Delete**.
4. No borres la VPC por defecto.
5. Al día siguiente, revisa **Billing and Cost Management** → **Bills** para confirmar que no hay cargos inesperados.
