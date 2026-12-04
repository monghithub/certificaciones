# Trampas habituales del módulo 03

| Objetivo | Trampa | Lo correcto |
|---|---|---|
| 3.1.1 | La consola es menos segura que la CLI | Usan las mismas API y los mismos permisos; la diferencia es la repetibilidad |
| 3.1.2 | Automatizar lo que se hace una vez | Consola para lo puntual; IaC para lo repetible |
| 3.1.3 | Híbrido = dos proveedores de nube | Híbrido = nube más recursos que no están en la nube |
| 3.2.1 | Lanzar instancias en una ubicación de borde | Las ubicaciones de borde entregan contenido; las instancias van en Regiones |
| 3.2.2 | Más servidores en una zona = alta disponibilidad | Repartirlos entre varias zonas |
| 3.2.3 | Dos zonas son salas del mismo edificio | Están a muchos kilómetros, con energía, refrigeración y seguridad independientes |
| 3.2.4 | Varias Regiones para la alta disponibilidad básica | Bastan varias zonas; Regiones para desastres, latencia global y soberanía |
| 3.3.1 | Optimizadas para almacenamiento para «guardar datos» | Son para mucha E/S en disco local; para guardar, S3, EBS o EFS |
| 3.3.2 | ECR = ECS | ECR guarda imágenes; ECS ejecuta contenedores |
| 3.3.3 | Sin servidor = sin servidores | Los servidores los gestiona AWS |
| 3.3.4 | Auto Scaling solo añade instancias | También las quita cuando baja la demanda |
| 3.3.5 | El balanceador crea instancias | Reparte el tráfico; crear y quitar lo hace Auto Scaling |
| 3.4.1 | EC2 para la base de datos con el menor esfuerzo | Una base de datos gestionada |
| 3.4.2 | Aurora no tiene relación con RDS | Aurora se gestiona desde Amazon RDS |
| 3.4.3 | DynamoDB para informes con uniones complejas | Una relacional o Amazon Redshift |
| 3.4.4 | ElastiCache como única copia de datos críticos | La fuente de verdad sigue en la base de datos |
| 3.4.5 | SCT copia los datos | SCT convierte el esquema; DMS mueve los datos |
| 3.5.1 | Una subred abarca varias zonas | Cada subred está en una sola zona |
| 3.5.2 | La ACL de red tiene estado | El grupo de seguridad tiene estado; la ACL no |
| 3.5.3 | Route 53 = CloudFront | Route 53 resuelve nombres; CloudFront entrega contenido |
| 3.5.4 | La VPN es dedicada y Direct Connect va por internet | La VPN va cifrada por internet; Direct Connect es dedicado |
| 3.6.1 | S3 como disco del sistema operativo | Para eso, Amazon EBS |
| 3.6.2 | One Zone-IA para la única copia de datos irrecuperables | Standard-IA, que guarda en varias zonas |
| 3.6.2 | Borrar en Deep Archive a los 60 días no cuesta | Se pagan los 180 días mínimos |
| 3.6.3 | Datos importantes en el almacén de instancia | Es temporal; usar EBS |
| 3.6.4 | EBS para compartir ficheros entre muchas instancias | EFS o FSx |
| 3.6.5 | Storage Gateway para una migración puntual | Es para uso híbrido continuo |
| 3.6.6 | Mover a Glacier datos de uso diario | Las recuperaciones cuestan y tardan |
| 3.6.7 | Copia de seguridad = alta disponibilidad | La copia recupera datos; la alta disponibilidad evita la parada |
| 3.7.1 | SageMaker AI para traducir textos | Amazon Translate, sin entrenar modelos |
| 3.7.2 | Athena = Redshift | Athena consulta S3 sin servidor; Redshift es un almacén de datos |
| 3.8.1 | SNS = SQS | SNS difunde a suscriptores; SQS guarda mensajes en cola |
| 3.8.2 | SNS para campañas de correo con dominio propio | Amazon SES |
| 3.8.3 | El plan Basic incluye casos técnicos | Cubre cuenta, facturación y cuotas |
| 3.8.4 | X-Ray = CloudTrail | X-Ray depura peticiones; CloudTrail audita llamadas a la API |
| 3.8.5 | WorkSpaces para una sola aplicación | Amazon WorkSpaces Applications |
| 3.8.6 | EC2 configurado a mano para una web sencilla | AWS Amplify o Amazon Lightsail |
| 3.8.7 | Kinesis gestiona los dispositivos IoT | AWS IoT Core |
