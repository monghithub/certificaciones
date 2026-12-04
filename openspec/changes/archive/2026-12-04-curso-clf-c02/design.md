## Context

Tercer curso de AWS en el repositorio por formato (después de AIF-C01) y primero de nube general. Usa sin cambios la consola, el validador, la cobertura y el simulacro rotatorio.

## Decisiones

### Objetivos oficiales

La guía de CLF-C02 da para cada tarea dos listas: *Knowledge of* y *Skills in*. Los objetivos `N.M.K` son las **habilidades** (*Skills in*), numeradas por orden de aparición, porque son lo comprobable; los conocimientos se transcriben como contexto en `fuentes/dominio-N.md`. Total: 12 + 21 + 37 + 18 = 88 objetivos.

### Módulos

| Módulo | Dominio | Peso | Objetivos |
|---|---|---|---|
| `01-conceptos-nube` | 1. Cloud Concepts | 24 % | 12 |
| `02-seguridad-cumplimiento` | 2. Security and Compliance | 30 % | 21 |
| `03-tecnologia-servicios` | 3. Cloud Technology and Services | 34 % | 37 |
| `04-facturacion-soporte` | 4. Billing, Pricing, and Support | 12 % | 18 |
| `05-simulacro` | Todos | 100 % | 88 |

Un módulo por dominio, porque la cobertura exige que cada módulo cubra todos los objetivos de su fichero de fuentes. El módulo 03 se organiza por tareas (despliegue, infraestructura global, cómputo, bases de datos, redes, almacenamiento, IA y analítica, otras categorías). No hay módulo de conocimientos previos: este curso es la base.

### Examen y simulacro

Datos de la guía y de la página de la certificación (2026-12-04): 65 preguntas (50 puntuables y 15 sin puntuar), 90 minutos, opción múltiple y respuesta múltiple, puntuación de 100 a 1 000 con aprobado en 700, modelo compensatorio, 100 USD. El simulacro usa 65 preguntas en 90 minutos, `tipos: [multiple_choice, multiple_response]`, y un banco rotatorio con al menos una pregunta por objetivo (unas 120).

### Bancos

- Examen: `minimo_por_objetivo: 4`; los cuatro tipos en los módulos como práctica (orientativo 75/15/4/6, porque el examen solo usa opción múltiple y respuesta múltiple).
- Repaso: `minimo_por_objetivo: 4`, preguntas directas sobre la teoría.
- Mismas reglas de calidad que el resto de cursos; ninguna pregunta copiada de material oficial o de terceros.

### Laboratorios

Solo documentados: no se ejecutan al redactarlos y lo dicen al principio. Previstos: módulo 02 (proteger el usuario raíz con MFA, usuario de IAM Identity Center o de IAM con mínimo privilegio), módulo 03 (un bucket de S3 con ciclo de vida y, si la capa gratuita lo permite, una instancia EC2 pequeña) y módulo 04 (AWS Budgets, Cost Explorer y Pricing Calculator). Las condiciones de la capa gratuita se verifican al redactar.

### Nombres vigentes

Se comprueba en la documentación de cada servicio si está cerrado a clientes nuevos, renombrado o en mantenimiento. Ejemplos ya conocidos: Amazon SageMaker AI (antes SageMaker), Amazon Quick (en la lista de alcance). Los datos que no se puedan verificar van a recuadros «🔎 Investiga tú».

## Riesgos

- **Volumen:** 88 objetivos dan unas 700 preguntas entre examen y repaso. Mitigación: etapas por módulo y el generador de preguntas usado en AI-901 y Generative AI Leader.
- **Cambios de la guía:** AWS publica las actualizaciones un mes antes de aplicarlas. Se anota la versión y la fecha de consulta.
