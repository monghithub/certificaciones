# Reglas propias del curso CLF-C02

Complementan el [`AGENTS.md`](../../AGENTS.md) raíz, que contiene las reglas comunes a todos los cursos. La propuesta y el diseño del curso están en `openspec/changes/curso-clf-c02/` (después, en el archivo de OpenSpec). Ante cualquier discrepancia con AWS, prevalece la guía oficial.

## Curso y nivel

**AWS Certified Cloud Practitioner (CLF-C02)**, nivel *foundational*: qué servicio o concepto aplicar y por qué, no cómo implementarlo. La guía declara fuera de alcance programar, diseñar arquitecturas, resolver incidencias, implantar y hacer pruebas de carga o de rendimiento: solo se mencionan para reconocerlos.

## Fuentes oficiales

- Primaria: la [guía oficial CLF-C02](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) (versión 1.3, 29-10-2026) y sus subpáginas, transcritas en `fuentes/`.
- Secundarias: la documentación de cada servicio en `docs.aws.amazon.com`, los *whitepapers* de AWS y la página de la certificación. `fuentes_oficiales` en `curso.yaml`: `docs.aws.amazon.com` y `aws.amazon.com`.
- Algunos *whitepapers* están marcados como «solo de referencia histórica» (por ejemplo, *How AWS Pricing Works*): se citan solo para lo que confirme la documentación vigente del servicio.

## Objetivos

Cada tarea de la guía tiene «Knowledge of» y «Skills in». Los objetivos `N.M.K` son las habilidades (*Skills in*), numeradas por orden de aparición. Los conocimientos se transcriben en `fuentes/` como contexto y la teoría también los trata.

## Disponibilidad y nombres de servicios (a 2026-12-04)

- **Cerrados a clientes nuevos:** AWS Migration Hub (desde el 7-11-2025) y AWS Application Discovery Service. AWS remite a **AWS Transform**. Siguen en la lista de alcance: si el examen pregunta por ellos, son la respuesta esperada; para un proyecto nuevo, se indica la alternativa.
- **Renombrado:** AWS Application Migration Service se llama AWS Transform MGN desde junio de 2026, sin cambiar sus capacidades.
- Desde el 3-12-2024, el servicio de ML se llama Amazon SageMaker AI.
- El número de Regiones y zonas de disponibilidad cambia y las páginas oficiales no coinciden (39 Regiones geográficas en la página de infraestructura global y 34 en la lista de Regiones de una cuenta estándar, a 2026-12-04): no se memorizan cifras.

## Banco de preguntas

- Distractores habituales: Región/zona de disponibilidad/ubicación de borde, rehost/replatform/refactor, CapEx/OpEx, pilares del Well-Architected, perspectivas del CAF, CloudTrail/CloudWatch/Config, Shield/WAF/GuardDuty, Savings Plans/instancias reservadas/Spot.
- El conjunto oficial de práctica de AWS Skill Builder solo se recomienda como control final; no se copia.

## Laboratorios

Solo documentados: no se ejecutan al redactarlos, lo dicen al principio y el alumno replica y valida los pasos. Incluyen las condiciones vigentes de la capa gratuita (desde julio de 2025, las cuentas nuevas reciben créditos y eligen entre un plan gratuito y uno de pago), una alerta de AWS Budgets antes de empezar, permisos de consola y de CLI, y limpieza.
