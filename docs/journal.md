# Journal del proyecto

Diario de trabajo del curso AIF-C01 y de su consola. Recoge **qué se hizo, qué se decidió y por qué** en cada etapa, con sus commits y cambios de OpenSpec. El detalle de los cambios está en [CHANGELOG.md](../CHANGELOG.md); los requisitos vigentes, en [openspec/specs/](../openspec/specs/).

## Cómo se trabaja

1. **Proponer** cada etapa como un cambio de OpenSpec (`/opsx:propose`): `proposal.md`, `design.md`, `specs/` y `tasks.md`.
2. **Revisar** la propuesta con el usuario antes de implementar.
3. **Implementar** (`/opsx:apply`) en una rama propia (`modulo/NN-…` o `feat/…`), marcando las tareas.
4. **Verificar**: `validar_preguntas.py`, `comprobar_cobertura.py --preguntas`, markdownlint, Mermaid (`tests/e2e`) y `pytest`.
5. **Revisión independiente** del contenido al cerrar cada módulo (ver `AGENTS.md`, «Calidad del contenido»).
6. **Cerrar la etapa**: archivar el cambio (`/opsx:archive`), actualizar `CHANGELOG.md` y este journal, commit con *Conventional Commits*, push y PR a `main`.

---

## 2026-10-14

### Iteración 0: fundación del curso

- Estructura del repositorio, `AGENTS.md`, licencia propuesta (MIT para el código y CC BY 4.0 para el contenido, pendiente de confirmar), esquema JSON del banco, `validar_preguntas.py`, `quiz.py` y CI (markdownlint, lychee, validación y aviso de pendientes).
- Transcripción literal de la guía oficial v1.1 (30 de abril de 2026): 69 objetivos en 14 tareas y listas de servicios dentro y fuera de alcance.
- Decisión: se llaman **objetivos** (`N.M.K`) a lo que `promt.md` llamaba habilidades, como hace la guía v1.1.
- OpenSpec: `2026-10-14-iteracion-0-fundacion-curso`.

### Consola web, soporte multicurso, glosario y diagramas

- Consola web (FastAPI) con roles `admin` y `estudiante`, lectura con seguimiento, cuestionarios, simulacro cronometrado y estadísticas.
- Multicurso: el contenido pasa a `cursos/<slug>/` con manifiesto `curso.yaml`; matrícula por curso.
- Glosario por curso con modal y diagramas Mermaid con estilo único validado, en los que cada caja abre información y enlaces.
- OpenSpec: `consola-web-curso`, `soporte-multicurso`, `glosario-y-diagramas-interactivos` e `info-en-cajas-de-diagramas` (archivados con fecha 2026-10-14).

### Iteración 1: módulos 00 y 01

- Módulo 00 (base de AWS) y módulo 01 (Dominio 1) con mapa de cobertura de los 17 objetivos, laboratorio demostrativo y 32 preguntas.
- Nueva herramienta `comprobar_cobertura.py`.
- OpenSpec: `2026-10-14-iteracion-1-modulos-00-01`.

### Revisión de calidad de la Iteración 1

- **Encargo:** revisión crítica independiente de los módulos 00 y 01 como experto en AIF-C01 y en didáctica para perfiles junior, sin modificar ficheros. Primera valoración: 6,5/10 de preparación para el Dominio 1.
- **Hallazgos verificados en la documentación oficial:**
  - D1-026 afirmaba que la mayoría de los servicios de IA no admiten *endpoints* de VPC. Es falso según la lista de PrivateLink; la frase venía de una guía de decisión de mayo de 2024.
  - SageMaker Experiments es ahora *Classic*; AWS recomienda MLflow.
  - Desde el 3 de diciembre de 2024, «Amazon SageMaker» es una plataforma unificada que incluye SageMaker AI.
  - La política IAM del laboratorio no servía para la consola.
  - La capa gratuita cambió en julio de 2025 (créditos y plan de seis meses).
  - Ground Truth tampoco admite clientes nuevos; se suma a Model Monitor, Clarify y Bedrock Agents Classic.
- **Lagunas:** servicios por etapa (datos), capacidades de SageMaker AI (Canvas, Pipelines, Model Registry), Amazon Nova, restricciones operativas, matriz de confusión y exactitud con clases desequilibradas.
- **El usuario pidió:**
  1. Mejorar todo lo posible.
  2. Que las mejoras de procedimiento valgan para todo el proyecto.
  3. Muchas más preguntas, al estilo de las típicas del examen.
  4. Enlazar AWS Skill Builder.
- **Hecho:**
  - Correcciones y ampliaciones en los módulos 00 y 01, el laboratorio y el glosario (18 entradas nuevas).
  - Banco de 32 a **82 preguntas**, al menos 3 por objetivo y la posición de la respuesta repartida (12–13 por letra).
  - Reglas permanentes en `AGENTS.md`: «Calidad del contenido» y «Calidad del banco de preguntas».
  - Mínimos más altos (60 por módulo, 15 por tarea, 3 por objetivo).
  - Controles nuevos en la CI (posición de la respuesta, opciones repetidas, mínimo por objetivo, avisos por absolutos y por enunciados cortos).
  - Enlace al conjunto oficial de práctica de Skill Builder.
- **Decisiones:**
  - Las preguntas son siempre originales. El conjunto oficial de Skill Builder (20 preguntas, requiere iniciar sesión) solo se recomienda como control final y no se copia. No se usan *dumps*.
  - La posición de la respuesta se reparte en el YAML, porque el quiz y la consola no barajan las opciones.
  - Las heurísticas con falsos positivos son avisos; los controles objetivos son errores.
- **Verificación:** validador sin avisos, cobertura, markdownlint, 5/5 diagramas Mermaid y 215 tests en verde.
- OpenSpec: `2026-10-14-revision-calidad-iteracion-1`, documentado a posteriori porque la revisión empezó como informe y el usuario pidió aplicar los cambios sobre la marcha.

### Cierre de etapas y primera subida al repositorio

- Primeros commits del repositorio, agrupados por bloque: fundación y herramientas, consola, módulos 00 y 01, y OpenSpec. Identidad de git local del repositorio: `monghithub <monghit@gmail.com>`.
- Archivados los 7 cambios completados de OpenSpec. Para poder archivarlos se corrigieron dos requisitos antiguos que no usaban la palabra normativa SHALL (`official-sources`, `glosario-conceptos`). Los 26 specs consolidados en `openspec/specs/` validan en modo estricto.
- Push inicial de `main` a `origin` (`github.com/monghithub/aw-saif-c01`). A partir de aquí, cada etapa en su rama y con PR.
- La primera CI en GitHub falló solo por la comprobación de enlaces: `docs/consola.md` cita `http://127.0.0.1:8000/`. Se excluyen los enlaces locales en `.lychee.toml` y la CI pasa a verde en `main`.

### Renombrado del repositorio

- A petición del usuario, el repositorio de GitHub pasa de `aw-saif-c01` a **`certificaciones`** (`github.com/monghithub/certificaciones`). GitHub redirige el nombre antiguo, y el remoto `origin` local ya apunta al nuevo. La carpeta local del clon conserva su nombre.

### Plataforma multicertificación

- **Visión del usuario:** el repositorio reunirá en la consola todos los cursos de certificación que vaya estudiando, de cualquier proveedor, no solo de AWS.
- **Hecho** (rama `feat/plataforma-multicertificacion`, cambio de OpenSpec `plataforma-multicertificacion`):
  - Campos `proveedor` y `fuentes_oficiales` en el manifiesto; las referencias de las preguntas se validan contra las fuentes oficiales de su curso.
  - `AGENTS.md` raíz genérico, con el procedimiento para añadir un curso, y reglas propias de AWS y AIF-C01 en `cursos/aif-c01/AGENTS.md`.
  - `promt.md` movido a `cursos/aif-c01/`.
  - Consola «Certificaciones», imagen `certificaciones-consola` y README raíz con tabla de cursos por proveedor.
- **Decisiones:**
  - Las fuentes oficiales se declaran como hosts (se aceptan los subdominios) y son opcionales, para no romper los cursos existentes.
  - Cada curso lleva su propio `AGENTS.md`, que complementa al raíz.
  - Ramas `<slug>/<etapa>` y etiquetas `<slug>-vX.Y.Z` por curso.
- **Verificación:** validador, cobertura y 219 tests en verde (4 nuevos).
- Integrado en `main` con la PR #2 (CI en verde; el primer intento falló por un error temporal de la API de GitHub) y cambio archivado como `2026-10-14-plataforma-multicertificacion`.

### Iteración 2: propuesta del módulo 02 (Dominio 2)

- Rama `modulo/02-fundamentos-genai`. Cambio de OpenSpec `iteracion-2-modulo-02-genai` con propuesta, diseño, tres specs (`modulo-02-fundamentos-genai`, `banco-preguntas-dominio-2`, `laboratorio-modulo-02`) y tareas. Valida en modo estricto.
- Decisiones de diseño:
  - Unas 70 preguntas, de 4 a 6 por objetivo.
  - El laboratorio usa el playground de Bedrock con un modelo económico y sin recursos con coste por hora.
  - El módulo 02 explica *qué* es cada técnica y remite al 03 para el *cómo*.
  - Antes de redactar se verifica cada servicio reciente (Quick, Kiro, Strands Agents, AgentCore).
- Estado: el usuario la aprobó («hazlo todo») y se implementó en la misma rama.

### Iteración 2: módulo 02 (Dominio 2) implementado

- **Petición del usuario:** «hazlo todo», que cubría reconstruir la consola con la imagen `certificaciones-consola` (la antigua `aif-c01-consola` se borró) e implementar la iteración 2.
- **Verificación primero:** antes de redactar se descargaron y contrastaron unas 60 páginas oficiales (Bedrock, niveles de servicio, lotes, Provisioned Throughput, inferencia entre Regiones, personalización, AgentCore, Quick, Kiro, Strands Agents, MCP, Nova, Amazon Q, Trainium e Inferentia). Hallazgos: Amazon Q Business ya no admite clientes nuevos (→ Amazon Quick), los *plugins* de IDE de Q Developer pierden soporte el 30/04/2027 (→ Kiro), los modelos personalizados pueden usarse también bajo demanda y Nova Canvas y Nova Reel están retirados.
- **Hecho:** teoría con los 14 objetivos y 5 diagramas, `servicios.md`, `trampas.md`, laboratorio del *playground* de Bedrock con Nova Micro, 75 preguntas y 38 entradas de glosario. La prueba de navegador cubre también las cajas del módulo 02.
- **Decisiones:**
  - El ejemplo de coste por *tokens* usa precios reales y fechados de un modelo cuya tabla es pública (DeepSeek v3.2 en us-east-1), porque la tabla de Nova se carga con JavaScript y no se pudo verificar.
  - El laboratorio no da el precio de Nova Micro: remite a la página de precios y acota el coste con una cota superior explícita.
  - El glosario no usa «temperatura» como alias, porque en el módulo 01 aparece con otro sentido (la temperatura de una máquina).
  - Las preguntas se escriben con la correcta primero y un generador fuera del repositorio reparte las letras; la fuente de verdad es `preguntas.yaml`.
- **Revisión independiente:** encontró 3 errores críticos (cálculo de un distractor, Nova Canvas y Nova Reel retirados y Trainium también para inferencia), 11 importantes (AWS Transform y A2A ausentes, cifras de Priority y Flex, pistas en enunciados, distractores débiles, la correcta como opción más larga en el 54 % de los casos) y varios menores. Se aplicaron todos antes del cierre, salvo dos: las referencias de las métricas de negocio siguen citando la guía del examen, porque AWS no tiene páginas oficiales que las definan, y la dificultad baja queda en el 13 %.
- **Verificación:** validador, cobertura (14/14, de 4 a 8 preguntas por objetivo), markdownlint, 10/10 diagramas, 219 tests y 36/36 comprobaciones de navegador.
- **Queda abierto:** el marcador sobre Amazon Q en `servicios-alcance.md` y en `servicios.md`. En la consola, la solución de las preguntas de emparejamiento se muestra en formato técnico (`[['1','e'], …]`); es un defecto anterior a esta iteración.

## 2026-10-15

### Integración de la iteración 2 y arreglo de la consola

- **Petición del usuario:** «¿Puedes continuar con todo?», tras la lista de lo que faltaba.
- PR #1 (módulo 02) integrada en `main`.
- PR #3 (`fix/consola-solucion-legible`) integrada: la solución y la respuesta de las preguntas de ordenación y emparejamiento se muestran como lista con el texto de cada opción en lugar de `[['1', 'e'], …]`. Una prueba nueva (220 en total).

### Iteración 3: módulo 03 (Dominio 3)

- Rama `aif-c01/modulo-03`, cambio de OpenSpec `iteracion-3-modulo-03-fm` (propuesta, diseño, tres specs y tareas). La petición «continuar con todo» se tomó como aprobación de la propuesta.
- **Verificación primero:** unas 50 páginas oficiales (Knowledge Bases, almacenes vectoriales, personalización, destilación, *reinforcement fine-tuning*, evaluaciones, Prompt Management, ataques de *prompt*, AgentCore Evaluations, Flows, guías prescriptivas de bases vectoriales y de evaluación). Hallazgos: Bedrock solo enumera hoy tres métodos de personalización y la página de modelos con preentrenamiento continuado ya no existe; la fuga de *prompt* de Guardrails solo está en su modalidad Standard; Bedrock mide la exactitud de los resúmenes con BERTScore; DynamoDB y ElastiCache tienen búsqueda vectorial, pero Knowledge Bases no los admite.
- **Hecho:** teoría con 19/19 objetivos y 6 diagramas, `servicios.md`, `trampas.md`, laboratorio de técnicas de *prompt* y Prompt Management, 94 preguntas y 41 entradas de glosario.
- **Decisiones:**
  - La destilación se presenta aparte de la escalera de coste, porque incluye un *fine-tuning*.
  - Los ejemplos de coste de la personalización usan cifras supuestas y lo dicen; el coste de RAG reutiliza el precio real y fechado del módulo 02.
  - «using multiple comments» y «task engineering» se interpretan y se marcan como pendientes, sin preguntas que dependan de ellos.
  - El generador de D3 vive fuera del repositorio, como el de D2; la fuente de verdad es `preguntas.yaml`.
- **Banco D2:** 6 preguntas fáciles añadidas al final sin regenerar el banco, para no cambiar las opciones de preguntas ya respondidas por estudiantes.
- **Revisión independiente:** 2 hallazgos críticos (DynamoDB y ElastiCache; la destilación como peldaño más barato), 8 importantes (paso de Save as draft, la correcta como opción más larga en 27 preguntas, D3-057, «nivel Standard» ambiguo, RDS y Knowledge Bases, BERTScore en Bedrock, objetivos 3.2.3 y 3.4.3, dificultades) y varios menores. Se aplicaron todos.
- **Verificación:** validador sin avisos, cobertura 19/19 (de 4 a 7 preguntas por objetivo), markdownlint, 16/16 diagramas, 220 tests y 37/37 comprobaciones de navegador.

### Pendiente

- Iteraciones 4 y 5: módulos 04 (IA responsable) y 05 (seguridad, cumplimiento y gobierno), con al menos 60 preguntas cada uno y laboratorio.
- Iteración 6: simulacro de 65 preguntas inéditas, `chuleta.md`, decidir sobre `glosario.md` (hoy existe `glosario.yaml`) y revisión cruzada.
- Marcadores `PENDIENTE DE VERIFICAR`: Amazon Q (`fuentes/servicios-alcance.md`, módulo 02), preentrenamiento continuado en Bedrock y «using multiple comments» / «task engineering» (módulo 03).
- Decisiones del usuario: licencia y formato de `ordering`/`matching`.
- Borrar los usuarios de prueba `test` y `admintest` de la consola local al terminar los desarrollos.
- Etiqueta `aif-c01-v1.0.0` con todo completo, la CI en verde y sin pendientes.

## 2026-10-16

### Cierre de la sesión

- **Petición del usuario:** «guarda el journal y haz push».
- PR #4 (iteración 3, módulo 03) abierta con la CI en verde y pendiente de la revisión del usuario antes de integrarla en `main`.
- No se ha abierto ningún túnel público hacia la consola: queda a la espera de confirmación y, antes, de desactivar los usuarios de prueba `test` y `admintest`.
- Sigue vigente la lista de pendientes del 2026-10-15.

### Iteración 4: módulo 04 (Dominio 4)

- **Petición del usuario:** «continua con todo hasta el final y haz push». Se integró la PR #4 (iteración 3) y se encadenan las iteraciones 4, 5 y 6, cada una con su PR. La petición se toma como aprobación de las propuestas y de la integración de cada PR con la CI en verde.
- Rama `aif-c01/modulo-04`, cambio de OpenSpec `iteracion-4-modulo-04-rai` (propuesta, diseño, tres specs y tareas).
- **Verificación primero:** unas 60 páginas oficiales (IA responsable y política de AWS, AI Service Cards, Responsible AI Lens y Generative AI Lens, todas las salvaguardas de Guardrails con sus niveles, idiomas, permisos y precios, Bedrock Evaluations, Clarify y sus métricas, Model Monitor, A2I, Ground Truth, Model Cards, FAQ de Bedrock, guía prescriptiva de interpretabilidad, sobreajuste, Inferentia). Hallazgos: A2I también está cerrado a clientes nuevos; AWS publica cómo sustituir Clarify (bibliotecas abiertas, SHAP y Bedrock Evaluations) y Model Monitor (soluciones abiertas de monitorización); la *Responsible AI Lens* (noviembre de 2025) enumera diez dimensiones frente a las ocho de la página de AWS; Automated Reasoning checks solo detecta.
- **Hecho:** teoría con 11/11 objetivos y 5 diagramas, `servicios.md`, `trampas.md`, laboratorio de Guardrails, 75 preguntas y 34 entradas de glosario.
- **Decisiones:**
  - Los servicios cerrados a clientes nuevos se explican porque el examen los nombra, con una regla de lectura: si la pregunta no dice que el cliente sea nuevo, siguen siendo la respuesta esperada; si es un cliente nuevo o un modelo fundacional, Bedrock Evaluations y Guardrails.
  - Las cifras de marketing (por ejemplo, el porcentaje de contenido dañino que bloquea Guardrails) no se usan; la de rendimiento por vatio de Inferentia2 se cita con su fuente.
  - El banco reparte la longitud de las opciones: la correcta es la más larga en 15 de 52 preguntas de opción múltiple.
  - El generador del banco pasa a ser genérico (`genbanco.py`, fuera del repositorio); la fuente de verdad sigue siendo `preguntas.yaml`.
- **Revisión independiente:** sin errores críticos; 9 hallazgos importantes (Automated Reasoning solo detecta, lectura de Clarify/A2I en el examen, fechas no verificadas en dos preguntas, alertas de deriva, pasos del laboratorio, distractores de otra categoría, fmeval y gobierno de ML, dos dificultades) y varios menores. Se aplicaron todos; se añadieron tres preguntas con Clarify o A2I como respuesta correcta.
- **Verificación:** validador sin avisos, cobertura 11/11 (de 6 a 9 preguntas por objetivo), markdownlint, 21/21 diagramas, 220 tests y 38/38 comprobaciones de navegador.

### Iteración 5: módulo 05 (Dominio 5)

- Rama `aif-c01/modulo-05`, cambio de OpenSpec `iteracion-5-modulo-05-seguridad` (propuesta, diseño, tres specs y tareas), integrada la PR #5 de la iteración 4.
- **Verificación primero:** unas 60 páginas oficiales (protección de datos, cifrado, PrivateLink, retención de datos, detección de abusos, registro de invocaciones y CloudTrail de Bedrock; AgentCore Identity y Policy; Macie, KMS, Secrets Manager; linaje, Glue Data Catalog y Data Quality, Lake Formation; Config, Inspector, Artifact, CloudTrail, Trusted Advisor, Audit Manager, Well-Architected Tool; S3 Lifecycle, CloudWatch Logs; inferencia entre Regiones; AI Security Scoping Matrix; Generative AI Lens y Responsible AI Lens; CAF for AI). Hallazgos: Audit Manager y SageMaker Role Manager ya no admiten clientes nuevos; Bedrock tiene ahora modos de retención de datos por Región y algunos modelos retienen tráfico hasta 30 días para detección de abusos; la Scoping Matrix se publica como *AI Security Scoping Matrix*; el CAF for AI es ya solo de referencia histórica (no se cita).
- **Hecho:** teoría con 8/8 objetivos y 4 diagramas, `servicios.md`, `trampas.md`, laboratorio de mínimo privilegio, registro y auditoría, 69 preguntas y 30 entradas de glosario.
- **Decisiones:**
  - GuardDuty, IAM Identity Center y otros servicios de seguridad fuera de alcance solo se mencionan para reconocerlos; ninguna pregunta los tiene como respuesta correcta.
  - La retención cero de Bedrock se explica en una frase (es reciente y se configura por API) y tiene una sola pregunta de dificultad alta.
  - Los enunciados con la comprobación de *grounding* hablan de servicios de preguntas y respuestas o de resumen, no de chatbots, también en el módulo 04 (sin cambiar opciones ni ids).
- **Revisión independiente:** 1 hallazgo crítico (Role Manager cerrado a clientes nuevos, que era la respuesta correcta de una pregunta), 7 importantes (GuardDuty fuera de alcance, límites del *grounding*, eventos de datos de CloudTrail, una pregunta de respuesta múltiple con correcta débil, una ordenación ambigua, preguntas de definición con distractores débiles, retención de datos) y varios menores. Se aplicaron todos.
- **Verificación:** validador sin avisos, cobertura 8/8 (de 7 a 10 preguntas por objetivo), markdownlint, 25/25 diagramas, 220 tests y 39/39 comprobaciones de navegador.

### Iteración 6: simulacro, chuleta, glosario y revisión cruzada

- Rama `aif-c01/simulacro`, cambio de OpenSpec `iteracion-6-simulacro-cierre` (propuesta, diseño, specs `simulacro-aif-c01`, `chuleta-y-glosario` y delta de `question-validation`), integrada la PR #6 de la iteración 5.
- **Hecho:**
  - Simulacro de 65 preguntas inéditas (13/16/18/9/9 por dominio, las 14 tareas, 44 de opción múltiple, 10 de respuesta múltiple, 5 de ordenación y 6 de emparejamiento; 13 baja, 39 media y 13 alta), con los dominios intercalados, e instrucciones en `06-simulacro/README.md`. Probado en la consola local: el botón aparece, arranca con 1/65 y cronómetro de 90 minutos.
  - `validar_preguntas.py` falla si un enunciado del simulacro repite, normalizado, uno de los bancos o del propio simulacro, y avisa de las preguntas muy parecidas (Jaccard ≥ 0,5).
  - `glosario.md` generado desde `glosario.yaml` con `scripts/generar_glosario.py`; la CI comprueba que está al día.
  - `chuleta.md` por dominio.
- **Revisión cruzada:**
  - Cobertura: 69/69 objetivos con mapa y preguntas (más el módulo 00 de conocimientos previos).
  - Servicios dentro de alcance: los 51 de la lista oficial aparecen en algún módulo; se añadieron al módulo 01 y al glosario AWS Data Exchange, Amazon EMR, Amazon Redshift, Amazon ECS, Amazon EKS y Amazon CloudFront, que faltaban.
  - Servicios fuera de alcance: ninguno de los 117 es respuesta correcta en los 466 enunciados.
  - Marcadores `PENDIENTE DE VERIFICAR`: se revalidaron el 2026-10-16 las páginas oficiales (servicios dentro de alcance, revisiones, Dominio 3, personalización de Bedrock) y siguen las mismas contradicciones; los cinco marcadores se mantienen y ninguna pregunta depende de ellos.
- **Decisiones:**
  - `glosario.yaml` sigue siendo la fuente de verdad (lo usa la consola); `glosario.md` es un derivado para leer en GitHub.
  - La comprobación de servicios dentro de alcance se hizo de forma puntual y queda documentada aquí; no se añade como control permanente.
  - No se crea la etiqueta `aif-c01-v1.0.0`: `promt.md` y `AGENTS.md` la condicionan a no tener marcadores pendientes.
- **Revisión independiente:** la primera versión del simulacro reformulaba con otras palabras el escenario de unas 35 preguntas de los bancos (por ejemplo, el mismo cálculo de 180 USD por tokens). Se reescribió entero eligiendo decisiones que los bancos no evalúan y los objetivos que no tenían pregunta en el simulacro (1.1.1, 1.1.4, 1.2.1, 1.2.4, 1.3.3, 3.2.1, 3.2.3, 3.4.3, 4.1.1, 4.2.3). La similitud máxima con los bancos bajó de 0,85 a 0,37. Lección: la comparación literal de enunciados no basta para garantizar preguntas inéditas; hay que comparar la decisión que se evalúa.
- **Segunda verificación del simulacro reescrito:** un distractor defendible (los modelos personalizados de Bedrock sí pagan un almacenamiento mensual), seis preguntas que aún repetían la decisión de un banco (sustituidas), una referencia que no respaldaba la respuesta (SHAP), dos ordenaciones ambiguas y varios distractores absolutos. Se aplicó todo; los datos verificados (F1 en Bedrock, 0,21 USD por tarea humana, lotes −50 %, Priority +75 %, eventos de datos de CloudTrail, componentes de AgentCore, A2A, Transform) eran correctos.
- **Verificación:** validador sin avisos, cobertura 69/69, markdownlint, 25/25 diagramas, 228 tests y 39/39 comprobaciones de navegador; simulacro probado en la consola local.

### Seguimiento en issues

- Petición: «corrige todo lo que puedas, y deja issues por las cosas que hay que verificar para hacer el estudio por separado».
- Comprobado antes de abrir las issues: validador sin avisos, cobertura 69/69 y glosario sincronizado; no había nada más que corregir en el contenido.
- **Issues de verificación** (etiquetas `verificar` y `aif-c01`), una por tema, con qué verificar, qué dice cada fuente, dónde está el marcador, impacto y criterio de cierre (incluido cerrar como «no verificable» si AWS no lo aclara):
  - [#8](https://github.com/monghithub/certificaciones/issues/8) Amazon Q en la lista de servicios evaluables.
  - [#9](https://github.com/monghithub/certificaciones/issues/9) Lista *out of scope* (DeepComposer, IAM Identity Center, Marketplace, Organizations).
  - [#10](https://github.com/monghithub/certificaciones/issues/10) «using multiple comments».
  - [#11](https://github.com/monghithub/certificaciones/issues/11) Preentrenamiento continuado en Bedrock.
  - [#12](https://github.com/monghithub/certificaciones/issues/12) «task engineering».
- **Issues de decisión** (etiqueta `decision`): [#13](https://github.com/monghithub/certificaciones/issues/13) licencia, [#14](https://github.com/monghithub/certificaciones/issues/14) formato de `ordering`/`matching`, [#15](https://github.com/monghithub/certificaciones/issues/15) retirar los usuarios de prueba.
- [#16](https://github.com/monghithub/certificaciones/issues/16) publicar `aif-c01-v1.0.0`, con la lista de issues que la bloquean.
- Cada marcador enlaza su issue; `AGENTS.md` lo exige para los marcadores que no se resuelvan en la iteración.
- **Decisiones:** no se resuelven los marcadores por cuenta propia ni se cambia `LICENSE` (son decisiones del usuario); los usuarios de prueba no se borran sin su confirmación y las pruebas de navegador los usan.

### Licencia confirmada

- El usuario confirma MIT para el código y CC BY 4.0 para el contenido. `LICENSE` deja de estar pendiente de confirmación y su lista de directorios incluye ahora la consola (`app/`, `curso/`, `migrations/`, `Dockerfile`) y `docs/`. Se cierra la [issue #13](https://github.com/monghithub/certificaciones/issues/13).
- El titular sigue siendo «Contribuidores del curso AIF-C01», que se fijó como provisional en la iteración 0.

### Issue #8: Amazon Q

- Petición: «empezamos por la 8».
- Fuentes consultadas el 2026-10-16: lista de servicios *in scope* y *out of scope*, páginas de los dominios 1 y 2, página de revisiones y PDF completo de la guía v1.1 (publicada el 30 de abril de 2026).
- **Hallazgo nuevo:** la página de revisiones transcribe el objetivo 1.3.4 nuevo como «Amazon Bedrock, Amazon Q, Amazon Quick, Kiro, SageMaker AI», pero el objetivo vigente (HTML y PDF) dice «Amazon Bedrock, Amazon Quick, Kiro, SageMaker AI». La página de revisiones no coincide con la guía en ningún punto donde cita Amazon Q.
- **Decisión:** se sigue la parte normativa de la guía: Amazon Q no es evaluable. Se quita el marcador en `fuentes/servicios-alcance.md` y en `02/servicios.md` (queda una nota con la explicación) y se ajusta la nota del módulo 01. No cambia ninguna pregunta.

## 2026-10-17

### Repaso de conocimientos y estudio con los tests

- Peticiones: «base aws no tiene preguntas test???»; «la idea es revisar conocimientos y estudiar a base de los test, Puedes hacer mas test generales de conocimiento y deespues los propios de examenes? la idea es que ahciendo test se vayan quedando los conocimientos»; «quiero en cada test aunque sea de examen, que aprezca una opcion de explicacion de la pregunta una vez contestada, pregunta a pregunta».
- Rama `aif-c01/repaso`, cambio de OpenSpec `repaso-y-estudio`.
- **Hecho:**
  - Bancos `repaso.yaml` en los módulos 00 a 05 (210 preguntas, ≥ 2 por objetivo; el 00 con dominio 0 y tarea `CP`). Redactados a partir de la teoría ya verificada de cada módulo y revisados por un revisor independiente por módulo.
  - Consola: ruta de estudio en «Tests», «Repetir falladas», «Ver explicación» con enlace a la teoría en todos los tests, «Modo estudio» en el simulacro y «Conocimientos previos» en las estadísticas.
  - Validador, cobertura y `quiz.py` admiten los bancos de repaso; 17 pruebas nuevas (245 en total) y comprobaciones de navegador del repaso y del desplegable (50 en total).
- **Revisión independiente:** ningún hallazgo crítico. Importantes: tres distractores defendibles (R3-009, R3-011, R3-038), una explicación ambigua del ámbito de la Scoping Matrix (R5-029), respuestas que salían del enunciado (R5-030, R5-004), referencias poco pertinentes (R1-014, R1-015, R2-012, R2-013, R2-023, R3-017, R3-021, R3-027, R3-030, R4-013, R4-015, R4-030) y la opción correcta como la más larga en muchas preguntas (reequilibrado). Todo aplicado.
- **Decisiones:**
  - Fichero aparte (`repaso.yaml`) con el mismo esquema: los tests de examen y el simulacro no cambian.
  - Las respuestas de repaso cuentan en los aciertos por dominio y tarea; el dominio 0 aparece como «Conocimientos previos».
  - El modo estudio del simulacro se guarda en `filtro = "estudio"` para no migrar la base de datos.
  - La explicación va en un desplegable cerrado si se acierta y abierto si se falla.
  - R5-010 preguntaba por el RGPD, que no tiene fuente de AWS: se reformula sobre lo que consigue la seudonimización según el *Responsible AI Lens*.
  - Se añaden a las referencias de los módulos 02 y 03 las páginas de ingeniería de contexto y de *transfer learning* que citan las preguntas de repaso.
  - Se unifica el tuteo en los enunciados de examen de los módulos 01 a 03.

### Pendiente

- Lo que siguen las issues #9 a #12 y #14 a #16.

## 2026-11-18

### Despliegue en titan

- La consola se sirve en la red local desde `~/Sistema/aplicaciones/certificaciones` (clon de `main`, Docker Compose, Traefik: `cursos.titan`, `certificaciones.titan` y `:8093`). Detalle en el inventario de `Sistema`.

### Guía v1.2 y marcadores pendientes

- Petición: «que falta en el curso, puedes completarlo?».
- Rama `aif-c01/guia-1-2`. Al revisar las fuentes de las issues #9 a #12 apareció la **guía v1.2** (29 de octubre de 2026). Comparación automática objetivo a objetivo y servicio a servicio contra `fuentes/`: objetivos, conocimientos previos e *in scope* idénticos; solo cambia la lista *out of scope* (25 servicios fuera, uno renombrado). La página de revisiones solo menciona 6 de los 25.
- **Decisiones:**
  - #9 se da por resuelta: la contradicción era de la v1.1 y la lista v1.2 coincide con lo que anunciaba la página de revisiones.
  - #10 se resuelve con el blog oficial de AWS «Best Practices for Prompt Engineering with Amazon CodeWhisperer» (`aws.amazon.com`, fuente oficial del curso). La guía repite la misma pareja «specific and concise / multiple comments» de ese artículo.
  - #12 se cierra como «no verificable» (criterio de cierre de la issue): ninguna fuente de AWS usa el término.
  - #11 sigue abierta: la guía de Bedrock solo enumera tres métodos, mientras que la FAQ y la referencia de la API mantienen el preentrenamiento continuado.
- Este cambio no pasa por OpenSpec: es mantenimiento de fuentes y notas sin preguntas ni requisitos nuevos, como la issue #8.

### «Ponme a prueba» durante la lectura

- Petición: «me gustaría que en las pantallas de vez en cuando aparecieran un modal con alguna pregunta concreta tipo test de la página que estoy visitando. Pudiera cerrarla o si no la cierro me vaya haciendo cuestiones y vaya yo respondiendo hasta que me aburra y la cierre. Sobre todo de la página que esté en ese momento en la ventana del navegador».
- Rama `feat/pregunta-en-lectura`, cambio de OpenSpec `pregunta-en-lectura`, revisado y aprobado por el usuario antes de implementar.
- **Decisiones del usuario:** el modal solo se abre con el botón (sin temporizador); no se guarda nada; primero repaso y después examen del mismo apartado.
- **Decisiones de diseño:** el cliente calcula la cadena de anclas visibles y el servidor elige, sin estado (el cliente manda los ids ya vistos). Índice (módulo, ancla) → objetivos con todas las anclas del mapa de cobertura. Respuestas JSON pintadas con `textContent`, compatibles con la CSP. Las rutas exigen matrícula y CSRF y rechazan el simulacro.
- **Verificación:** 258 pruebas de pytest (13 nuevas). En navegador (Chromium headless contra la imagen de la rama): seis preguntas seguidas del apartado «Buenas prácticas de ingeniería de prompts» sin repetir (2 de repaso y 4 de examen), y luego del módulo; `Esc` y retorno del foco; «Repasar en la teoría» cierra y navega; sin botón en el simulacro; claro, oscuro y móvil; «Falladas (0)» tras fallar en el modal; sin errores de consola.

### Revisión de las dudas abiertas

- Petición: «revisa nuevamente los puntos donde hay dudas».
- **#11:** pruebas nuevas en la documentación de Bedrock: los modelos Titan Text no aparecen en la disponibilidad por regiones (solo los de *embeddings*), ni tienen ficha de modelo, ni están en la lista de *fine-tuning*. Sin aviso explícito de retirada. **Decisión del usuario:** dejarla abierta hasta que AWS lo diga de forma explícita. Se amplía el marcador.
- **#14:** el usuario confirma el formato de `ordering` y `matching`. Se quita de `AGENTS.md` la nota de pendiente y se cierra la issue.
- Hallazgo lateral: la página de ciclo de vida de Bedrock da Nova Canvas, Nova Reel y Nova Sonic v1 como retirados desde septiembre de 2026; el curso ya lo recoge en el módulo 02.

### Pendiente

- #11 (a la espera de AWS), #15 y publicación de la v1.0.0 (#16).

## 2026-11-19

### Acceso libre en red local (#15)

- Petición: «la 15 significa quitar el login de la consola. Dejarla libre para poder entrar ya que solo va a funcionar en el entorno local».
- Rama `feat/acceso-libre`, cambio de OpenSpec `acceso-libre`, aprobado por el usuario (usuario fijo: `admin`).
- **Decisiones:** opción por variable de entorno, desactivada por defecto, para no cambiar otros despliegues; usuario existente (no anónimo) para que el progreso y las matrículas sigan funcionando; la sesión se crea al vuelo y CSRF se mantiene; en titan solo es accesible por la LAN (Traefik `lan-only`).
- Riesgo aceptado por el usuario: cualquiera en la red local entra como `admin`.

### Diagramas de refuerzo

- Petición: «aquí por ejemplo puedes poner un diagrama dinámico para reforzar la idea, por favor revisa en el curso todos los sitios donde aplicaría un diagrama dinámico e interactivo».
- Rama `aif-c01/diagramas`, cambio de OpenSpec `diagramas-refuerzo`, aprobado por el usuario (los 19 propuestos).
- Revisión de los 33 apartados de teoría sin diagrama; descartados los que una tabla explica mejor, los que ya tienen un diagrama equivalente y los parámetros de inferencia (el orden en que se aplican depende del modelo).
- **Decisiones:** mismo sistema que los 25 existentes (Mermaid + `nodos`: animación, modal por caja, claro, oscuro y móvil); sin datos nuevos, cada caja resume el texto del apartado; cadenas largas en vertical por el móvil; títulos de subgrupo cortos (Mermaid corta los largos).
- **Revisión independiente:** 0 críticos, 4 importantes (orden del árbol de pago, que mandaba a On-Demand una carga interrumpible; orden de los criterios de elección de modelo; alcance de Guardrails frente al envenenamiento; RAG frente a no meter datos personales en el modelo) y 11 menores. Todo aplicado.
- **Verificación:** validador, 44/44 diagramas Mermaid válidos y navegador (todas las cajas abren su modal, sin errores de consola, claro, oscuro y móvil).

## 2026-11-20

### Alternativas en cada «cuándo no usar» (#26)

- Petición: «se debe dar más explicaciones; por ejemplo, en 00-base-aws/teoria, cuando se habla de Amazon S3 se dice que no debe usarse para bases de datos transaccionales: hay que indicar qué se debe usar en ese caso». El usuario pidió primero dejarlo anotado (issues #26 y #27) y después «dale».
- Rama `aif-c01/alternativas`. Mantenimiento de contenido sin requisitos nuevos de la consola, sin cambio de OpenSpec (como la guía v1.2); la regla queda en `AGENTS.md`.
- **Decisiones:** la alternativa, dentro del alcance si existe (EBS y EFS, que el examen no evalúa, solo se nombran); para productos cerrados, el sustituto oficial o la constancia de que AWS no lo indica, comprobado en sus avisos de disponibilidad (Audit Manager, A2I, Ground Truth); Clarify se mantiene como respuesta clásica del examen para sesgo y SHAP.
- **Revisión independiente:** 0 críticos; 5 importantes (lista incompleta de almacenes de Knowledge Bases, Bedrock Evaluations presentado como sustituto de Clarify en ML clásico, Trainium, filas de `05/servicios.md` sin trasladar, filas que seguían sin alternativa) y 7 menores. Todo aplicado.

### Mapa de servicios (#27)

- Petición: «necesito cuadro resumen de los servicios que hay en AWS con su logo, como apartado de revisión global para hacernos una idea de la foto global, y un diagrama de dónde se usa o se relaciona cada uno».
- Rama `feat/mapa-servicios`, cambio de OpenSpec `mapa-servicios`.
- **Decisiones del usuario:** subir los iconos al repositorio (excluidos de MIT y CC BY con una nota en `LICENSE`) y una página aparte del curso, no un módulo.
- **Iconos:** las condiciones de AWS permiten usar sus *Architecture Icons* en diagramas y materiales como presentaciones, pero no dan permiso explícito para redistribuir los ficheros; el paquete no trae licencia. Se usan sin modificar (paquete de julio de 2026, 54 ficheros de 48 px, 304 KB). Las funcionalidades llevan el icono de su servicio; Kiro, Strands Agents, Trainium, Inferentia, fmeval y AI Service Cards no tienen icono propio.
- **Diseño:** el cuadro se genera del glosario para que no se desactualice; la categoría y el alcance salen de `fuentes/servicios-alcance.md`, y los módulos, de los `servicios.md`. Los 51 servicios *in scope* ya tenían entrada en el glosario.
- **Lección de Mermaid:** dentro de un subgrupo, `direction TB` pone en fila las cajas sin enlaces y `direction LR` las apila; las flechas que cruzan subgrupos desordenan el diagrama: mejor enlazar subgrupos enteros y usar `~~~` para colocar un bloque.
- **Verificación:** 270 pruebas de pytest (6 nuevas), validador, 4/4 diagramas válidos y navegador (enlace en el menú, 80 filas en 13 grupos, iconos, filtro, modal, claro, oscuro y móvil, sin errores de consola).

### Revisión con las guías de estudio: módulo 00 (#31)

- Petición: «revisar tema por tema y confrontarlo con la información de los libros .md […] haz una issue por apartado del curso para ir capítulo a capítulo de la certificación en la web validando». Issues #31 a #37 (módulos 00 a 05 y, al final, simulacro, chuleta, glosario y mapa). Se empieza por el 00.
- Material: las dos guías de estudio de 2025 en Markdown y sus 201 preguntas de práctica, en titan y fuera del repositorio (`CLAUDE.local.md`). No se copia nada; cada dato se comprueba y se cita en `docs.aws.amazon.com` o `aws.amazon.com`.
- Rama `aif-c01/revision-libros-00`. Mantenimiento de contenido sin requisitos nuevos de la consola: sin cambio de OpenSpec (como #26).
- **Hallazgos para el 00** (Taulli, cap. 1 y 2; preguntas TAU-C2 y TAU-PE-1 a 6):

  | Tema | Estado antes | Qué se hizo |
  |---|---|---|
  | Qué es la nube y sus ventajas | Faltaba | Definición de AWS y las seis ventajas |
  | Modelos de despliegue (nube, híbrido, local) | Faltaba | Tabla con cuándo encaja cada uno |
  | IaaS, PaaS y SaaS | Faltaba (lo preguntan dos cuestionarios) | Tabla, diagrama anidado y relación con la responsabilidad compartida |
  | Zonas de disponibilidad, Local Zones y ubicaciones de borde | Solo había Regiones | Apartado «Infraestructura global» con diagrama |
  | Responsabilidad compartida | Faltaban el cifrado, los servicios abstraídos y los controles compartidos | Añadidos |
  | IAM | Faltaba Access Analyzer | Añadido |
  | Precios | Faltaban el aviso de Spot, Dedicated Hosts, los tipos de Savings Plans y Pricing Calculator | Añadidos; el glosario decía que Savings Plans era solo para EC2 |
  | Responsabilidad compartida básica, IAM, EC2, S3, Lambda | Ya cubierto | Sin cambios |

- **Discrepancias de los libros con la documentación vigente** (prevalece la documentación):
  - Uno de los libros dice que Amazon VPC permite lanzar recursos en las instalaciones del cliente: es AWS Outposts; VPC es una red virtual dentro de AWS.
  - Una zona de disponibilidad no es «varios» centros de datos, sino **uno o varios**.
  - Capa gratuita: los libros describen la de 12 meses; desde julio de 2025 son créditos y un plan gratuito de hasta seis meses (el curso ya lo recogía).
  - Ejemplos de SaaS de AWS que ya no sirven: Amazon Chime dejó de tener soporte el 20 de febrero de 2026 y la página de Amazon WorkDocs ya no existe. AWS no clasifica sus servicios como PaaS o SaaS: el curso usa la distinción oficial entre servicios de infraestructura y servicios abstraídos.
  - Los libros dan 36 Regiones o similares; la documentación consultada da 34 y la portada de AWS, 39. El curso no cita la cifra.
- **Verificación:** validador sin avisos, cobertura (CP 4/4, 33 de repaso), 270 pruebas de pytest y 7/7 diagramas Mermaid válidos.

### Banco local de preguntas de los libros

- Petición: «incluir más test en cada apartado en base a los test en español que existan en los documentos que he subido […] no revises si están repetidas sino añade las que hay en las revisiones de cada capítulo y aparte un test nuevo final con todas las preguntas que haya en los libros».
- **Decisión del usuario:** las preguntas de los libros tienen copyright y este repositorio es público, así que **solo viven en titan**, fuera de git, hasta que se resuelva la privacidad del repositorio. Aquí solo entra el soporte genérico de la consola.
- **Diseño:** `cursos/<curso>/modulos/<NN>/libros.yaml`, opcional e ignorado por git. Banco aparte (`banco: libros`), con validación mínima (no pasa por el esquema de las preguntas propias, que exige referencia oficial y explicación de cada distractor) y fuera del repaso, el examen, el mixto, el dominio y el simulacro. Sí entra en «Repetir falladas». En «Tests», apartado «Preguntas de los libros»: por módulo, con un número de preguntas o todas, y un test final con todas, sin el tope de 100.
- Los ficheros los genera un script que vive junto a los libros, fuera del repositorio. El preparado de las preguntas, su reparto por módulo y la clasificación por dominio del test inicial y del examen de práctica están en su propio journal.
- **Verificación:** 274 pruebas de pytest (4 nuevas), validador, cobertura y glosario sin cambios.

## 2026-11-21

### Revisión con las guías de estudio: módulo 01 (#32)

- Petición: «comienza con las revisiones». Segunda issue de la serie #31 a #37, con el mismo método que el módulo 00. Rama `aif-c01/revision-libros-01`, sin cambio de OpenSpec.
- Material: Elango, capítulos 1, 3, 4 (parte de IA y ML), 7 (métricas) y 8 (MLOps); Taulli, capítulos 3 y 5; y sus preguntas ELA-C1, C3, C4, C8, TAU-C3, C5 y las de ELA-AT y TAU-PE del dominio 1. No se copia nada; cada dato se comprueba y se cita en `docs.aws.amazon.com` o `aws.amazon.com`.
- **Hallazgos por objetivo** (teoría):

  | Objetivo | Tema | Estado antes | Qué se hizo |
  |---|---|---|---|
  | 1.1.1 | Característica y etiqueta; parámetro frente a hiperparámetro | Faltaba | Definiciones y ajuste automático de modelos |
  | 1.1.1 | Cómo se corrige el sobreajuste o el subajuste; generalización | Solo se detectaba | Técnicas (más datos, *early stopping*, regularización, *pruning*, *ensembling*) |
  | 1.1.1 | No toda la IA es ML | Implícito | Una frase (sistemas de reglas) |
  | 1.1.2 | ML clásico frente a aprendizaje profundo (datos, características, cómputo, interpretabilidad) | Faltaba | Tabla |
  | 1.1.2 | CNN, RNN y *transformer* | Faltaba | Tabla para reconocerlas |
  | 1.1.4 | Datos semiestructurados; entrenamiento, validación y prueba; alta dimensionalidad | Faltaba | Añadidos |
  | 1.1.5 | Semisupervisado y aprendizaje por transferencia | Faltaba | Añadidos, con trampa frente a no supervisado |
  | 1.1.5 / 1.2.3 | Algoritmos integrados (k-means, k-NN, XGBoost, Linear Learner, Random Cut Forest, PCA) | Faltaba | Tabla y trampa «la k engaña» |
  | 1.2.2 | Objetivo no medible, datos malos o sin derecho de uso, explicabilidad obligatoria; RPA frente a IA | Parcial | Tres viñetas y nota sobre RPA |
  | 1.2.4 | IDP; clasificación, detección y segmentación de imágenes | Faltaba | Fila de IDP y tabla de tareas de visión |
  | 1.2.5 | Funcionalidades que deciden (diarización, vocabulario y PII de Transcribe, terminología de Translate, análisis de documentos de Textract, Face Liveness, motores de Polly, intenciones y ranuras de Lex) | Faltaba | Tabla |
  | 1.2.5 | SageMaker Studio, Data Wrangler, Feature Store, ajuste automático | Faltaba | Filas en capacidades de SageMaker AI |
  | 1.3.1 | KPI; pasos del procesamiento de datos (recogida, preparación, EDA, ingeniería de características) | Parcial | Desglose |
  | 1.3.1 / 1.3.5 | Deriva de datos frente a deriva de concepto | Solo «deriva» | Tabla con ejemplo y cómo se detecta |
  | 1.3.4 | Feature Store, Data Wrangler, Cost Explorer, Budgets y Quick por etapa | Faltaba | Filas nuevas |
  | 1.3.5 | Despliegue seguro: azul/verde (todo a la vez, canario, lineal), *rolling*, prueba en sombra; CI/CD e IaC; MLflow y Model Registry | Faltaba | Tabla, diagrama nuevo y trampa «sombra no es A/B» |
  | 1.3.6 | Errores de tipo I y II; matriz de confusión multiclase; MSE, RMSE, MAE y R² con ejemplo; implicación de usuarios y desglose del ROI | Parcial | Añadidos |
  | 1.1.3, 1.2.1, 1.2.6, 1.3.2, 1.3.3 | Inferencia, valor de la IA, ML frente a FM, origen de los modelos, API gestionada o autoalojada | Ya cubierto | Sin cambios |

- **Preguntas de los libros:** de 68 revisadas, 30 ya estaban cubiertas en concepto y trampa, 18 tenían el concepto pero no la trampa y 20 no estaban cubiertas (4 de ellas son de los dominios 2 o 3 y se dejan para su módulo). Los huecos se cubren con 16 preguntas de repaso (R1-043 a R1-058) y 17 de examen (D1-083 a D1-099), todas propias. Quedan fuera, por prioridad baja o fuera del alcance: lematización y *stopwords*, *endpoints* multimodelo y MLOps frente a LLMOps.
- **Discrepancias de los libros con la documentación vigente** (prevalece la documentación):
  - Presentan como vigentes servicios que ya no admiten clientes nuevos: Amazon Forecast (desde el 29 de julio de 2024; AWS remite a SageMaker Canvas), Amazon Fraud Detector (desde el 7 de noviembre de 2025), Amazon Kendra (AWS remite a Bedrock Knowledge Bases), SageMaker Studio Lab y el modelado de temas y la detección de eventos de Comprehend. También Model Monitor, Clarify, Ground Truth y Experiments, ya avisados en el curso. Clarify y Ground Truth constan además como servicios en mantenimiento desde el 30 de junio de 2026.
  - Data Wrangler está hoy dentro de SageMaker Canvas, y QuickSight forma parte de Amazon Quick.
  - Uno de los libros asocia la inferencia asíncrona a las series temporales: la asíncrona se define por el tamaño de la carga y la duración, no por el tipo de dato.
  - Uno de los libros dice que Model Monitor detecta la deriva «en tiempo real»: funciona con trabajos programados.
  - Un ejemplo de MSE de un libro tiene un error aritmético; el curso usa un ejemplo propio.
  - Para el fraude, un libro prioriza la precisión y el otro F1; el curso mantiene su criterio (F1 si pesan los dos errores, la métrica según el error más caro).
  - Algunas tablas de un libro presentan k-NN como agrupamiento: es supervisado. Se aprovecha como trampa.
- **Revisión independiente:** 3 hallazgos críticos (tres preguntas de examen demasiado próximas a preguntas de los libros: se reescribieron con otro escenario, otra restricción y otros distractores), 11 importantes (otras preguntas y tres trampas derivadas de distractores de los libros, fuentes que no respaldaban la deriva de concepto, la cifra de transformaciones de Data Wrangler o los errores de tipo I y II, repaso que adelantaba escenarios del examen, una pista en un enunciado, dificultades mal calibradas y matices sobre Kendra y el sobreajuste) y 4 menores. Todos aplicados; la deriva de concepto se cita ahora en AWS Prescriptive Guidance, la matriz de confusión en SageMaker Canvas, y se añaden AnalyzeExpense y AnalyzeID de Textract.
- **Verificación:** validador sin avisos, cobertura (1.1: 25 preguntas y 20 de repaso; 1.2: 38 y 18; 1.3: 36 y 20), 274 pruebas de pytest, 47/47 diagramas Mermaid válidos y glosario regenerado (271 términos, 23 nuevos).

### Revisión con las guías de estudio: módulo 02 (#33)

- Petición: «cuando termine abre el PR y sigue con la 33». PR #41 abierto para el módulo 01. Rama `aif-c01/revision-libros-02`, creada a partir de la del 01 para no chocar en el glosario, el journal y el CHANGELOG mientras #41 no se fusione.
- Material: Elango, capítulos 2, 3 y 4 (parte de IA generativa), 5 (selección de modelos) y 8 (ciclo de vida del modelo fundacional); Taulli, capítulos 4 y 6; y sus preguntas ELA-C2, ELA-C4 (IA generativa), TAU-C4, TAU-C6 y las de ELA-AT y TAU-PE del dominio 2 (estas están en el banco local del simulacro).
- El módulo ya cubría casi todo y estaba más al día que los libros (niveles Priority, Flex y Reserved, AgentCore, Quick, Kiro, MCP y A2A). **Hallazgos por objetivo:**

  | Objetivo | Tema | Estado antes | Qué se hizo |
  |---|---|---|---|
  | 2.1.1 | Familias generativas: GAN y VAE, además de *transformer* y difusión | Faltaba | Tabla y trampa (texto a imagen hoy es difusión) |
  | 2.1.3 | Ciclo de vida de los modelos de Bedrock (activo, *legacy*, fin de vida) | Solo el caso Nova | Párrafo y trampa |
  | 2.1.4 | Razonamiento (más *tokens* de salida), imagen por imagen y vídeo por segundo, «abierto no es gratis» | Faltaba | Tres viñetas |
  | 2.2.2 | Causa de las alucinaciones; riesgo de reputación | Parcial | Frase y fila nueva |
  | 2.2.3 | Tiempo hasta el primer *token* frente a tiempo total; ficha del modelo; *benchmarks* frente a datos propios | Faltaba | Párrafo y reglas |
  | 2.2.4 | Eficiencia de negocio frente a técnica; satisfacción del cliente | Parcial | Aclaración |
  | 2.3.1 | Bedrock Marketplace, Custom Model Import, Bedrock Data Automation; JumpStart sin coste adicional y con evaluación | Faltaba | Filas en la tabla y en `servicios.md` |
  | 2.3.3 | Sostenibilidad: silicio eficiente (Trainium) | Faltaba | Frase con la referencia del Machine Learning Lens |
  | 2.3.4 | Modelos personalizados e importados bajo demanda; Marketplace por instancia; Guardrails y Knowledge Bases aparte; «producción no implica *Provisioned Throughput*» | Faltaba | Viñetas y nota |
  | 2.1.2, 2.1.5, 2.1.6, 2.2.1, 2.3.2 | Casos de uso, ingeniería de contexto, IA agéntica, ventajas | Ya cubierto | Sin cambios |

- **Preguntas de los libros:** de 42 revisadas, 18 ya estaban cubiertas, 11 tenían el concepto pero no la trampa, 3 no estaban cubiertas y 10 son del dominio 3 (cubiertas en el módulo 03). Se añaden 10 preguntas de repaso (R2-037 a R2-046) y 10 de examen (D2-082 a D2-091), propias. Se descartan, por no encontrar fuente oficial de AWS que las respalde, la codificación posicional y el codificador y decodificador del *transformer*.
- **Discrepancias de los libros con la documentación vigente** (prevalece la documentación):
  - Uno de los libros define *chunking* como agrupar *tokens* en frases; en AWS es partir documentos antes de generar sus *embeddings*.
  - Generar imágenes a partir de texto: un libro da GAN; la familia que se usa hoy es la difusión.
  - Un libro dice que los modelos fundacionales se preentrenan de forma «semisupervisada»; AWS dice autosupervisada.
  - Ambos libros asocian modelo personalizado con *Provisioned Throughput* obligatorio y producción con *Provisioned Throughput*; hoy hay inferencia bajo demanda en modelos compatibles y Custom Model Import, y los niveles Priority, Flex y Reserved.
  - Precios por cada 1 000 *tokens*: AWS publica hoy por millón.
  - Amazon Q Business y Q Developer, Agents for Amazon Bedrock y QuickSight aparecen como vigentes (el curso ya lo trataba). El acceso a modelos ya no requiere solicitarlo modelo a modelo.
  - Un libro propone ajuste fino o bajar la temperatura contra las alucinaciones; el curso mantiene RAG, anclaje con Guardrails y verificación.
- **Revisión independiente:** 2 hallazgos críticos (una pregunta de examen cuya respuesta no respaldaba la fuente citada y una de repaso demasiado próxima a una de los libros: se reescribieron), 10 importantes (el ciclo de vida de Bedrock tiene dos políticas según la fecha de lanzamiento del modelo, con acceso ampliado más caro en los anteriores; el 25 % de Trainium es un ejemplo concreto de AWS; Marketplace cobra además el software del proveedor; la facturación de vídeo por segundo no se pudo verificar y se retiró; ejemplos y escenarios demasiado próximos a los libros; repaso que adelantaba el examen; distractores débiles y respuestas que destacaban por su forma) y 4 menores. Todos aplicados.
- **Verificación:** validador sin avisos, cobertura (2.1: 36 preguntas y 20 de repaso; 2.2: 25 y 12; 2.3: 30 y 14), 274 pruebas, 47/47 diagramas, markdownlint sin errores y glosario regenerado (278 términos, 7 nuevos).

### Revisión con las guías de estudio: módulo 03 (#34)

- Petición: «continúa tú solo de forma autónoma todo lo que puedas hacer sin preguntar nada». Se siguen las issues #34 a #37 con el mismo método, un PR por issue. Rama `aif-c01/revision-libros-03`, creada a partir de la del 02.
- Material: Elango, capítulos 5, 6 y 7; Taulli, capítulos 6 y 7; y sus preguntas ELA-C5, ELA-C6, ELA-C7, TAU-C6, TAU-C7 y las de ELA-AT y TAU-PE del dominio 3.
- El módulo ya cubría los 19 objetivos con más detalle y más al día que los libros. **Hallazgos:**

  | Objetivo | Tema | Estado antes | Qué se hizo |
  |---|---|---|---|
  | 3.1.2 | Semilla (*seed*) de los modelos de imagen | Faltaba | Párrafo |
  | 3.1.3 | `Retrieve` frente a `RetrieveAndGenerate`; filtros por metadatos | Solo la idea | Párrafo con las dos operaciones |
  | 3.1.3 | Análisis de documentos: inteligente y automático en la Managed Knowledge Base; por defecto, Bedrock Data Automation o modelo fundacional en la *customer-managed* | Faltaba | Párrafo, tabla y diagnóstico típico (tablas ignoradas) |
  | 3.1.6 | Piezas de Bedrock Agents *Classic* (grupos de acciones, Knowledge Base, versión y alias, traza) y colaboración multiagente con supervisor | Faltaba | Tabla y trampa de papeles (la Knowledge Base guarda, el agente actúa) |
  | 3.2.3 | Modalidades de Guardrails: Classic (inglés, francés y español) frente a Standard (más idiomas, inferencia entre Regiones) | Faltaba | Párrafo, trampa y preguntas |
  | 3.2.4 | Exposición frente a inyección | Parcial | Trampa |
  | 3.4.5 | Medir la satisfacción con el análisis de sentimiento de Amazon Comprehend | Faltaba | Párrafo |
  | 3.3.1 | Preentrenamiento continuado en Bedrock (#11) | Marcador | Nueva consulta sin cambios; comentario en #11 |
  | Resto | Selección, parámetros, RAG, bases vectoriales, *prompts*, ajuste fino, evaluación | Ya cubierto | Sin cambios |

- **Preguntas de los libros:** de 50 revisadas, 24 ya estaban cubiertas, 18 tenían el concepto pero no la trampa y 8 no estaban cubiertas. Se añaden 7 preguntas de repaso (R3-045 a R3-051) y 7 de examen (D3-095 a D3-101), propias. Se descartan, por no encontrar fuente oficial de AWS: el coste total de propiedad como criterio de selección, el olvido catastrófico, el *red teaming*, las preguntas tendenciosas como mala práctica y la recomendación de no ajustar a la vez temperatura y top-p.
- **Discrepancias de los libros con la documentación vigente** (prevalece la documentación):
  - Presentan el preentrenamiento continuado como disponible en Bedrock (ver #11) y Agents for Amazon Bedrock como opción para proyectos nuevos (hoy *Classic*, sin clientes nuevos).
  - Un libro llama «máximo de *tokens*» a la ventana de contexto.
  - Un libro sitúa la temperatura hasta 2,0 y da rangos «recomendados» de top-p; los rangos dependen del modelo.
  - Un libro recomienda bajar la temperatura contra las alucinaciones y SageMaker Clarify y Model Monitor para evaluar (cerrados a clientes nuevos).
  - Un libro presenta el modelo destilado como apto para dispositivos en el borde; el de Bedrock se sirve en Bedrock.
  - Una pregunta de un libro tiene la clave contradictoria con su explicación (parámetros de muestreo y tamaño del modelo); otra da preentrenamiento continuado donde el enunciado describe aprendizaje por transferencia.
  - El acceso a los modelos ya no se solicita modelo a modelo.
- **Revisión independiente:** 1 hallazgo crítico (la tabla de analizadores solo vale para la *customer-managed* Knowledge Base; la gestionada usa siempre su análisis inteligente: corregidos teoría, glosario y dos preguntas), 7 importantes (la ampliación de «exposición» a los datos de entrenamiento no tenía fuente oficial y se retiró; una pregunta de modos de inferencia en un objetivo de coste de personalización, sustituida por una de destilación; las modalidades de Guardrails no estaban en la teoría; pistas de forma en dos preguntas; un alias del glosario que chocaba con la evaluación de RAG; y una mención a los libros en la nota de #11, retirada) y 6 menores. Aplicados todos salvo el de no titular secciones «Revisión con las guías de estudio» en las referencias de los módulos 01 y 02, que se deja como en el módulo 00 (el journal ya documenta la revisión).
- **Verificación:** validador sin avisos, cobertura (3.1: 37 preguntas y 21 de repaso; 3.2: 24 y 12; 3.3: 16 y 7; 3.4: 24 y 11), 274 pruebas, 47/47 diagramas, markdownlint sin errores y glosario regenerado (281 términos, 3 nuevos).

### Revisión con las guías de estudio: módulo 04 (#35)

- Rama `aif-c01/revision-libros-04`, a partir de la del 03. Material: Elango, capítulo 9; Taulli, capítulo 8; preguntas ELA-C9, TAU-C8 y las de ELA-AT y TAU-PE del dominio 4. Desde esta issue se trabaja en paralelo: el análisis de los módulos 04 y 05 y de la #37 se lanzó a la vez.
- El módulo ya cubría los 11 objetivos y estaba más al día que los libros. **Hallazgos:**

  | Objetivo | Tema | Estado antes | Qué se hizo |
  |---|---|---|---|
  | 4.1.5 | Reequilibrar un conjunto (sobremuestreo, submuestreo, SMOTE con *Balance data* de Canvas) | Faltaba | Párrafo |
  | 4.1.6 | Parada temprana y regularización contra el sobreajuste | Parcial | Ampliado |
  | 4.1.7 | Los cuatro tipos de Model Monitor (calidad de datos y del modelo, deriva del sesgo y de la atribución) | Parcial | Párrafo con el sustituto para proyectos nuevos |
  | 4.1.7 | A2I: flujos integrados para Textract y Rekognition (umbral de confianza o muestreo aleatorio) frente a Ground Truth | Una fila | Párrafo y trampa |
  | 4.2.2 | Model Registry frente a Model Cards | De pasada | Fila en la tabla y trampa |
  | 4.2.4 | RLHF como alineamiento con valoraciones humanas | Faltaba | Frase con remisión al módulo 03 |
  | Resto | Rasgos, Guardrails, riesgos legales, sesgo, transparencia, compromisos, diseño centrado en las personas | Ya cubierto | Sin cambios |

- **Preguntas de los libros:** de 20 revisadas, 11 ya estaban cubiertas, 8 tenían el concepto pero no la trampa y 1 era de otro dominio (RLHF, cubierta en el 03). Se añaden 5 preguntas de repaso (R4-035 a R4-039) y 5 de examen (D4-076 a D4-080). Se descartan, sin fuente oficial de AWS: los principios de diseño centrado en las personas de un curso de formación, las explicaciones contrafactuales y la elección de Región por su huella de carbono (la página del pilar de sostenibilidad se marca como solo de referencia histórica).
- **Discrepancias de los libros con la documentación vigente:** presentan Clarify, Model Monitor, A2I y Ground Truth como vigentes para cualquier cliente; uno atribuye a Clarify la deriva de la calidad de los datos (es Model Monitor); uno da a entender que Automated Reasoning checks evita errores (solo detecta y solo admite inglés de EE. UU.); y una pregunta tiene opciones que no encajan con el enunciado.
- **Revisión independiente:** 0 críticos, 12 importantes (una pregunta de examen casi igual a otra existente y otra de repaso que repetía una anterior, rehechas; pistas en enunciados y respuestas que destacaban por su forma; repaso que adelantaba el examen; la lista de integraciones de A2I exageraba lo que dice AWS; RLHF colocado como principio de la guía; trampas sin el sustituto de los servicios cerrados) y 5 menores. Todos aplicados.
- **Verificación:** validador sin avisos, cobertura (4.1: 53 preguntas y 29 de repaso; 4.2: 27 y 10), 274 pruebas, markdownlint sin errores y glosario regenerado (284 términos, 3 nuevos).

### Revisión con las guías de estudio: módulo 05 (#36)

- Rama `aif-c01/revision-libros-05`, a partir de la del 04. Material: Elango, capítulo 10; Taulli, capítulo 9; preguntas ELA-C10, TAU-C9, ELA-AT-18 y TAU-PE-47 a 54.
- El módulo ya cubría los 8 objetivos con más detalle que los libros. **Hallazgos:**

  | Objetivo | Tema | Estado antes | Qué se hizo |
  |---|---|---|---|
  | 5.1.1 | *Endpoints* FIPS de Bedrock | Faltaba | Fila y entrada de glosario |
  | 5.1.1 / 5.1.3 | Dónde detectar datos personales: Macie (S3), Comprehend (texto de la aplicación), Guardrails (entradas y salidas del modelo) | Parcial | Filas en la tabla de decisión y trampa |
  | 5.1.4 | Defensa en profundidad (enfoque por capas del pilar de seguridad) | Faltaba | Párrafo |
  | 5.2.1 | Normativas (HIPAA, PCI DSS, RGPD, SOC e ISO) y qué hace el cliente en cada una; BAA y documentos de ISV en Artifact | Faltaba | Tabla y trampas |
  | 5.2.2 | Soberanía frente a residencia de los datos | Faltaba | Fila en la tabla de gobierno de datos |
  | 5.2.3 | Qué controla el cliente en cada ámbito de la AI Security Scoping Matrix | Parcial | Párrafo con las descripciones de la matriz |
  | Resto | Servicios de protección, citación, ingeniería de datos segura, alucinaciones, servicios de gobierno, procesos | Ya cubierto | Sin cambios |

- **Preguntas de los libros:** de 21 revisadas, 8 ya estaban cubiertas, 4 tenían el concepto pero no la trampa y 9 no estaban cubiertas (4 de ellas sobre servicios fuera de alcance o con un enunciado ambiguo). Se añaden 5 preguntas de repaso (R5-031 a R5-035) y 5 de examen (D5-070 a D5-074). Se descartan, sin fuente oficial de AWS: MITRE ATLAS, los ataques adversarios de evasión o de extracción del modelo y la definición de «carga de trabajo regulada».
- **Discrepancias de los libros con la documentación vigente:** presentan Audit Manager como vigente; uno da Shield, WAF, Cognito, GuardDuty y Security Hub como herramientas centrales (fuera de alcance); uno atribuye a Cognito los límites de peticiones; uno afirma que Bedrock no guarda nada de los *prompts* (depende del registro de invocaciones que active el cliente y de la detección de abusos de cada modelo); y una pregunta tiene dos opciones casi equivalentes.
- **Revisión independiente:** 2 críticos (una pregunta de repaso demasiado próxima a una de un libro y una de examen que duplicaba otra y afirmaba algo sobre soberanía que su referencia no respalda: reescritas, la segunda sobre *endpoints* FIPS), 9 importantes (otra pregunta de repaso con las opciones de un libro, afirmaciones sobre la matriz y sobre la soberanía sin respaldo, una definición de «carga regulada» retirada, una respuesta discutible, pistas y repaso que adelantaba el examen, y la entrada de glosario de FIPS que faltaba) y 4 menores. Todos aplicados.
- **Verificación:** validador sin avisos, cobertura (5.1: 45 preguntas y 21 de repaso; 5.2: 29 y 14), 274 pruebas, markdownlint sin errores y glosario regenerado (291 términos, 7 nuevos).

### Revisión con las guías de estudio: simulacro, chuleta, glosario y mapa (#37)

- Rama `aif-c01/revision-libros-06`, a partir de la del 05 y en un *worktree* aparte (`~/Cursos/certificaciones-06`) para trabajar en paralelo mientras se revisaba el módulo 05. La issue pedía hacerla cuando estuvieran cerradas las de los módulos; se hace al final de la cadena de PR, que depende de todas ellas.
- **Formato del examen:** la guía vigente (v1.2, 29 de octubre de 2026) solo enumera preguntas de **opción múltiple** y de **respuesta múltiple**; el anuncio de AWS de 2024 y algunas copias de la guía incluyen también ordenación y emparejamiento. Abierta la [issue #45](https://github.com/monghithub/certificaciones/issues/45) (`verificar`) para que el responsable decida si el simulacro y `curso.yaml` se adaptan; mientras tanto, la chuleta, el README del curso y el del simulacro citan la guía vigente y presentan la ordenación y el emparejamiento como práctica del curso. Verificados también: 65 preguntas (50 puntúan), 90 minutos, 100–1.000 con aprobado en 700, sin penalización, puntuación compensatoria, 100 USD, Pearson VUE presencial o en línea, español de España entre los idiomas y validez de 3 años.
- **Simulacro:** el reparto por dominio coincide con los pesos oficiales (13/16/18/9/9) y las 14 tareas tienen preguntas. Por tipos sobra opción múltiple y faltan unas 3 de respuesta múltiple respecto a `curso.yaml`, y 11 objetivos no tienen ninguna pregunta (1.1.3, 1.2.2, 1.2.3, 1.3.2, 1.3.4, 2.1.3, 2.3.3, 3.2.5, 3.4.5, 4.1.7 y 4.2.2). No se cambia hasta resolver #45, porque el reparto por tipos depende de esa decisión. Los conceptos que preguntan los tests de los libros y no estaban en ningún módulo eran dos: el preprocesamiento de texto (añadido al módulo 01) y la «carga de trabajo regulada» (sin fuente oficial).
- **Chuleta:** formato del examen corregido y ampliado (tipos según la guía vigente, puntuación compensatoria, precio, modalidades, idiomas y validez), una línea de estrategia basada en el propio curso (ritmo y restricción que decide) y recordatorios de lo añadido en esta revisión (D1 a D5). La posibilidad de marcar preguntas para revisarlas no aparece en la guía y no se incluye.
- **Glosario:** 6 términos nuevos con fuente oficial (gobierno de datos, regularización, codificador y decodificador, PCA, preprocesamiento de texto y SageMaker Model Dashboard) y alias nuevos («alta varianza», «alto sesgo», «ajuste de hiperparámetros»). Se descartan, sin fuente oficial de AWS: capacidades emergentes, modelos de lenguaje pequeños (SLM) y *red teaming*. El codificador, el decodificador y la codificación posicional, que en la revisión del módulo 02 se descartaron por falta de fuente, se añaden ahora al módulo 02 con la página «What are transformers» de AWS.
- **Revisión independiente:** 0 críticos, 3 importantes (el README del curso y el del simulacro contradecían a la chuleta sobre los tipos de pregunta; el párrafo de estrategia seguía de cerca el orden y los ejemplos de una de las guías de estudio y se rehízo con el material propio del curso; y un alias de PCA, «reducción de dimensiones», tenía un sentido más amplio en el módulo 01) y 6 menores. Todos aplicados.
- **Mapa de servicios:** su cuadro resumen se genera desde el glosario, así que ya incluye los servicios nuevos de la serie (Feature Store, Data Wrangler, Studio, Model Dashboard, Bedrock Marketplace, Custom Model Import, Data Automation y los cerrados a clientes nuevos, en «otros»). Los diagramas no necesitan cambios.

### Fusión de la serie y simulacro con los tipos de la guía v1.2 (#45)

- Petición: «hazlo todo» (fusionar los PR, resolver #45, desplegar y #40).
- **Fusión:** PR #41, #42, #43, #44, #46 y #47 fusionados en orden en `main` con la CI en verde; issues #32 a #37 cerradas. Al borrar la rama de #41, GitHub cerró #42 en lugar de cambiar su base: se restauró la rama, se reabrió #42 y, para el resto, se cambió la base a `main` con la API antes de fusionar (`gh pr edit` falla por la retirada de Projects classic). Ramas borradas al final.
- **Despliegue en titan:** `./desplegar.sh --solo-cursos` y reinicio del contenedor; versión `bc22e29`, consola sana y glosario con los términos nuevos.
- **Decisión sobre #45** (tomada al pedir el usuario que se hiciera todo): prevalece la guía oficial, así que el **simulacro** usa solo opción múltiple y respuesta múltiple, mientras que los **bancos de los módulos** mantienen la ordenación y el emparejamiento como práctica. Cambio de OpenSpec `simulacro-formato-v12`: `examen.tipos` y `examen.distribucion` en el manifiesto, error del validador si el simulacro usa otro tipo, 11 preguntas del simulacro sustituidas sobre los mismos objetivos (queda en 51 de opción múltiple y 14 de respuesta múltiple, con el mismo reparto por dominio y dificultad) y textos actualizados. Una prueba de la consola que quitaba el bloque `examen` con un reemplazo de texto pasa a hacerlo leyendo el YAML.
- El PR se deja **sin fusionar** para la revisión humana que pide el flujo de OpenSpec; al aprobarlo se archiva el cambio y se cierra #45.
- **Sigue pendiente:** los 11 objetivos sin pregunta en el simulacro (ver la entrada de #37).

### Propuesta: «Preguntar a Claude» en los tests (OpenSpec `consultas-claude`)

- Petición: «que en los exámenes se pudieran hacer preguntas a la IA que resolviera en background o cuando pudiera usando una sesión en segundo plano de Claude Code con esta cuenta […] en el propio navegador en modo conversación».
- **Decisiones del usuario:** en todos los tests y siempre (también antes de responder y en el simulacro cronometrado); modelo Sonnet; solo `admin`; fuentes: teoría del curso, documentación oficial de AWS y libros en Markdown.
- **Diseño:** cola en la base de datos de la consola, API interna con token y un trabajador en el anfitrión que llama a `claude -p` (con `--resume` para seguir la conversación) y solo usa herramientas de lectura y búsqueda. Comprobado en titan: la salida JSON trae `result` y `session_id`, y `--resume` solo encuentra la sesión si se lanza desde el mismo directorio de trabajo.
- No se implementa en esta sesión: el usuario pidió dejarlo «perfectamente indicado» para que lo desarrolle otra IA. Todo está en `openspec/changes/consultas-claude/` (guía de implementación en `design.md`, tareas en `tasks.md`) y en la issue de seguimiento.

### Implementación: «Preguntar a Claude» en los tests (#40)

- Rama `feat/consultas-claude` (en el *worktree* `~/Cursos/certificaciones-40`), tareas 1 y 2 de `openspec/changes/consultas-claude/tasks.md`. Lo hace otra IA a partir de la guía de `design.md`; el despliegue en titan (tarea 3.4) y el inventario de `~/Sistema` (3.5) quedan para quien lo encargó.
- **Consola:** `CONSULTAS_TOKEN` en `Settings` (mínimo 32 caracteres; sin él no se registran las rutas), modelos `Consulta` y `ConsultaMensaje` con la migración `0003`, `app/routes/consultas.py` (panel htmx, envío, «Reintentar», «Mis dudas» y conversación; solo `admin`, con CSRF) y la API interna con `Authorization: Bearer` (404 sin el token correcto). Panel en `pregunta.html` (todos los modos, antes y después de responder) y plegado en `resultado.html`; enlace «Mis dudas» en la cabecera.
- **Trabajador:** `scripts/consultas_trabajador.py` (biblioteca estándar) y la unidad `scripts/consultas-claude.service`. Prueba real única en titan de `claude -p … --model sonnet --output-format json --tools … --allowedTools … --add-dir …`: `permission_denials` vacío, sin pedir permisos, con `result`, `session_id`, `total_cost_usd` e `is_error`. Las pruebas usan un `claude` simulado.
- **Ajustes sobre el diseño:**
  - `consulta_mensaje` lleva además `actualizado`, porque la recuperación de los «procesando» de más de 15 minutos necesita la hora del último cambio de estado.
  - El sondeo cada 5 s se hace sobre un fragmento aparte con solo la conversación (`GET …/consultas/<pid>/mensajes`), no sobre el panel entero, para no borrar lo que se esté escribiendo en el formulario.
  - `reintentar` acepta `"contar": false`: la cuota agotada no gasta intentos (si no, tras tres esperas la duda acabaría en error). La respuesta de `siguiente` incluye `intentos`.
  - Se pasa también `--allowedTools` con las mismas herramientas, para que `WebFetch` y `WebSearch` no se denieguen en `-p`.
  - Los mensajes siguientes (`--resume`) añaden una nota con la respuesta del estudiante y la solución si ya ha respondido, para que Claude pueda comentarla aunque la primera duda fuera antes de responder.
  - La solución se incluye en el primer *prompt* sin haber respondido solo si la duda la pide de forma explícita («solución», «respuesta correcta», «cuál es la respuesta»…); un «¿cuál es la diferencia…?» no cuenta.
  - Las instrucciones fijas añaden «Escribe en Markdown, con los enlaces en formato [texto](URL)», porque la consola no convierte en enlaces las URL sueltas.
  - En `app.js`, los fragmentos del panel no relanzan la inicialización de la página (el sondeo reiniciaba el cronómetro del simulacro).
- **Verificación:** 304 pruebas de pytest (30 nuevas), validador, cobertura y glosario sin cambios, markdownlint sin errores e imagen Docker construida.
- **Revisión de seguridad independiente del PR #49** (2 críticos, 3 importantes y 8 menores), todo aplicado:
  - Críticos: `--allowedTools Read,Grep,Glob` sin rutas dejaba leer cualquier fichero del usuario (`~/.ssh`, `~/.claude`, el `.env` de la consola, la base de datos). Ahora `claude` va con `--restricted` (sin ajustes, permisos ni *plugins* del usuario y con las herramientas de ficheros confinadas a los directorios de trabajo), `--strict-mcp-config`, `--permission-mode dontAsk`, reglas con ruta absoluta (`Read(//…/cursos/<curso>/**)`, libros), `WebFetch(domain:docs.aws.amazon.com)` y `aws.amazon.com`, y `--disallowedTools` para `~/.ssh`, `~/.claude`, `~/.config`, `.env` y `data/`. Comprobado en `claude --help` qué opciones existen (no hay que inventar ninguna) y con una llamada real: lee `curso.yaml` y la lectura de `~/.ssh/known_hosts` queda en `permission_denials`. La unidad ya no carga el `.env` de la consola (con `SECRET_KEY`): usa `~/.config/consultas-claude.env` (600) solo con el token, y `claude` recibe un entorno mínimo (`HOME`, `PATH`, `LANG`, `USER`, `XDG_RUNTIME_DIR`).
  - Importantes: las imágenes Markdown se desactivan (quedan como enlace; la CSP ya era `img-src 'self' data:`); topes de 3 dudas en espera y 30 al día por usuario, y de gasto diario en el trabajador (`CONSULTAS_COSTE_DIARIO`, 5 USD, persistido en `gasto.json`) que pausa hasta el día siguiente; patrón de cuota preciso (*usage limit*, *rate limit*, *limit reached*, *overloaded*, 429, 529) con tope de repartos (`CONSULTAS_MAX_CUOTA`).
  - Menores: reparto atómico (`UPDATE … WHERE` y reintento si no cambia ninguna fila); `consulta_mensaje.repartos` y número de reparto obligatorio en `respuesta`, `reintentar` y `error` (solo en «procesando»); conversación creada a la vez en dos peticiones (`IntegrityError`) y `hx-disabled-elt`; tras un reintento normal se espera `CONSULTAS_ESPERA`; petición de la solución solo explícita; unidad sin `After=network-online.target`, con `NoNewPrivileges` y `TimeoutStopSec`. `InaccessiblePaths=` no se usa: en un servicio de usuario necesita espacios de nombres de usuario y titan los restringe (`kernel.apparmor_restrict_unprivileged_userns=1`). La API rechaza lo que llega con `X-Forwarded-For` o `Forwarded` (viene por Traefik). Documentado que en titan basta con el `.env` (su `compose.yaml` usa `env_file`) y que tras desplegar hay que volver a copiar la unidad si cambió.
  - La migración `0003` se modifica en el sitio (columna `repartos`) porque aún no se ha desplegado.
  - Verificación: 325 pruebas (51 nuevas con este cambio), validadores, markdownlint e imagen Docker.

### «Preguntar a Claude» desplegado en titan (#40)

- Implementación en el PR #49 (agente en paralelo en un *worktree*), con revisión independiente de seguridad: 2 críticos (Claude podía leer cualquier fichero del usuario, como `~/.ssh` o el `.env` de la consola, y heredaba sus secretos por el entorno), 3 importantes (imágenes en el Markdown como canal de salida, sin límite de gasto, patrón de cuota demasiado amplio) y 8 menores. Corregidos: `claude` con `--restricted --strict-mcp-config --permission-mode dontAsk`, lectura solo de los cursos y los libros, web solo de AWS, entorno mínimo, fichero de entorno propio del trabajador, sin imágenes, topes por usuario (3 en espera, 30 al día) y de 5 USD diarios, reparto atómico y API cerrada a peticiones que llegan por Traefik. Prueba real: la lectura de `~/.ssh` queda denegada.
- La propuesta de OpenSpec se dio por aprobada con el «hazlo todo» del usuario; cambio archivado y especificación `consultas-claude` creada.
- **Despliegue (2026-11-21):** `CONSULTAS_TOKEN` en el `.env` del despliegue, `./desplegar.sh` (migración `0003`), servicio de usuario `consultas-claude` habilitado. La copia de la base de datos previa a la migración falló porque titan no tiene el binario `sqlite3`; se hizo después con el módulo de Python y se comprobó que los datos siguen (la `0003` solo añade tablas). Inventario de `~/Sistema` actualizado.
- **Prueba de extremo a extremo:** duda antes de responder (orienta sin dar la solución y cita la documentación de AWS), segunda duda en la misma conversación, duda con el servicio parado («En cola» y resuelta al arrancarlo) y «Mis dudas»; unas 0,02–0,03 USD por duda.

### Repaso ampliado

- Petición: «crea más preguntas de repaso».
- Rama `aif-c01/repaso-ampliado`. Criterio: llevar cada objetivo oficial a un mínimo de 4 preguntas de repaso (muchos tenían 2). El módulo 00 ya tenía 5 o más por objetivo y no cambia.
- 93 preguntas nuevas: R1-059 a R1-084, R2-047 a R2-066, R3-052 a R3-083, R4-040 a R4-050 y R5-036 a R5-039. Total: 355.
- **Integración con `main` (2026-11-21):** el PR #28 quedó en conflicto porque las revisiones con las guías de estudio (#31 a #37) añadieron preguntas de repaso con los mismos ids. Se fusionó `main` en la rama (sin reescribir la historia): se conservan intactas las preguntas de `main` y las 93 del PR se renumeran a continuación de las existentes y se colocan junto a las de su objetivo. Ningún enunciado coincide con los de `main`. Antes de la fusión, `main` incumplía el mínimo de 4 en 44 objetivos.
- **Decisiones:** cada pregunta se apoya en una afirmación de la teoría del módulo y cita una fuente ya usada para ese objetivo; ninguna depende de los marcadores pendientes (preentrenamiento continuado en Bedrock, *task engineering*). Se mezclan los cuatro tipos y se reparten las letras correctas. `repaso.minimo_por_objetivo` pasa de 2 a 4 para que la CI mantenga el mínimo.
- El trabajo se pausó a petición del usuario tras el módulo 03 (2026-11-19) y se retomó el 2026-11-20.
- **Verificación:** validador sin errores ni avisos, cobertura con `--preguntas` y pytest.

### Cobertura de objetivos del simulacro

- Petición: sustituir, en cada objetivo con dos preguntas en el simulacro, una de ellas por una pregunta nueva de un objetivo sin cubrir del mismo dominio, sin cambiar el reparto por dominio (13/16/18/9/9) ni por tipos, y maximizar la cobertura. Rama `aif-c01/simulacro-cobertura`, en el *worktree* `~/Cursos/wt-simulacro-cobertura`. Cierra el pendiente de las entradas de #37 y #45.
- **Punto de partida:** 58 de 69 objetivos cubiertos y 7 objetivos con dos preguntas: 1.2.5 (D1); 2.1.1, 2.1.6, 2.3.1 y 2.3.4 (D2); 3.1.5 (D3) y 5.1.4 (D5). Sin pregunta: 1.1.3, 1.2.2, 1.2.3, 1.3.2, 1.3.4 (D1); 2.1.3, 2.3.3 (D2); 3.2.5, 3.4.5 (D3); 4.1.7, 4.2.2 (D4).
- **Criterio:** por dominio, tantas sustituciones como el mínimo entre duplicados y objetivos sin cubrir (D1: 1, D2: 2, D3: 1, D4 y D5: 0). Se conserva el tipo de la pregunta sustituida. Dentro de cada par se elimina la más débil o la más parecida a otra; en D2, con 4 duplicados y 2 huecos, se sustituye en la misma tarea (2.1 → 2.1.3 y 2.3 → 2.3.3).

  | Eliminada (objetivo) | Motivo | Nueva (objetivo, tipo, dificultad, correcta) |
  |---|---|---|
  | S-018 (1.2.5) | Identificar un servicio (Translate) por su definición, igual de directa que S-022 | S-066 (1.1.3, opción múltiple, alta, c) |
  | S-038 (2.1.1) | Pregunta de definición (*transformer*) con distractores de otro terreno (regresión, árbol de decisión) | S-067 (2.1.3, opción múltiple, media, d) |
  | S-017 (2.3.4) | Cálculo de coste muy parecido a S-021 y con un distractor sin lógica («divide entre tres») | S-068 (2.3.3, opción múltiple, media, d) |
  | S-004 (3.1.5) | Distractores débiles (RAG que reentrena el modelo) frente a S-039, más fina | S-069 (3.2.5, respuesta múltiple, media, b y e) |

- **Elección de objetivos:** en D1 se elige 1.1.3 (tipos de inferencia), un criterio de decisión típico del examen con distractores muy cercanos; en D3, 3.2.5 (Prompt Management), por ser un producto concreto que el simulacro no tocaba, frente a 3.4.5 (métricas de negocio), que queda para los bancos.
- **Ids:** el historial de la consola referencia las preguntas por id (`intento.preguntas`, `intento_respuesta.pregunta_id` con la respuesta elegida y `consulta.pregunta_id`), así que reutilizar un id con otro contenido mezclaría respuestas y dudas antiguas con la pregunta nueva. Se usan ids nuevos (S-066 a S-069); los intentos antiguos muestran las eliminadas como «retirada», que la página de resultado ya contempla.
- **Datos verificados** en la documentación oficial: inferencia asíncrona (cola, hasta una hora, escalado a cero, resultado en S3), exclusiones de *serverless* (sin GPU ni configuración de VPC, en «Feature exclusions» de `serverless-endpoints.html`), máximo de 60 segundos de procesamiento por invocación de `InvokeEndpoint` (referencia de la API de SageMaker AI) y configuración de VPC de los modelos alojados en SageMaker AI; personalización en Bedrock (ajuste fino supervisado con datos etiquetados; coste de entrenamiento y almacenamiento) y ajuste de modelos fundacionales existentes como base de aplicaciones especializadas (página «What are foundation models» de AWS); al personalizar, Bedrock hace una copia aparte del modelo base y entrena esa copia privada, y el contenido del cliente no se usa para mejorar los modelos base ni se comparte con los proveedores (FAQ de Bedrock); los proveedores no tienen acceso a las cuentas de despliegue de Bedrock (`data-protection.html`); variables, variantes, *prompt builder*, borrador y versiones (instantáneas del borrador) de Prompt Management. Ninguna pregunta depende del marcador de preentrenamiento continuado (#11).
- **Revisión independiente** de S-066 a S-069, aplicada: S-066 decía que el *endpoint* en tiempo real «cumple la latencia», cuando cada invocación debe responder en 60 segundos y cada informe tarda minutos (se añade ese motivo a los distractores de tiempo real y *serverless*, y la exclusión de VPC y GPU de *serverless* a la explicación); S-068 casi repetía D2-064 y D2-080 (mismo esquema y el distractor «anonimizan») y se reenfoca en la copia privada que no toca el modelo base compartido; S-067 cambia la referencia a la página de modelos fundacionales de AWS, alinea enunciado y explicación (cláusulas y formato) y quita la pista «no aparecía en los datos de ajuste»; S-069 deja de repetir el enunciado en las opciones correctas («marcadores» y «generador de prompts»). Similitud máxima de las cuatro con los bancos de los módulos: 0,21 (umbral de aviso 0,5).
- **Siguen sin pregunta en el simulacro:** 1.2.2, 1.2.3, 1.3.2, 1.3.4 (D1 solo tenía un objetivo duplicado), 3.4.5 (D3 solo tenía uno) y 4.1.7 y 4.2.2 (D4 no tiene duplicados). Cubrirlos exigiría quitar cobertura a otro objetivo del mismo dominio o cambiar el reparto. Siguen con dos preguntas 2.1.6, 2.3.1 y 5.1.4, porque sus dominios ya no tienen huecos.
- Reparto final: 65 preguntas, 51 de opción múltiple y 14 de respuesta múltiple; dificultad 12 baja, 39 media y 14 alta; letras correctas de opción múltiple a 13, b 13, c 14 y d 11. README del simulacro actualizado (dificultad y cobertura de objetivos).
- **Verificación:** validador sin errores ni avisos nuevos (0 en total), cobertura con `--preguntas`, glosario, pytest y markdownlint.

### Simulacro rotatorio (OpenSpec `simulacro-rotatorio`)

- **Problema:** el simulacro de AIF-C01 eran 65 preguntas fijas que cubrían 58 de los 69 objetivos. Con 13/16/18/9/9 por dominio el máximo posible es 62 (el Dominio 1 tiene 17 objetivos para 13 preguntas, el 3 tiene 19 para 18 y el 4 tiene 11 para 9), y repetir el simulacro medía la memoria.
- **Propuesta** (rama `feat/simulacro-rotatorio`): un banco de 82 preguntas que cubra los 69 objetivos, del que cada intento extrae 65. **Aprobada por el responsable el 2026-11-21** con las recomendaciones: reparto por dominio calculado con restos mayores, respuesta múltiple 2/3/4/2/2, banco de 82, el intento abandonado cuenta para la rotación y la dificultad solo se informa.
- **Respuesta múltiple: 13 por intento.** El banco tiene 51/14, pero `examen.distribucion` es 80/20 y el 20 % de 65 son exactamente 13; 2/3/4/2/2 suma 13, así que se mantiene. Los 51/14 son la composición del banco fijo, no la de un intento.
- **Algoritmo:** primero un voraz por dominio con reintentos; tras la revisión independiente (ver abajo), selección exacta por flujo de coste mínimo. Se descartaron la programación lineal entera con biblioteca (dependencia innecesaria) y el muestreo con rechazo (puede no terminar). Dos intentos seguidos recorren el banco entero.
- **Sin migración:** `Intento.preguntas` ya guardaba los ids en orden. Los intentos antiguos, reanudar, el resultado, el historial y las estadísticas no cambian.
- **Compatibilidad:** un banco del tamaño del examen funciona como antes (todas, ordenadas por id). Por eso el código puede fusionarse antes que el contenido. `minimo_simulacro: 80` y `minimo_simulacro_por_objetivo: 1` se declararán en `curso.yaml` junto con el banco.
- **Pendiente:** redactar `S-070` a `S-086` cuando se fusione el PR #52 (que deja 62/69 objetivos con `S-066` a `S-069`).
- **Verificación:** 608 pruebas de pytest (278 nuevas), validador, cobertura con `--preguntas`, glosario, markdownlint, Mermaid e imagen Docker.
- **Revisión independiente del código** (2 importantes y 3 menores, todo aplicado):
  - Importantes: el voraz `(objetivo usado, en evitar, azar)` repetía objetivos evitables cuando había preguntas no vistas (la preferencia era determinista y los 20 reintentos empezaban igual), y el mínimo inevitable ignoraba las celdas por tipo. Se sustituye por una selección exacta por dominio con un **flujo de coste mínimo** (sin dependencias): primero el máximo de objetivos distintos (emparejamiento entre huecos de cada celda y objetivos), después el mínimo de preguntas del intento anterior y, en los empates, el azar (orden barajado). Pruebas nuevas: los dos contraejemplos, 300 bancos aleatorios con la forma de AIF-C01 frente a un emparejamiento de referencia (con y sin `evitar`) y 300 bancos pequeños frente a fuerza bruta. El voraz fallaba en 117 y 17 de ellos; el flujo, en ninguno.
  - Menores: la cobertura del simulacro da error si falta una fuente de dominio o una pregunta tiene un objetivo inexistente o no lo declara; `quiz.py --simulacro` carga el banco como la consola (módulo exacto, esquema, sin ids repetidos); un doble envío de «Empezar simulacro» reutiliza el intento recién creado (menos de 10 segundos y sin terminar).

### Simulacro rotatorio: contenido del banco (tareas 5.1 a 5.4)

- Petición: redactar las preguntas nuevas del simulacro rotatorio para cubrir los 69 objetivos, con holgura en cada celda dominio × tipo y el mínimo de repeticiones de objetivo por intento. Rama `feat/simulacro-rotatorio` (con `main` y S-066 a S-069 ya integrados), *worktree* `~/Cursos/wt-simulacro-rotatorio`.
- **Punto de partida (5.1):** 65 preguntas, 62/69 objetivos. Por celda (opción múltiple + respuesta múltiple): D1 11+2, D2 14+2, D3 13+5, D4 8+1, D5 5+4. Frente a las cuotas por intento (11+2, 13+3, 14+4, 7+2, 7+2), el banco no permitía formar un intento: faltaban preguntas en D2 de respuesta múltiple, D3 de opción múltiple, D4 de respuesta múltiple y D5 de opción múltiple, y D1 no tenía holgura.
- **Criterio de reparto:** primero una pregunta por cada objetivo sin cubrir, en el tipo que más holgura necesitaba su dominio; después, una pregunta más por celda escasa, en objetivos con decisiones de producto y escenarios que los bancos de los módulos no usan. Se añaden 18 y no 17: con 17 (11 en el D5), la opción múltiple del D5 quedaba sin holgura (7 de 7) y salía entera en todos los intentos.
- **Preguntas nuevas:** S-070 (1.2.2), S-071 (1.2.3), S-072 (1.3.2), S-073 (1.3.4), S-074 (1.2.5), S-075 (2.2.2), S-076 (2.2.4), S-077 (2.1.1), S-078 (3.4.5), S-079 (3.1.1), S-080 (3.4.1), S-081 (3.1.4), S-082 (4.1.7), S-083 (4.2.2), S-084 (4.1.2), S-085 (5.2.3), S-086 (5.1.1) y S-087 (5.2.2). 11 de opción múltiple y 7 de respuesta múltiple; 2 baja, 13 media y 3 alta.
- **Resultado:** 83 preguntas, 18/19/22/12/12 por dominio; por celda D1 14+4, D2 15+4, D3 16+6, D4 9+3, D5 8+4. Dificultad del banco: 14 baja, 52 media y 17 alta. Letra correcta de opción múltiple: a 15, b 16, c 16 y d 15. Objetivos repetidos inevitables por intento: D2 2 y D5 1, el mínimo que permiten 14 objetivos para 16 preguntas y 8 para 9.
- **Inéditas:** similitud (Jaccard del validador) de cada pregunta nueva con los bancos de examen y de repaso de su dominio, como máximo 0,36 (S-083 frente a D4-055, que pregunta solo por Model Cards); umbral de aviso 0,5. Se descartaron por repetir el esquema de una pregunta de los módulos varias ideas iniciales: chat bajo demanda más lotes nocturnos (D2-081), *prompt caching* con el mismo documento (D3-002), pgvector con PostgreSQL (D3-022), Custom Model Import (D2-086), AgentCore Identity con OAuth (D5-004), enmascarado de PII con Guardrails (D4 y D5), niveles Classic y Standard de Guardrails (D3) y la tasa de conversión como única métrica (D2-079).
- **Datos verificados** en la documentación oficial: fase de objetivos de negocio del Machine Learning Lens; agrupamiento y detección de anomalías como problemas no supervisados (SageMaker AI); Bedrock serverless sin infraestructura (FAQ) y JumpStart con despliegue en endpoints; SageMaker Pipelines y Model Registry (versiones y estado de aprobación); transcripción en *streaming* de Transcribe con subtítulos en directo como caso de uso; fragmentación jerárquica de Knowledge Bases (hijos que se sustituyen por padres); modelos y Regiones que admiten ajuste fino en Bedrock; tipos de evaluación de Bedrock (conjunto propio y trabajadores humanos); S3 Vectors (coste, consultas poco frecuentes, menos de un segundo, sin infraestructura); medición de equidad por grupos y pares de entradas del Responsible AI Lens (RAIRC03-BP02); contenido de SageMaker Model Cards y de las AI Service Cards (incluida Amazon Nova 2 Lite); filtros de palabras de Guardrails y su precio gratuito; ámbitos de la Generative AI Security Scoping Matrix (el ejemplo del ámbito 3 es un chatbot con RAG sobre Bedrock); mínimo privilegio y confirmación del usuario frente a la agencia excesiva (GENSEC05-BP01); métricas de Bedrock en CloudWatch (`InvocationLatency`, `InvocationThrottles`) y registro de invocaciones desactivado por defecto. Ninguna depende de #11.
- **Simulación de la extracción** (300 pares de intentos seguidos con `extraer` y `evitar`): todos con las cuotas y las repeticiones inevitables mínimas; dos intentos seguidos comparten 49 o 50 preguntas, porque la rotación va detrás del reparto y de la variedad de objetivos. La propuesta decía que con 82 preguntas «dos intentos seguidos ven el banco completo» y la especificación del README, que el segundo intento trae «sobre todo preguntas que no vio»; con 83 preguntas ninguna de las dos cosas se cumple (se ven 81 de 83 y el segundo intento trae unas 15 nuevas). El README del simulacro lo explica así; queda para la revisión decidir si se corrige la especificación o se amplía el banco.
- `quiz.py --curso aif-c01 --simulacro` con las semillas 1 y 2: 65 preguntas cada una, con las cuotas 11+2, 13+3, 14+4, 7+2 y 7+2.
- **Pendiente:** revisión independiente del contenido (5.5) y cierre (bloque 6).

### Simulacro rotatorio: segunda revisión del código

La revisión confirma que el flujo es correcto (3000 casos frente a fuerza bruta, 2,5 ms por extracción con el banco real). Cambios aplicados:

- Empates: se resuelven al azar **sin garantía de uniformidad** (sesgo medido de hasta unos 9 puntos). Decisión: no implementar el muestreo uniforme; documentado en `design.md` y en la especificación.
- `comprobar_banco` (solo el validador) analiza el banco forzando o excluyendo cada pregunta: las que **no pueden salir nunca** y las que quedan fuera de cuota son AVISO; las que **salen siempre**, línea informativa. Con el banco real: AVISO de S-080 (Dominio 3, respuesta múltiple, objetivo 3.4.1) y 25 preguntas que salen siempre. S-080 lo corregirá el contenido. `extraer` y la consola solo comprueban la factibilidad por recuento.
- Doble envío: un `threading.Lock` por (usuario, curso), porque la consola corre en un solo proceso (uvicorn sin `--workers`, también en el `compose.yaml` del despliegue), y la reutilización exige el mismo modo estudio. Test con dos envíos simultáneos en dos hilos, que falla sin el cerrojo.
- `comprobar_cobertura.py` carga el banco con `cargar_banco`, como la consola y la CLI.
- Pruebas: el mínimo de `evitar` frente a fuerza bruta en 200 bancos con la forma de AIF-C01; el banco real cargado como la consola; análisis «nunca», «siempre» y fuera de cuota; los fixtures exigen exactamente una sustitución en el manifiesto.

### Simulacro rotatorio: correcciones de la revisión del banco

- Revisión independiente de S-070 a S-087: sin errores factuales, pero con preguntas que repetían el planteamiento de las de los módulos (la similitud de Jaccard no lo detectaba), pistas y una pregunta que no salía nunca. Rama `aif-c01/simulacro-banco`, en el *worktree* `~/Cursos/wt-simulacro-banco`, a partir de `feat/simulacro-rotatorio`; solo contenido. Se mantienen los ids, las celdas dominio × tipo (D1 14+4, D2 15+4, D3 16+6, D4 9+3, D5 8+4), los 69/69 objetivos y el reparto de letras (a 15, b 16, c 16, d 15).
- **Reescritas por repetir planteamientos:** S-083 (4.2.2; repetía D4-055 y D4-019) pasa a pedir pruebas con expedientes propios para elegir modelo y un documento versionado del modelo propio: evaluaciones de Amazon Bedrock con un conjunto propio y SageMaker Model Cards. S-082 (4.1.7; repetía D4-042) pasa a la calidad de las etiquetas (decisiones de gestores con criterios distintos) y a la evaluación independiente. S-085 (5.2.3; repetía D5-061 y D5-074) pasa a la cadencia de revisión en varios horizontes del Responsible AI Lens (diaria, semanal y mensual). S-086 (5.1.1; repetía D5-031 y remitía a Bedrock Agents *Classic*) pasa a un agente en AgentCore Runtime cuyo rol de ejecución hay que limitar, frente al filtro de ataques de *prompt*.
- **S-070** no evaluaba 1.2.2: ahora, una regla determinista que funciona frente a un modelo de 40 000 € (coste-beneficio).
- **Pistas cruzadas en el D2:** S-075 compartía con S-059 las etiquetas de las desventajas; sus opciones pasan a describir causas sin nombrarlas. S-076 compartía con S-048 las métricas de negocio y definía la respuesta en el enunciado; se reasigna a 2.2.3 (modalidad de entrada y soporte multilingüe). 2.2.4 queda con S-048.
- **Frecuencias:** S-080 (3.4.1, respuesta múltiple) no salía nunca, porque la opción múltiple del D3 tenía 14 objetivos para 14 huecos y S-040 ya cubre 3.4.1. Pasa a 3.1.3, un objetivo que solo cubre la respuesta múltiple (base de conocimiento sobre datos estructurados en Redshift y otra de documentos). Además, S-079 deja 3.1.1 (cubierto por S-042) y pasa a 3.2.3 (orden del prompt con documentos largos, según la guía de Amazon Nova): así la opción múltiple del D3 cubre 15 objetivos para 14 huecos y ninguna pregunta del D3 sale en todos los intentos. Con 2 000 extracciones (`curso.simulacro.extraer`, sin `evitar`): ninguna pregunta con frecuencia 0 y 13 con frecuencia 100 % (antes, 1 y 25). Las 13 son las únicas de su objetivo en el D2 (S-003, S-010, S-021, S-024, S-033, S-043, S-048, S-067 y S-068) y en el D5 (S-008, S-030, S-044 y S-055); es el mínimo con 19 preguntas para 14 objetivos y 16 huecos en el D2, y 12 para 8 y 9 en el D5, porque cada intento tiene que incluir todos los objetivos.
- **Ajustes menores:** S-081 habla de 300 millones de fragmentos en lugar de 2 000 millones de documentos; S-084, de un término inventado en lugar de una sola palabra; S-072 dice que JumpStart ofrece modelos sobre todo abiertos y pasa a dificultad baja; S-078, dos puntos.
- **Datos verificados** para las reescritas: Model Cards (versiones en cada edición, salvo el estado de aprobación); evaluaciones de Bedrock con conjunto propio; RAIDP02-BP03 (acuerdo entre anotadores, sesgo de anotadores) y RAIER01-BP02 (corroboración independiente); RAIMON02-BP01 (revisiones diarias, semanales y mensuales); rol de ejecución de AgentCore Runtime y recomendación de mínimo privilegio (las credenciales del rol están al alcance de cualquier código de la microVM); bases de conocimiento sobre datos estructurados con Amazon Redshift como motor de consulta; guía de Amazon Nova para contextos largos (documentos al principio, instrucciones al final, marcadores de inicio y fin).
- Se comprobó a mano cada reescrita contra las preguntas de su objetivo en los bancos de los módulos. Quedan parecidos parciales que se aceptan por ser decisiones distintas: S-086 con D5-070 (mínimo privilegio frente a los filtros, en un asistente de Bedrock y en respuesta múltiple) y S-082 con D4-043 (acuerdo entre anotadores, aquí combinado con la evaluación independiente). La cadencia de revisión de S-085 es distinta de la de D5-064 (que pregunta si hay que revisar periódicamente, no a qué plazos).
- Dificultad del banco: 15 baja, 51 media y 17 alta.
- Rotación medida con el banco corregido (300 pares de intentos seguidos con `evitar`): comparten 48 o 49 preguntas (antes, 49 o 50), así que el segundo intento trae unas 16 nuevas; README del simulacro actualizado. Las cifras de `openspec/changes/simulacro-rotatorio/` (design, proposal y spec) siguen diciendo 49 o 50 y unas 15: se dejan para quien mantiene ese cambio.

## 2026-11-22

### Resultado por dominio (OpenSpec `resultado-por-dominio`)

- **Petición:** la página de resultado solo daba el total y la lista; el informe del examen real da el rendimiento por sección, que es lo que dice qué repasar. Aprobado de antemano por el responsable («haz lo que creas que va a mejorar»).
- **Cálculo:** `stats.desglose_intento` recorre `i.preguntas` (no las respuestas), así que las sin responder cuentan como falladas y la tabla cuadra con el total. Filas aparte para las preguntas retiradas y para las de los libros sin dominio oficial; el dominio 0 del repaso sale como «Conocimientos previos».
- **Umbral:** AWS no publica cortes por sección (escala de 100 a 1000 con aprobado en 700 y, por sección, solo «Meets competencies» o «Needs improvement»). En el simulacro se marcan los dominios por debajo del porcentaje global del intento, explicado en la página; no se marca nada en los demás modos ni en las tareas (muestras demasiado pequeñas). Se descartó el 70 % fijo porque parecería oficial.
- **Enlaces:** dominio → teoría del módulo según `cobertura`; tarea → sección del primer objetivo de la tarea en el mapa de cobertura (`Contenido.url_dominio` y `url_tarea`).
- **Prueba real:** simulacro con el contenido de AIF-C01, 12 respuestas (8 bien): 13/16/18/9/9 por dominio, 8/65 en total, 53 sin responder, los cinco dominios y las 14 tareas enlazadas.
- **Verificación:** pytest, validadores, markdownlint, Mermaid e imagen Docker. Cambio archivado en `openspec/changes/archive/2026-11-22-resultado-por-dominio`.
- **Revisión independiente** (nada crítico; las 21 URLs de dominio y tarea dan 200 con anclas existentes). Correcciones menores: los libros con `dominio: 1.0` se normalizan y los de dominio o tarea de otro tipo se descartan con aviso (antes, una fila desaparecía o la página daba 500); la marca compara los porcentajes mostrados (no «69 % frente a 69 %»); el texto usa el rango real de preguntas por dominio y el proveedor del manifiesto; las retiradas no cuentan como «sin responder»; el desglose por tarea suma el total (filas «Sin tarea oficial» y retiradas; una tarea de otro dominio cuenta en la suya, cosa que el validador ya impide fuera de los libros); el total sale de una sola fuente; tablas con `caption`, cabeceras y pie accesibles. Pruebas: enlaces y anclas reales, reparto calculado y casos de redondeo, tipos, dominios cruzados y orden «1.10» frente a «1.2».

### Simulacro: segunda pregunta para los objetivos fijos

- Petición: que ninguna pregunta del simulacro salga en todos los intentos. Rama `aif-c01/simulacro-fijas`, en el *worktree* `~/Cursos/wt-simulacro-fijas`, a partir de `main` con el PR #53; solo contenido.
- **Causa:** en el D2 (14 objetivos, 16 huecos) y el D5 (8 objetivos, 9 huecos) cada intento tiene que incluir todos los objetivos, así que una pregunta que es la única de su objetivo sale siempre. Eran 13: S-003, S-010, S-021, S-024, S-033, S-043, S-048, S-067 y S-068 (D2) y S-008, S-030, S-044 y S-055 (D5).
- **Criterio de tipos:** se simuló el banco con las 13 preguntas nuevas en varias combinaciones de tipo. Con todas de opción múltiple ya no queda ninguna fija; se hace de respuesta múltiple la de 2.3.4 (S-090) para dar al D2 dos preguntas de holgura en esa celda (5 para 3 huecos). Resultado por celda: D2 23+5 (cuotas 13+3) y D5 12+4 (7+2). Ninguna celda pierde factibilidad y las repeticiones inevitables no cambian (D2 2, D5 1).
- **Preguntas nuevas**, cada una sobre un aspecto distinto del que ya trataba la otra pregunta de su objetivo, para que no se den pistas si coinciden en un intento: S-088 (2.1.4, la entrada domina la factura), S-089 (2.1.5, filtrar los resultados de las herramientas), S-090 (2.3.4, coste de la inferencia entre Regiones: sin cargo por enrutar, precio de la Región de origen, perfil global un 10 % más barato), S-091 (2.3.2, playground de Bedrock para un equipo sin desarrolladores), S-092 (2.2.1, capacidad de respuesta ante picos), S-093 (2.1.2, generación de código), S-094 (2.2.4, exactitud como métrica de negocio), S-095 (2.1.3, despliegue de un modelo personalizado), S-096 (2.3.3, el contenido se almacena en la Región de uso), S-097 (5.1.2, sin fragmentación las citas no muestran la página), S-098 (5.1.3, S3 Object Lock en modo de cumplimiento), S-099 (5.2.1, trail de CloudTrail para conservar más de 90 días) y S-100 (5.1.5, citar pasajes numerados en documentos largos, según la guía de Amazon Nova).
- **Inéditas:** comparadas a mano con las preguntas de su objetivo en los bancos de examen y de repaso. Se descartaron por repetir planteamientos: Amazon Inspector para vulnerabilidades (D5-028 y D5-046), personalización de contenido (cercana a S-033), RAG con fidelidad en Bedrock Evaluations (D4-045) y permisos por documento en Knowledge Bases (D3-013). Similitud de Jaccard máxima con los bancos: 0,29 (S-088 frente a R2-009).
- **Datos verificados** en la documentación de AWS: facturación por tokens de entrada y de salida; ingeniería de contexto (Prescriptive Guidance); inferencia entre Regiones (sin coste de enrutamiento, precio según la Región de origen, perfil global con un ahorro aproximado del 10 %, Regiones de destino sin habilitar a mano); playground de Bedrock (FAQ); inferencia de modelos personalizados (despliegue bajo demanda o Provisioned Throughput); almacenamiento en reposo en la Región de uso (FAQ); citas sin número de página cuando no se fragmenta; modo de cumplimiento de S3 Object Lock (ni el usuario raíz puede borrar); historial de eventos de CloudTrail de 90 días y trails; guía de Amazon Nova para contextos largos (citas de pasajes numerados).
- **Medidas** (2 000 extracciones sin `evitar`; 500 pares de intentos seguidos con `evitar`):

  | | Antes (83) | Después (96) |
  |---|---|---|
  | Preguntas al 0 % | 0 | 0 |
  | Preguntas al 100 % | 13 | 0 |
  | Frecuencia mínima y máxima | 33 % (S-025) y 100 % | 45 % (S-056) y 96 % (S-065) |
  | Comunes entre dos intentos seguidos | 48,1 de media | 34,1 de media |
  | Nuevas en el segundo intento | 16,9 | 30,9 |
  | Vistas entre los dos intentos | 81,9 de 83 | 95,9 de 96 |

- Reparto final: 96 preguntas, 74 de opción múltiple y 22 de respuesta múltiple; letras de opción múltiple a 18, b 19, c 19 y d 18; dificultad 18 baja, 59 media y 19 alta. `banco.minimo_simulacro` pasa de 80 a 96 para que el banco no pueda encoger sin que lo note la CI.
- Las cifras de las especificaciones de `openspec/specs/` (simulacro-aif-c01, quiz-engine y simulacro-rotatorio) se actualizaron al banco de 96 en un commit aparte de la misma rama.

### Simulacro: correcciones de la revisión de S-088 a S-100

- Revisión independiente: ninguna respuesta incorrecta, pero datos incompletos, planteamientos repetidos y pistas. Se tuvo en cuenta el modo estudio, que muestra cada explicación al momento y puede dar pistas a otra pregunta del mismo intento.
- **Cambian de planteamiento:**
  - S-091 (2.3.2) repetía R2-062 (playground → accesibilidad): ahora una GPU autoalojada encendida 24 horas para 200 peticiones al día → rentabilidad del pago por uso de Bedrock bajo demanda.
  - S-097 (5.1.2): el número de página solo existe para PDF con OpenSearch Serverless o Aurora, y la estrategia de fragmentación no se puede cambiar en un origen de datos ya conectado. Ahora el escenario lo dice («indexar cada dictamen entero») y la correcta es crear un origen nuevo con fragmentación y volver a ingerir; cambiar la del origen actual pasa a ser el distractor.
  - S-099 (5.2.1) repetía R5-024 y se resolvía con «un trail» como S-045: ahora, validación de integridad de los ficheros de registro de CloudTrail.
  - S-100 (5.1.5) repetía el escenario de S-079 (Nova Premier y documentos financieros): ahora, actas de un consejo, sin citar la guía en el enunciado y con distractores más plausibles (confianza declarada, temperatura cero, ejemplos).
- **Ajustes:** S-089 (la caché de prompts sí aprovecha el historial; correcta más corta; explicación sin afirmar lo que no dice la referencia), S-090 (distractores que ya no se contradicen con la correcta; los perfiles de inferencia no admiten Provisioned Throughput), S-088, S-092, S-093, S-094 y S-096 (opciones equilibradas y distractores mejor apoyados), S-098 («salvo cerrando la cuenta»). Pistas en modo estudio: la explicación de S-033 ya no enumera la capacidad de respuesta (S-092) y la de S-067 ya no anticipa el despliegue (S-095).
- **Teoría y glosario:** el módulo 05 añade el número de página en las citas de Knowledge Bases y por qué no se puede cambiar la fragmentación (5.1.2), S3 Object Lock (5.1.3), las citas de pasajes numerados en el *prompt* (5.1.5) y la validación de integridad de los registros de CloudTrail (5.2.1), con sus referencias; nueva entrada del glosario «S3 Object Lock». README del simulacro: «inéditas» se matiza (algunas tratan el mismo concepto que una pregunta de los bancos con otro planteamiento).
- **Comprobaciones nuevas:** (a) en las 74 preguntas de opción múltiple del banco, la correcta es estrictamente la opción más larga en 13 (18 %): S-009, S-011, S-020, S-028, S-031, S-033, S-047, S-054, S-055, S-059, S-062, S-072 y S-078; ninguna de las nuevas. (b) Comparación a mano de cada pregunta nueva o modificada con las de examen y repaso de su objetivo y de los vecinos:
  - S-088 (2.1.4): D2-016 a D2-020, D2-076, D2-088, R2-009 a R2-011, R2-041, R2-045, R2-051, S-003; vecino 2.3.4 (D2-069 a D2-075, S-021).
  - S-089 (2.1.5): D2-021 a D2-025, D2-077, R2-012, R2-013, R2-052 a R2-054, S-010; vecino 3.2.1 (S-013).
  - S-090 (2.3.4): D2-069 a D2-075, D2-081, D2-085, R2-034 a R2-036, R2-043, R2-066, S-021; vecinos D2-042 (2.2.3) y D5-055 (5.2.2).
  - S-091 (2.3.2): D2-060 a D2-063, R2-030, R2-031, R2-062, R2-063, S-024; vecino 2.3.4 (D2-070, D2-085).
  - S-092 (2.2.1): D2-032 a D2-035, R2-017, R2-018, R2-055, R2-056, S-033.
  - S-093 (2.1.2): D2-007 a D2-010, R2-005, R2-006, R2-047, R2-048, S-043; vecino 1.2.5 (D1-092, Translate).
  - S-094 (2.2.4): D2-047 a D2-051, D2-079, R2-024, R2-025, R2-040, R2-060, R2-061, S-048; vecino 3.4.5 (S-078).
  - S-095 (2.1.3): D2-011 a D2-015, D2-083, R2-007, R2-008, R2-038, R2-049, R2-050, S-067.
  - S-096 (2.3.3): D2-064 a D2-068, D2-080, D2-090, R2-032, R2-033, R2-044, R2-064, R2-065, S-068; vecino D5-059 (5.2.2).
  - S-097 (5.1.2): D5-011 a D5-017, R5-006 a R5-008, R5-036, S-008; vecino 2.1.1 (S-077, D2-004).
  - S-098 (5.1.3): D5-018 a D5-025, R5-009 a R5-011, R5-037, S-030; vecino D5-057 (5.2.2).
  - S-099 (5.2.1): D5-043 a D5-052, D5-072, R5-021 a R5-024, R5-031, R5-034, S-044; vecinos D5-034 y S-045 (5.1.4).
  - S-100 (5.1.5): D5-035 a D5-042, R5-017 a R5-020, S-055; vecinos S-079 (3.2.3) y D4-045 (4.1.7).
- Frecuencias tras las correcciones (2 000 extracciones): ninguna al 0 % ni al 100 %, mínima 45 % (S-056) y máxima 96 % (S-065); dos intentos seguidos comparten 34,1 preguntas de media. Dificultad del banco: 19 baja, 58 media y 19 alta.
- Ajustes finales de la revisión (2026-11-22): S-091 (la accesibilidad, según el módulo 02, es usar modelos de muchos proveedores tras una misma API), S-097 (referencia kb-test-config y retirar el origen de datos anterior), S-099 (versionado e integridad: cubre los ficheros entregados desde la activación y se comprueba con la AWS CLI), S-100 (cooperativa con un modelo Amazon Nova en Bedrock; sin el distractor de temperatura de S-079; la correcta ya no es la más larga); módulo 05 con los detalles de la validación de integridad de CloudTrail (fichero resumen cada hora, activada por defecto en los trails nuevos de la consola) y nueva entrada del glosario para ella; S3 Object Lock requiere el versionado.

### Estado del proyecto al cerrar la sesión del 2026-11-22

Resumen de la sesión del 2026-11-21 y 2026-11-22 (Claude Code lanzado desde otro equipo por SSH) y punto de partida para la siguiente.

- **Integrado y desplegado en titan** (todo con la CI en verde; copia de la base de datos en `backups/` antes de cada despliegue con cambios de código o del simulacro):

  | PR | Qué | Despliegue |
  |---|---|---|
  | #28 | 93 preguntas de repaso nuevas (mínimo 4 por objetivo); conflicto con las revisiones #31–#37 resuelto renumerando ids | `--solo-cursos` |
  | #51 | `CLAUDE.md` con el resumen operativo | — |
  | #52 | Simulacro: 4 preguntas de objetivos sin cubrir (58 → 62 de 69) | `--solo-cursos` |
  | #53 | Simulacro rotatorio (OpenSpec `simulacro-rotatorio`, archivado): banco de 83 con los 69 objetivos, selección exacta por flujo de coste mínimo y rotación entre intentos | imagen nueva |
  | #54 | Resultado por dominio y por tarea (OpenSpec `resultado-por-dominio`, archivado) | imagen nueva |
  | #55 | Segunda pregunta para los 13 objetivos fijos: banco de 96, ninguna pregunta en todos los intentos | `--solo-cursos` |

- **Estado del curso AIF-C01:** repaso con al menos 4 preguntas por objetivo (355); simulacro de 96 preguntas que cubre los 69 objetivos, 65 por intento con el reparto oficial (13/16/18/9/9 por dominio, 52 + 13 por tipo), repeticiones de objetivo solo inevitables (D2 2, D5 1) y unas 31 preguntas nuevas en el segundo intento seguido.
- **Método seguido en cada etapa:** rama propia por cambio, agentes en paralelo en *worktrees* separados, revisión independiente de código y de contenido (contra la documentación de AWS y contra los bancos de los módulos), correcciones, PR, fusión con la CI en verde y despliegue verificado (contenedor sano, sin errores en los registros y `consultas-claude` reiniciado).
- **Lecciones:**
  - La similitud Jaccard no detecta preguntas que repiten el planteamiento de otra con otras palabras: hay que comparar a mano con las del mismo objetivo en los bancos de examen y de repaso.
  - En modo estudio la explicación se ve en el momento: una explicación puede dar pistas a otra pregunta del mismo intento, sobre todo si son del mismo objetivo.
  - Sesgo de longitud comprobado: la correcta es estrictamente la opción más larga en el 18 % de las preguntas de opción múltiple del simulacro (por debajo del 25 % del azar).
  - `~/Sistema` no tiene remoto propio: el remoto `ffapp` es otro repositorio y no se le hace push.
- **Pendiente:**
  - #11 (preentrenamiento continuado en Bedrock) y, por dependencia, #16 (versión `aif-c01-v1.0.0`): aparcadas; se retoman solo a petición del responsable.
  - Ideas propuestas, sin empezar: gráfica de la evolución de los simulacros en Estadísticas, y un aviso del validador cuando dos preguntas del mismo dominio se dan pistas entre sí.

### Importación de la biblioteca de conocimiento y recuperación de estilos (2026-11-28)

- **Qué pasaba:** la migración anterior de «Informática Básica» se hizo en otra copia del repositorio (`~/Cursos/certificaciones`), no en `~/Sistema`, que es la que monta el contenedor; además concatenaba las lecciones de cada tema en un solo README con un título roto. Y el rediseño con Tailwind había sustituido `app.css` por la salida de Tailwind, sin las reglas de diagramas, conceptos, modales, pestañas ni tipografía: la teoría se veía sin listas ni títulos y los flowchart sin colores, también en AIF-C01.
- **Decisión de estructura:** se respeta la unidad didáctica de la biblioteca. Área → dominio, tema → módulo (agrupados por área en el índice con `tema.yaml`), lección → sección. Alternativa descartada: un curso por área (diez cursos en el listado) o temas como secciones de módulos por área (lecciones de 500 a 1 400 líneas en una sola página).
- **Decisión de contenido:** el contenido se importa tal cual con un script reutilizable (`scripts/importar_conocimiento.py`), no se reescribe. Por eso el estilo de diagramas del proyecto (emoji, diez clases, solo flowchart) se exige solo a los cursos con guía oficial (`fuentes/`); los de la biblioteca usan sus propias clases (`componente`, `actor`, `foco`…) y diagramas de secuencia, de clases y de estados, y la consola los pinta y los hace pulsables. Lo único que se transforma: ids y dominio de las preguntas, posición de la respuesta correcta (para no superar el 40 % en una misma letra), enlaces de cajas a otra lección y entradas del glosario repetidas entre temas.
- **Estilos:** en lugar de mezclar las reglas antiguas en el `input.css` de Tailwind se cargan aparte (`contenido.css`) tras `app.css`, con las reglas que podrían pisar DaisyUI acotadas con `:where()`. Así no hace falta recompilar Tailwind.
- **«Preguntar a Claude»:** el filtro de ámbito por palabras de AWS impedía usarlo en otros cursos y rechazaba dudas legítimas; ahora se valida contra la pregunta consultada y el glosario del curso. La caché que se había añadido nunca llegaba a usarse (llamaba a `respuesta()` con un argumento inexistente y no guardaba nada); se arregla y se acota por curso, pregunta y estado para no revelar soluciones.
- **Verificación:** validadores del repositorio, 1 447 pruebas, mermaid (47 + 130 diagramas) y markdownlint en verde; recorrido con Playwright en `cursos.titan` de las 179 secciones y las 24 de AIF-C01 (sin errores de consola, todos los diagramas dibujados), conceptos, cajas, «Ponme a prueba», tests, glosario, menú móvil y modo oscuro.
- **Pendiente:** los 126 ejercicios de tipo «completar» necesitarían un tipo de pregunta nuevo en la consola; el diagrama de jerarquías de IA del módulo 01 de AIF-C01 solapa etiquetas de grupos (ya pasaba con la hoja de estilos original). La copia `~/Cursos/certificaciones` tiene en `origin/main` el commit `55daeb9` con la migración concatenada, que esta rama sustituye.

### Guía de estudio de Informática Básica (2026-11-28)

- **Qué:** página «Guía de estudio» con el árbol de temas para planificar el estudio. Cada caja es un tema y cada flecha va de un requisito al tema que lo necesita. Las cajas tienen color por nivel y abren una ficha con el resumen, los requisitos y el enlace a la primera lección.
- **De dónde salen las relaciones:** del campo `requisitos` de cada `tema.yaml` de la biblioteca. No se inventa ninguna. El importador las traduce a ids de módulo y descarta las que apuntan a temas solo planificados (`mapa.yaml`).
- **Decisión de forma:** un único diagrama de 36 temas cruzaba muchas flechas, así que se dibuja una rama por componente conexa y los temas sin relaciones van aparte, en una lista. La rama grande mide 1 853 px: en vertical crecía a 2 377 px, así que se queda en horizontal con un ancho mínimo legible (1 300 px) y se desplaza dentro de su marco, sin desbordar la página.
- **Fallo encontrado al verificar:** con `hx-boost`, `iniciar()` corre en `DOMContentLoaded` y en `htmx:load`. Las dos tandas de `mermaid.run` se solapaban, y la primera marcaba como listo un diagrama que la segunda aún dibujaba, que se quedaba sin cajas pulsables. Fallaba de forma intermitente en cualquier página con varios diagramas. Ahora cada diagrama se encola una vez y cada tanda prepara solo los suyos.
- **Verificación:** 1 449 pruebas y validadores en verde. En Playwright, sobre `cursos.titan`, todo comprobado tres veces seguidas:
  - 3 ramas con 29 cajas pulsables, 28 flechas y 7 temas independientes, 36 en total.
  - La ficha con sus requisitos y el enlace a la lección.
  - Modo oscuro y móvil sin desbordar.
  - Sin errores de consola.
  - AIF-C01 no muestra la guía.

  El recorrido completo de los dos cursos sigue en verde.

### Temas de tendencias y certificaciones de Azure y Google (2026-11-28)

- **Qué:** a petición del responsable, las herramientas de contexto de código y las tendencias de 2026 son temas de la biblioteca de conocimiento (rama `temas/lote-12` de su repositorio) importados en Informática Básica, y las certificaciones equivalentes a AIF-C01 son cursos propios.
- **Fuentes:** documentación oficial consultada el 2026-11-28. Las guías de los exámenes están transcritas en `fuentes/`. La de Google es el PDF oficial, y la de AI-901, la versión vigente desde el 15 de abril de 2026.
- **Decisiones:** las prácticas y el laboratorio no se han ejecutado, porque el responsable indicó que hacerlo forma parte del aprendizaje; cada uno lo avisa. Los bancos tienen una pregunta de examen por objetivo como mínimo y no hay simulacro: para uno realista haría falta un banco mucho mayor. Los pesos de AI-901 son el punto medio de sus horquillas. Los módulos conservan su número al importar, porque el progreso se guarda por módulo. No se siguió la propuesta previa de OpenSpec: el alcance se acordó en la conversación.
- **Nombres vigentes:** el examen de Google cita Imagen, pero Imagen 4 está cerrado en AI Studio; dall-e-3 está retirado, Image Analysis 4.0 está obsoleto y varias funciones de Azure Language son heredadas. La teoría lo avisa.
- **Pendiente:** revisión independiente, simulacros, más preguntas por objetivo y los marcadores `PENDIENTE DE VERIFICAR` (herramientas por etapa en Google y la ruta de Content Understanding).

### Una sola aplicación para cursos y biblioteca (2026-11-28)

- **Petición:** el responsable quiere que quede una sola aplicación con todo. Se conserva la consola de certificaciones y se portan las dos cosas que solo tenía la biblioteca: los ejercicios «completar» y los autores citados.
- **Ids estables:** los «completar» se numeran al final de cada módulo, así que ninguna pregunta existente cambia de id y los intentos guardados siguen siendo válidos.
- **Enunciado mínimo:** el esquema baja de 20 a 10 caracteres para admitir la única pregunta de repaso que quedaba fuera («¿Qué es CQRS?»).
- **Fotos:** solo se copian las 23 con licencia libre, porque este repositorio es público; los demás autores muestran sus iniciales.
- **No se porta:** el mapa de temas (lo cubre la guía de estudio) ni el examen de tema.

## 2026-11-30

### Acceso con otra cuenta y tema «Virtualización y aislamiento»

- **Consola:** con acceso libre no se podía entrar con otra cuenta. Se añade «Cambiar de usuario» y se conserva el acceso libre. Los formularios no muestran la longitud mínima de contraseña cuando es 1; el valor por defecto no cambia.
- **Informática Básica:** tema nuevo (módulo 41) escrito en la biblioteca `conocimiento` e importado con `scripts/importar_conocimiento.py`. Empieza por «Quién es quién» y termina con una comparativa común, porque el objetivo es no confundir conceptos.
- **Decisión:** las cifras de las prácticas llevan el equipo y lo que incluyen; no son pruebas generales de rendimiento.
- **Pendiente:** revisión independiente del tema; ejecutar Kata y RuntimeClass en un clúster.

### Glosario por módulo (2026-11-30)

- **Problema:** el responsable preguntó si el glosario estaba al día y la comprobación encontró fichas de otros temas en las lecciones. El origen es la unión de 42 glosarios en uno.
- **Decisión:** cada módulo importado conserva el suyo (`modulos/NN-*/glosario.yaml`) y hereda de sus requisitos solo el término principal, sin alias. Alternativa descartada: quitar alias uno a uno, porque son correctos en su tema.
- **Efecto:** los botones de glosario del curso pasan de 4 835 a 3 138; una lección queda sin ninguno. Los diagramas dejan de redirigirse a entradas de otros temas.
- **Pendiente:** en la página «Glosario» del curso, los ids repetidos (por ejemplo, `lsp` y `puerto`) muestran una sola definición.

### Laboratorio de Firecracker (2026-11-30)

**Qué se hizo.** Lección 8 de «Virtualización y aislamiento»: manual de Firecracker 1.18, del anfitrión al jailer, con limpieza y tabla de fallos.

**Decisiones:**

| Decisión | Por qué |
|---|---|
| No instalar ni ejecutar nada, y avisarlo al principio | Lo pidió el responsable; no se dan cifras medidas |
| Lección propia y no otra práctica de la lección 5 | Se ve en el índice y no mezcla lo ejecutado con lo que no |
| Fase 0: VM de QEMU con red de usuario; Docker solo para las fases 1 a 7 | El responsable pidió no tocar el cortafuegos; el jailer exigiría un contenedor casi privilegiado |
| No usar `iptables -P FORWARD ACCEPT`, aunque la guía oficial lo haga | Abre el reenvío de todo el equipo |

**Verificación.** Campos y rutas contrastados con la documentación y la API 1.18; sintaxis de bash y JSON comprobada sin ejecutar. **Pendiente:** ejecutarlo en un equipo de pruebas y revisión independiente.

### Despliegue reproducible (2026-11-30)

- **Motivo:** son servicios personales que se levantan bajo demanda. Una caída no importa; sí poder reproducir todo desde git en una máquina nueva.
- **Hecho:** guía de despliegue, variante para Traefik y script de copias. Propuesta OpenSpec `despliegue-atlas`, pendiente de aprobar y sin implementar.
- **Decisión:** la base y el `.env` no se versionan, porque el repositorio es público. El avance solo se recupera de una copia.
- **Verificación:** clon limpio, arranque y restauración de una copia real sobre base vacía y sobre base dañada; rechazo de copias vacías y dañadas. La variante de Traefik solo se ha comprobado con `docker compose config`.
- **Pendiente:** publicarla en atlas.

## 2026-12-01

### Consola en atlas, despliegue continuo y copias diarias

- **Hecho:** fusionados #62, #63, `conocimiento` #22 y `atlas` #27 sin revisión independiente, por decisión del responsable. Consola instalada en atlas (`curso.atlas.monghit.com`, detrás de Google y sin acceso libre) y avance restaurado de titan. El responsable entró con `monghit`; después se paró la consola de titan, tras comprobar que las dos bases solo diferían en el último acceso.
- **Migración:** el avance de `admin` pasó a `monghit`, que es administrador: 251 lecturas (2 estaban en los dos usuarios), 18 intentos, 4 matrículas y 1 duda.
- **Decisión:** copias una vez al día en atlas, no cada hora; titan trae las que falten cuando está encendido y nunca borra. Lo pidió el responsable: un día de pérdida es aceptable en un servicio personal.
- **Decisión:** la imagen publicada se usa con `compose.imagen.yaml` sobre la instalación de la guía, en vez de un compose aparte para atlas.
- **Decisión:** en el reintento de la comprobación de enlaces solo bloquea un enlace roto (4xx); un 503 o un corte de red queda como aviso. Los fallos de webs ajenas paraban la CI casi a diario, y el primer despliegue se bloqueó por un corte de conexión con otra web.
- **Verificación:** pruebas de los scripts con `docker`, `ssh` y `scp` falsos (vuelta atrás, restauración tras migrar, copia vacía, retención, servidor apagado); imagen publicada construida sin `libros.yaml`, bases ni `.env`; `actionlint` y `shellcheck` sin avisos.
- **Puesta en marcha (2026-12-02):** entorno `atlas` de GitHub limitado a `main`, clave restringida, copia diaria en cron y temporizador en titan. El paquete de GHCR hereda la visibilidad pública del repositorio, así que atlas descarga sin credenciales. El primer despliegue desde la CI falló como se esperaba, porque `.env` aún no tenía `IMAGEN`; se puso a mano y el reintento desplegó. Cambio `despliegue-atlas` archivado.

## 2026-12-02

### «Preguntar a Claude» en atlas y filtro de inyecciones

- **Motivo:** la consola está en atlas y el trabajador seguía en titan, apagado casi siempre. El responsable pidió pasarlo a atlas con los libros y un filtro contra inyecciones.
- **Hecho:** el trabajador corre en un contenedor con la imagen publicada, sin puertos ni acceso a Docker, por una red interna. La credencial es un token de `claude setup-token`, solo en el `.env` de atlas. Los libros se copian al servidor y se montan en solo lectura; no entran en git ni en la imagen.
- **Decisión:** Claude Code va dentro de la imagen publicada como binario nativo (no hace falta Node.js). Una sola imagen permite desplegar y volver atrás consola y trabajador juntos, sin tocar el script de despliegue ni la clave restringida.
- **Filtro:** antes solo se revisaba el primer mensaje. Ahora se revisan todos, con el texto normalizado, y la duda va delimitada en el prompt como datos. Se quitaron patrones que bloqueaban dudas reales de los cursos («¿qué es el system prompt?», «¿el ALB actúa como proxy?», contraseñas o variables de entorno). Se descartó un segundo modelo que revise cada duda, porque gasta cuota en cada pregunta.
- **Pendiente:** probar con una duda real cuando el responsable deje el token en atlas.
- **Puesta en marcha:** el responsable dejó el token en atlas (la primera vez se copió el código de autorización del navegador en lugar del token, y Anthropic respondió 401). Al arrancar, el trabajador quedó «unhealthy» porque heredaba la comprobación de salud de la consola; con él así, el siguiente despliegue habría fallado en `--wait` y se habría deshecho. Se desactiva para el trabajador.
- **Prueba real:** dos mensajes en una pregunta de AIF-C01, respondidos en 9,8 s y 3,5 s (0,045 USD en total). Una duda ajena a la pregunta (la raíz de 2) se responde reconduciendo al tema, como está previsto. Cambio `consultas-en-atlas` archivado.

### Revisión y borrado de dudas

- **Motivo:** el responsable detectó dudas sin sentido («son basura») y pidió poder revisarlas y borrarlas como administrador.
- **Hecho:** página «Dudas» en la administración con todas las conversaciones, filtros, detalle de solo lectura y borrado con confirmación (un `<details>`, porque la CSP no admite `confirm()` en línea).
- **Decisión:** se borra la conversación entera, no mensajes sueltos: Claude seguiría recordándolos en su sesión. No hay papelera; queda la copia diaria.
- **Decisión:** borrar en la base no basta, porque el trabajador guarda las respuestas en una caché y podría reutilizar una borrada con otra duda parecida. La consola anota cada borrado (`consulta_olvido`) y el trabajador, en cada ciclo, quita esas respuestas de su caché y borra la sesión de Claude; las entradas antiguas de la caché, sin id de conversación, se reconocen por curso, pregunta y texto. Los ids de la caché ya no se calculan con `len + 1`, que los repetiría tras olvidar.
- **Verificación:** pruebas de la página, los filtros, los permisos, el borrado (también con una duda en curso), la redirección solo dentro de la página, la API de olvidos y el olvido en el trabajador; 1531 pruebas en verde.

### Curso «Programación orientada a objetos»: nivel 1 (Iniciación)

- **Motivo:** el responsable pidió un curso de orientación a objetos «con varios niveles: iniciación, básico, medio y experto», con ejemplos en Java y Python y como curso nuevo. Aprobó la propuesta (`openspec/changes/curso-orientacion-a-objetos`) y pidió hacer los cuatro niveles seguidos.
- **Hecho:** manifiesto, reglas del curso, temario del nivel 1 en `fuentes/dominio-1.md` (declarado como temario propio, no guía oficial), 3 módulos con 15 lecciones, 3 prácticas, bancos y glosario.
- **Decisión:** versiones fijas Java 25 LTS (`eclipse-temurin:25.0.5.1_2-jdk`) y Python 3.15 (`python:3.15.2-slim`), comprobadas descargando las imágenes; JEP 512 consta como entregado en Java 25 en openjdk.org.
- **Decisión:** las prácticas viven en `practicas/<módulo>/` con `salida.txt`; `ejecutar.sh` las ejecuta en los dos lenguajes y compara, e `incrustar.py` copia código y salida en la lección para que no se desincronicen. Las marcas son definiciones de enlace `[//]: #`, porque la consola no muestra HTML y un comentario `<!-- -->` se vería como texto.
- **Decisión:** pestañas de código solo con CSS (radios y etiquetas), porque la CSP no admite JavaScript en línea. Comprobado con una captura en una consola local: Java por defecto y Python al pulsar.
- **Hallazgo:** el validador de diagramas no reconocía bloques con cabecera de varias palabras (```` ```java pestaña ````) y habría desalineado los diagramas siguientes; corregido con su prueba.
- **Verificación:** sesiones reales de `pdb` y `jdb` y mensajes reales de `NullPointerException` (con y sin `javac -g`) y `AttributeError`, copiados en las lecciones; validador sin avisos, 7/7 diagramas, markdownlint y 1535 pruebas en verde.
- **Siguiente:** nivel 2 (Básico).

### Curso «Programación orientada a objetos»: nivel 2 (Básico)

- **Hecho:** temario del nivel 2 (`fuentes/dominio-2.md`, 17 objetivos), 6 módulos con 21 lecciones, 6 prácticas, bancos (63 de repaso y 34 de escenario, todos los objetivos cubiertos) y 24 términos de glosario.
- **Decisión:** las prácticas admiten `salida-java.txt` y `salida-python.txt` cuando la diferencia es parte de la lección (`Object` frente a `object`, `true` frente a `True`).
- **Decisión:** UML no está en la documentación de Java ni de Python; se añade `omg.org` a las fuentes oficiales del curso. El diagrama de clases va en texto con notación UML, porque el estilo del proyecto solo admite `flowchart` en Mermaid.
- **Verificación:** antes de escribirlo se ejecutó lo que afirman las lecciones: la sobrecarga de Java se resuelve con el tipo declarado (`f(o)` con `Object o = "hola"` llama a `f(Object)`), los mensajes reales de clase abstracta (`is abstract; cannot be instantiated`, `TypeError: Can't instantiate abstract class…`) y de `@Override` sin método que sobrescribir, `__hash__ = None` al definir `__eq__`, el *name mangling*, `isinstance` con un `Protocol` `@runtime_checkable`, y la igualdad y el texto de `record` y `dataclass`.
- **Hallazgo:** en el glosario, definiciones con «: » rompían el YAML (se entrecomillan) y el generador de `glosario.md` convertía `__eq__` en negrita (se escapan los guiones bajos; regenera también el de «Informática Básica»).
- **Siguiente:** nivel 3 (Medio).

### Curso «Programación orientada a objetos»: nivel 3 (Medio)

- **Hecho:** temario del nivel 3 (`fuentes/dominio-3.md`, 21 objetivos), 7 módulos con 28 lecciones, 7 prácticas, bancos (70 de repaso y 42 de escenario, todos los objetivos cubiertos) y 25 términos de glosario.
- **Decisión:** ejemplo propio de herencia frágil (una agenda que pasa los nombres a minúsculas heredando de `HashMap`/`dict`), en lugar del clásico de los libros. Comprobado: `putAll` y `update` no pasan por el método sobrescrito, y `collections.UserDict` sí.
- **Decisión:** las pruebas de Java usan JUnit 6.1.3 (última estable en Maven Central; necesita Java 17). `ejecutar.sh` lo descarga una vez en `practicas/.cache/` y comprueba su SHA-256 contra la suma publicada; las prácticas pueden traer `java.sh` o `python.sh` con su propia orden. De la salida de JUnit y `unittest` se quita la línea del tiempo, que cambia en cada ejecución.
- **Decisión:** los enlaces a «Informática Básica» usan la ruta de la consola (`/c/informatica-basica/modulo/...`), porque la consola no reescribe enlaces relativos entre cursos. Fuente oficial nueva: `junit.org`.
- **Verificación:** errores reales de compilación (excepción comprobada sin tratar, `List<int>`, `new T()`), orden de cierre de `try-with-resources`, `raise … from`, vista frente a copia (`unmodifiableList` frente a `List.copyOf`), `FrozenInstanceError`, PEP 695 y 696 en Python 3.15, `mypy` 2.4.1 sobre la práctica de genéricos, y los fragmentos de constructor, adaptador y reloj inyectado.
- **Siguiente:** nivel 4 (Experto).

### Curso «Programación orientada a objetos»: nivel 4 (Experto) y cierre

- **Hecho:** temario del nivel 4 (`fuentes/dominio-4.md`, 20 objetivos), 8 módulos con 28 lecciones, 8 prácticas, bancos (81 de repaso y 40 de escenario, todos los objetivos cubiertos) y 29 términos de glosario. Con esto el curso tiene los cuatro niveles aprobados: 24 módulos, 99 lecciones, 24 prácticas en Java y Python (48 ejecuciones correctas), 252 preguntas de repaso, 136 de escenario y 95 términos.
- **Verificación:** antes de escribir se ejecutó lo que afirman las lecciones: violación de Liskov con el cuadrado mutable; invarianza de `List<Perro>` y `ArrayStoreException` en arrays; mensajes de `mypy` sobre `list` invariante y `Sequence` covariante; exhaustividad de `switch` sellado (Java) y de `match` (mypy); conflicto de métodos `default`; MRO imposible (`TypeError`); `InaccessibleObjectException` al abrir internos del JDK; metaclase y decorador de clase; captura de variables efectivamente finales y captura tardía en lambdas de Python; liberación inmediata en CPython y ciclos con `gc.collect()`.
- **Decisión:** las prácticas de ciclo de vida solo muestran comportamientos deterministas (limpieza explícita con `Cleaner`; en Python, recolector de ciclos desactivado y llamado a mano), porque el momento en que actúa el recolector de Java no está garantizado. La reflexión ordena los campos, porque `getDeclaredFields` no garantiza el orden.
- **Decisión:** en el glosario, «Cierre léxico» en lugar de «Cierre» y sin el alias «anotación» para las de Java, para no enlazar por error el cierre de recursos ni las anotaciones de tipo de Python.
- **Revisión:** todas las comprobaciones han sido automáticas y por ejecución (validador, cobertura por objetivo, Mermaid, markdownlint, 48 ejecuciones de prácticas, 1535 pruebas y generación de las 92 páginas en la consola). **No ha habido revisión independiente por otra persona**; queda pendiente.
- **Cierre:** cambio `curso-orientacion-a-objetos` archivado.

## 2026-12-03

### Curso «Programación con objetos para niños»: nivel 1 (Empezamos)

- **Motivo:** el responsable pidió para el nivel básico de orientación a objetos «vocabulario y simbología más simplificada, como para un niño de 10 años». Decidió hacerlo con los niveles 1 y 2 y como versión infantil aparte, sin tocar el curso de adultos, y aprobó la propuesta (`openspec/changes/curso-objetos-para-ninos`).
- **Hecho:** manifiesto, reglas del curso (`AGENTS.md`: lenguaje, leyenda de símbolos, código), temario del nivel 1 (`fuentes/dominio-1.md`, 14 objetivos), 4 módulos con 18 lecciones, 4 prácticas, bancos (52 de repaso y 23 de historias, todos los objetivos cubiertos) y 31 términos de glosario.
- **Decisión:** se añade un módulo de primeros pasos (mostrar mensajes, variables, `if`, `for`, `while`, funciones), porque no se puede suponer que un niño de 10 años ya programe.
- **Decisión:** el Java usa los ficheros compactos de Java 25 (`void main()` e `IO.println`), comprobados en `eclipse-temurin:25.0.5.1_2-jdk`. El primer programa queda en tres líneas.
- **Decisión:** este curso cambia el registro formal del repositorio por uno cercano (tú, frases cortas, palabra sencilla antes que la técnica) y lo declara en su `AGENTS.md`. Sus diagramas usan solo la leyenda de símbolos y flechas con palabras; la notación UML se reserva para el nivel 2.
- **Hallazgo:** las páginas de dev.java se han movido (`/learn/classes-objects/...` pasa a `/learn/language/oop/classes-objects/...`, entre otras). Las rutas antiguas responden 200 pero solo redirigen con JavaScript. Este curso usa las nuevas; **el de adultos sigue con las antiguas**: funcionan en el navegador, pero conviene actualizarlas.
- **Verificación:** cada ejemplo completo de las lecciones (22 pares Java/Python) se ejecutó en los contenedores y su salida coincide con la mostrada, igual que los mensajes de error copiados; 4 prácticas (8 ejecuciones), validador, cobertura, 11/11 diagramas, markdownlint, glosario y pytest en verde; enlaces y anclas comprobados.
- **Pendiente:** probar el curso con un niño o una niña de verdad y anotar aquí lo que salga.
- **Siguiente:** nivel 2 (Básico).

### Curso «Programación con objetos para niños»: nivel 2 (Básico) y cierre

- **Hecho:** temario del nivel 2 (`fuentes/dominio-2.md`, 17 objetivos), 6 módulos con 23 lecciones, 6 prácticas, bancos (69 de repaso y 30 de historias, todos los objetivos con al menos 4 preguntas) y 31 términos de glosario. Con esto el curso tiene los dos niveles aprobados: 10 módulos, 41 lecciones, 10 prácticas (20 ejecuciones correctas), 121 preguntas de repaso, 53 de historias y 62 términos.
- **Hallazgo:** en un fichero compacto de Java 25, `private` no impide el acceso desde `main`, porque todas las clases quedan dentro de la misma clase implícita (comprobado: `hucha.monedas = 1000` compila). Con el molde en su propio fichero (`Hucha.java`) y `java Main.java`, Java sí da `monedas has private access in Hucha`. La lección de encapsulación y la práctica de la hucha usan dos ficheros, y la regla queda en el `AGENTS.md` del curso.
- **Decisión:** la igualdad se enseña con `record` y `@dataclass`, que comparan por los datos, sin el contrato del hash. La sobrecarga se queda en una lección, comparada con la sobrescritura y con los valores por defecto de Python.
- **Decisión:** UML solo aparece en la lección «Dibujar moldes», como texto (el estilo del proyecto solo admite `flowchart` en Mermaid) y con una tabla que lo compara con los símbolos del curso. Fuente oficial nueva: `omg.org`.
- **Verificación:** cada ejemplo completo de las lecciones (24 pares Java/Python) y cada mensaje de error copiado se ejecutó en los contenedores; validador, cobertura, Mermaid (270/270 en el repositorio), markdownlint, glosario, 1535 pruebas, 43 páginas generadas en la consola y 62 enlaces con sus anclas comprobados. Ninguna frase de las lecciones pasa de 20 palabras.
- **Pendiente:** probar el curso con un niño o una niña de verdad. Actualizar en el curso de adultos las rutas antiguas de dev.java.
- **Cierre:** cambio `curso-objetos-para-ninos` archivado.

## 2026-12-04

### Datos sin verificar: verificados o para el alumno

- **Petición:** el responsable pidió revisar lo que se pudiera y dejar anotado en el curso lo que no se pudiera validar, «para que el que haga el curso se encargue de investigar». Esta es la primera etapa de ese encargo; las siguientes corrigen los enlaces y completan los cursos de Azure y Google.
- **Hecho:** los seis marcadores `PENDIENTE DE VERIFICAR` se han revisado contra la documentación oficial (consultada el 2026-12-04). Dos se verifican y el texto lo dice con su fuente: la ruta de Content Understanding, con su sondeo, y las variables de Claude Context. Los otros cuatro no pueden afirmarse y pasan a un recuadro «🔎 Investiga tú».
- **Decisión:** el recuadro no afirma el dato dudoso: dice qué dicen las fuentes y dónde buscar. Así se cumple la condición de la v1.0.0 de AIF-C01 (ningún marcador abierto) sin inventar nada. La regla se añade a `AGENTS.md`.
- **Bedrock (#11):** la guía de métodos solo enumera *supervised fine-tuning*, *reinforcement fine-tuning* y destilación, la de modelos ajustables no lista ninguno para el preentrenamiento continuado, y solo la FAQ (Titan) y el enum de la API lo mencionan. El curso enseña el concepto, que es lo que pide el examen.
- **Google:** ni la guía del examen ni el cuaderno de estudio asocian herramientas a la ingesta y la preparación (el cuaderno las junta en una etapa). La tabla se queda con las que asocia la introducción a Agent Platform: Cloud Storage como origen y los conjuntos de datos gestionados.
- **Atención:** los cambios en `informatica-basica` se han hecho aquí; si se vuelve a importar el tema 36 desde la biblioteca, hay que llevarlos también allí.
- **Pendiente:** cerrar la #11 y publicar `aif-c01-v1.0.0` (#16) cuando se integre esta rama.

### «Microsoft Azure AI Fundamentals (AI-901)»: revisión y curso completo

- **Petición:** «completa los cursos incompletos» (2026-12-04). AI-901 tenía 2 módulos con una pregunta por objetivo y sin simulacro.
- **Revisión:** cada afirmación se ha contrastado con Microsoft Learn el 2026-12-04. Correcciones: Extract y la confianza solo existen en analizadores de documentos; GPT-Image-2 y 2.5 son los modelos de imagen disponibles de forma general (la serie GPT-Image-1 es de acceso limitado); la retirada de AI-900 (30-06-2026) se confirma; la duración del examen (45 minutos) es la de los *Fundamentals*. Lo que las fuentes contradicen (límite de `recognize_once_async`: 30 segundos en el inicio rápido, 15 en la guía) queda como «Investiga tú» y como paso del laboratorio.
- **Teoría:** cada objetivo con definición, tabla de decisión, ejemplo de negocio y trampa, y ejemplos numéricos (umbral de los guardarraíles, coste de Batch, confianza). Se quitaron dos afirmaciones que no se pudieron respaldar (transparencia y responsabilidad como «base» de los principios, y qué principio apoya cada control).
- **Bancos:** se rehacen enteros (117 de examen y 116 de repaso), porque las explicaciones eran de una línea y los distractores no eran plausibles. Se generan con un script de apoyo que reparte las posiciones de la correcta.
- **Simulacro:** Microsoft no publica el número de preguntas ni los tipos. Decisión: 50 preguntas (punto medio de 40–60), 45 minutos y los cuatro tipos de la consola (ordenación ≈ «construir una lista», emparejamiento ≈ «arrastrar y soltar»). Banco rotatorio de 85 preguntas inéditas que cubre los 29 objetivos.
- **Pendiente:** ejecutar el laboratorio (no se ejecuta al redactar, por decisión del responsable).

### «Google Cloud Generative AI Leader»: revisión y curso completo

- **Petición:** «completa los cursos incompletos» (2026-12-04). El curso tenía 4 módulos con 61 preguntas de examen, 36 de repaso y sin simulacro.
- **Revisión:** la teoría se contrastó con la guía del examen, la guía de estudio, la página de la certificación y la documentación de Google Cloud el 2026-12-04. Los productos se nombran como hoy (Gemini Enterprise Agent Platform, antes Vertex AI; Agent Search, antes Vertex AI Search), con el nombre antiguo al lado porque la guía del examen aún lo usa. La guía repite los objetivos 1.1.7–1.1.9 como 1.2.1–1.2.3: se tratan una vez y el banco cubre los seis identificadores.
- **Investiga tú:** AI Hypercomputer, Gemini Advanced, la API de Gemini Notebook, el valor por defecto de los filtros de seguridad (dos páginas oficiales se contradicen) y la relación entre Security Command Center y Model Armor.
- **Bancos:** se rehacen enteros (244 de examen y 244 de repaso, 4 de cada por objetivo) con el mismo script de apoyo que AI-901. `workspace.google.com` se añade a las fuentes oficiales para citar la política de datos de Gemini en Workspace.
- **Simulacro:** la página oficial dice 90 minutos y entre 50 y 60 preguntas de opción múltiple. Decisión: 55 preguntas y solo opción múltiple (`examen.tipos`). Banco rotatorio de 89 preguntas inéditas que cubre los 61 objetivos; cuotas por intento D1 17, D2 19, D3 11 y D4 8.
- **Pendiente:** el curso no tiene laboratorio (resuelto en la entrada siguiente).

### Enlaces de dev.java en «Programación orientada a objetos»

- **Motivo:** pendiente anotado el 2026-12-03; el responsable pidió corregir los enlaces.
- **Hecho:** cada ruta antigua se ha resuelto con la redirección que publica la propia página (`meta refresh`) y cada destino se ha comprobado (200, sin otra redirección). 266 enlaces en 78 ficheros; ningún otro curso usaba las rutas antiguas.
- **Hallazgo:** `/learn/oop/` lleva a `/learn/language/oop/classes/`, y genéricos y lambdas están ahora en `/learn/language/fp/`.

### Revisión independiente de los cursos de orientación a objetos

- **Petición:** «revisa lo que puedas revisar» (2026-12-04); la revisión independiente de los dos cursos de objetos estaba pendiente desde su cierre.
- **Hecho:** se fusiona aquí la rama `fix/enlaces-dev-java`, que toca los mismos ficheros. Comprobaciones: 168 URL externas (todas responden; las de Python movidas se actualizan), enlaces relativos y rutas de la consola `/c/...` (todas apuntan a secciones que existen), 68 ejecuciones de prácticas, código incrustado, 41 programas Java completos de las lecciones en Java 25, compilación de los bloques de Python en Python 3.15 y los mensajes de error citados en la prosa.
- **Hallazgo:** docs.python.org ha movido las páginas de funciones, constantes, excepciones y tipos integrados a `/3/builtins/`. Las rutas antiguas redirigen en el servidor, así que no estaban rotas, pero se actualizan.
- **Hallazgo:** los bloques de salida van marcados como `python` o `java` para que salgan en pestañas por lenguaje; no es un error, aunque un resaltador los colorea como código.
- **Sin cambios:** las afirmaciones de versión (records en Java 16, sealed en 17, patrones en 21, JEP 458 en 22, PEP 695 en 3.12, PEP 696 en 3.13) y la explicación de la inmutabilidad superficial son correctas.
- **Pendiente:** probar el curso infantil con un niño o una niña de verdad.

### Laboratorio de «Google Cloud Generative AI Leader»

- **Petición:** «conviene un laboratorio pero solo la documentacion para hacerlo, depende del estudiante replicar los pasos y validarla» (2026-12-04).
- **Hecho:** `03-mejorar-resultados/laboratorio.md`, con cuatro partes (*prompting* en AI Studio, limitaciones y parámetros, código en un contenedor y fundamentación con Google Search), limpieza y preguntas de reflexión. No se ha ejecutado y lo dice al principio.
- **Hallazgos (documentación del 2026-12-04):** la API de Gemini pasa a la API de interacciones (`client.interactions.create`); Gemini 4 y 3.6 o posteriores ignoran temperatura, top-p y top-k, así que se añade el aviso al módulo 03 y al glosario; la fundamentación con Google Search no está en el nivel gratuito para la mayoría de modelos, y sus 5 000 búsquedas al mes son del nivel de pago; desde el 28-05-2026 las claves nuevas son *auth keys*.
- **Decisión:** el laboratorio va en el módulo 03, porque la mayor parte practica sus tareas. Solo usa datos inventados, por la política de datos del nivel gratuito. La parte de Google Search queda opcional y advierte del coste.

### Curso «AWS Certified Cloud Practitioner (CLF-C02)»: propuesta y etapa 1

- **Petición:** «proponme nuevos cursos» y, tras la lista, «comienza por donde veas y sigue el formato de lo tenemos montado» (2026-12-04). El responsable aprobó la propuesta `openspec/changes/curso-clf-c02`.
- **Por qué CLF-C02:** es la base de nube que precede a AIF-C01, su guía está vigente (versión 1.3, 29-10-2026) y no hay sustituto anunciado.
- **Decisión:** los objetivos `N.M.K` son las habilidades (*Skills in*) de cada tarea; los conocimientos (*Knowledge of*) se transcriben como contexto. Salen 88 objetivos. Un módulo por dominio, porque la cobertura exige que cada módulo cubra su fichero de fuentes entero.
- **Hecho:** fuentes literales, `curso.yaml`, `AGENTS.md` del curso y módulo 01 completo (48 + 48 preguntas, 43 términos).
- **Hallazgos (documentación del 2026-12-04):** Migration Hub (desde el 7-11-2025) y Application Discovery Service no admiten clientes nuevos y remiten a AWS Transform; Application Migration Service pasó a llamarse AWS Transform MGN en junio de 2026; el número de Regiones difiere entre la página de infraestructura global (39) y la lista de Regiones (34), así que queda como «Investiga tú»; el *whitepaper* «How AWS Pricing Works» está marcado como de referencia histórica.
- **Siguiente:** etapa 2, módulo 02 (Security and Compliance) con su laboratorio documentado.

### CLF-C02, etapa 2: módulo 02 «Seguridad y cumplimiento»

- **Hecho:** teoría de los 21 objetivos con las cuatro piezas (definición, criterio, ejemplo, trampa), servicios, trampas, 84 + 84 preguntas, 91 términos en el glosario y laboratorio documentado (presupuesto *Zero spend*, MFA del usuario raíz, grupos y políticas con privilegio mínimo, CloudTrail, informe de credenciales, Artifact y Trusted Advisor).
- **Decisión del laboratorio:** usa usuarios de IAM y no la instancia de organización de IAM Identity Center. La documentación de Identity Center avisa de que, en una cuenta del plan gratuito, crear una organización pasa la cuenta al plan de pago y los créditos caducan en el momento. El laboratorio lo explica y dice qué se haría en una empresa real.
- **Hallazgos (documentación del 2026-12-04):** AWS Audit Manager no admite cuentas nuevas desde el 30-04-2026 (remite a los paquetes de conformidad de AWS Config); la evaluación de postura de Security Hub se llama ahora AWS Security Hub CSPM; AWS exige MFA para el usuario raíz de todos los tipos de cuenta; AWS Knowledge Center redirige a AWS re:Post; la lista de tareas exclusivas del usuario raíz ya no incluye cambiar el plan de soporte.
- **Para el módulo 04:** AWS retira los planes de soporte Developer, Business y Enterprise On-Ramp el 1 de enero de 2027 (aviso en la documentación de Trusted Advisor).
- **Siguiente:** etapa 3, módulo 03 (Cloud Technology and Services), con laboratorio documentado.

### CLF-C02, etapa 3: módulo 03 «Tecnología y servicios de la nube»

- **Hecho:** teoría de los 37 objetivos con las cuatro piezas, una tabla de otras opciones de cómputo (Elastic Beanstalk, Lightsail y Batch), servicios (unos 67), trampas, 148 + 148 preguntas, 168 términos en el glosario y laboratorio documentado (VPC por defecto, servidor web en EC2 con *user data*, grupo de seguridad con estado, *bucket* con clases y regla de ciclo de vida, equivalente en CloudShell y limpieza).
- **Decisión del banco:** el reparto por tipos del banco de examen queda en 112 de opción múltiple, 16 de respuesta múltiple, 17 de emparejamiento y 3 de ordenación (76 % de opción múltiple frente al 75 % del manifiesto); se convirtieron 15 preguntas de opción múltiple en emparejamientos y respuestas múltiples que comparan servicios vecinos.
- **Decisión del laboratorio:** se queda en la capa gratuita vigente (6 meses o hasta agotar los créditos) y avisa de que AWS cobra todas las IPv4 públicas, también las de instancias en marcha. No entra por SSH: el servidor se instala con *user data*.
- **Hallazgos (documentación del 2026-12-04):** AppStream 2.0 se llama Amazon WorkSpaces Applications; la guía cita «Amazon Quick» y la documentación habla de AWS Quick; el centro de contacto es Amazon Connect Customer; Amazon Q Business no admite clientes nuevos (remite a AWS Quick) y los complementos de Amazon Q Developer para IDE dejan de tener soporte el 30-04-2027; Cloud9, FSx File Gateway y las bóvedas de Glacier están cerrados a clientes nuevos; los grupos de seguridad solo admiten reglas de permiso y las ACL de red también de denegación.
- **Pendiente:** enlazar desde el módulo 03 la sección de soporte del módulo 04 cuando exista.
- **Siguiente:** etapa 4, módulo 04 (Billing, Pricing and Support), con laboratorio documentado de Budgets, Cost Explorer y Pricing Calculator.

### CLF-C02, etapa 4: módulo 04 «Facturación, precios y soporte»

- **Hecho:** teoría de los 18 objetivos con las cuatro piezas y ejemplos numéricos (factor de normalización de las reservas, tráfico entre zonas, duración mínima de Standard-IA, tramos de S3 con facturación consolidada), servicios, trampas, 74 + 72 preguntas, 198 términos y laboratorio documentado (presupuesto mensual, Cost Explorer, Pricing Calculator, etiqueta de asignación de costes, Support Center, Trusted Advisor y Health Dashboard). Enlaces desde los módulos 02 y 03 a la sección de soporte.
- **Decisión del glosario:** re:Post (con el Knowledge Center), Professional Services y la AWS Partner Network pasan de alias de «Opciones de asistencia» a entradas propias, porque el dominio 4 las trata por separado.
- **Decisión del laboratorio:** no crea una organización (el plan gratuito pasaría a ser de pago) y no usa la API de Cost Explorer ni los informes de Budgets, que son lo único que cobran esas herramientas.
- **Hallazgos (documentación del 2026-12-04):** AWS recomienda Savings Plans frente a instancias reservadas; Business Support+ cuesta desde 29 USD al mes y da más de 500 comprobaciones de Trusted Advisor; la AWS Health API requiere Business Support+, Enterprise Support o Unified Operations, pero los eventos llegan gratis a EventBridge; los volúmenes EBS *adaptive* (gp3a, io2a) cobran los datos guardados y no el volumen aprovisionado; los presupuestos de coste de IA (Bedrock, Kiro, Quick) se actualizan en minutos; AWS Support no atiende informes de abuso.
- **Sin verificar (recuadros «Investiga tú»):** los descuentos por volumen para socios que cita la guía, cómo se asigna un arquitecto de soluciones y los precios de salida por Región.
- **Siguiente:** etapa 5, simulacro rotatorio (65 preguntas en 90 minutos, MC y MR), bloques de `curso.yaml`, revisión independiente de los cuatro módulos y archivo del cambio.

### CLF-C02, etapa 5: simulacro, revisión y cierre

- **Hecho:** banco del simulacro de 126 preguntas (D1 29, D2 32, D3 44, D4 21), todas de opción múltiple o respuesta múltiple, los dos tipos que enumera la guía. Cada intento: 65 preguntas (16, 19, 22 y 8 por dominio; 52 + 13 por tipo). Cubre los 88 objetivos; solo el dominio 1 repite objetivos por intento (12 objetivos para 16 preguntas). Ninguna pregunta sale en todos los intentos.
- **Formato del examen (guía y página de la certificación, 2026-12-04):** 65 preguntas (50 puntúan y 15 no), 90 minutos, escala de 100 a 1 000 con aprobado en 700, modelo compensatorio y 100 USD.
- **Revisión independiente:** se contrastaron con la teoría verificada y con las fuentes los datos de las preguntas nuevas (MFA obligatoria del usuario raíz, zonas a menos de 100 km y al menos tres por Región, transferencia gratuita entre EC2 y S3 en la misma Región, TAM y Security Incident Response solo en Enterprise Support, Amazon Connect Customer, WorkSpaces Applications, *procurement insights*). Se reescribieron 11 preguntas que el validador marcaba: 5 muy parecidas a las de los módulos, 5 con términos absolutos en los distractores y 1 con un enunciado demasiado corto; quedan 3 avisos de parecido en el umbral (0,55–0,56) con escenario distinto. Ninguna columna «Cuándo NO usarlo» queda sin alternativa y no hay marcadores `PENDIENTE DE VERIFICAR`; quedan 7 recuadros «Investiga tú».
- **Decisión:** las preguntas de dificultad baja son pocas en los bancos de examen (entre el 2 % y el 7 %) y no hay ninguna en el simulacro, porque las preguntas directas están en los bancos de repaso y el examen plantea escenarios. Se deja así.
- **OpenSpec:** cambio archivado en `openspec/changes/archive/2026-12-04-curso-clf-c02` y especificación en `openspec/specs/curso-clf-c02`.
- **Pendiente:** revisión del responsable, push y PR de la rama `clf-c02/fuentes`; la etiqueta `clf-c02-v1.0.0` cuando se fusione y pase la CI.

### Fusión de las #78 y #79, despliegue y estado actualizado

- **Petición:** «fusiona todo» y, después, «actualiza toda la info que esté desactualizada» (2026-12-04).
- **Hecho:** fusionadas la #78 (AI-901, Generative AI Leader y revisión de objetos) y la #79 (CLF-C02). La CI de `main` falló con 167 pruebas por la telemetría integrada de FastAPI 0.165, que se activa si el entorno configura un proveedor de OpenTelemetry. En local, con las mismas versiones, no fallaba. La #80 la desactiva en `create_app`; con ella, `main` pasó la CI, publicó la imagen y desplegó en atlas. Cerrada la #11.
- **Estado actualizado:** README raíz y de AIF-C01 (445 preguntas de examen, simulacro de 103, glosario de 299 términos, #11 cerrada) y fila de «Programación orientada a objetos» (revisión hecha).
- **Pendiente de decisión:** la etiqueta `aif-c01-v1.0.0` ya existe desde el 2026-11-26 en un commit anterior al cierre de la #11, y la #16 sigue abierta: hay que decidir si se mueve la etiqueta o se publica una 1.0.1. También falta la etiqueta `clf-c02-v1.0.0`.

### Versiones de AIF-C01 y CLF-C02

- **Petición:** «Cerrar versiones» (2026-12-04), elegida entre las opciones para seguir.
- **Decisión:** la etiqueta `aif-c01-v1.0.0` (67bac21, 26-11-2026) es anterior al cierre de la #11 y ya está publicada. No se mueve: se publica `aif-c01-v1.0.1`, que cumple los requisitos de `promt.md` (CI en verde y sin marcadores), y se cierra la #16. Se publica también `clf-c02-v1.0.0`.

### Consola: propuestas de mejora y repaso espaciado

- **Petición:** «vamos con las mejoras en la consola, que propones?». El responsable eligió las cuatro propuestas (repaso espaciado, marcar para revisar en el simulacro, preparación por objetivo y búsqueda en el curso) y las aprobó con «tira para alante e implementa» (2026-12-04).
- **OpenSpec:** cuatro cambios (`repaso-espaciado`, `marcar-para-revisar`, `preparacion-por-objetivo`, `busqueda-en-curso`), implementados en ramas encadenadas.
- **Repaso espaciado, hecho:** modo `espaciado` («Para hoy»), aviso en la portada del curso, cálculo de cajas en `stats.calendario` y columna `respondida` (migración 0005).
- **Decisiones:** se usa Leitner y no SM-2, porque la consola no pide una nota de dificultad. El calendario se recalcula sobre el historial, sin tabla nueva. El mismo día solo cuenta la primera respuesta. Las preguntas nunca respondidas no entran: se estudian con los modos de siempre.
- **Marcar para revisar, hecho:** botón de marca en cada pregunta del simulacro (`POST /tests/<id>/marcar`), pantalla de revisión con rejilla y filtros (`GET /tests/<id>/revision`), cambio de respuesta hasta entregar y marcas en el resultado; columna `intento.marcadas` (migración 0006).
- **Decisiones:** la confirmación de entregar es la propia pantalla de revisión, y no un bloqueo en el servidor: `finalizar` sigue aceptando la entrega directa, como hasta ahora. Solo el simulacro sin modo estudio deja cambiar la respuesta, porque en los demás modos la solución ya se ha visto y cambiarla falsearía las estadísticas y el repaso espaciado. La marca va en un botón aparte, que no depende de responder.
- **Preparación por objetivo, hecho:** `stats.por_objetivo`, `stats.prioridades` y el modo `objetivo`. Las descripciones se leen de la segunda columna del mapa de cobertura (`curso.cobertura.descripciones`), que está en español, y no de `fuentes/`, que está en inglés en los cursos de AWS. Esto cambia lo que decía el diseño.
- **Búsqueda en el curso, hecho:** `app/busqueda.py` (índice de apartados por encabezado, con la misma ancla que pone la consola), ruta `/c/<curso>/buscar` y campo en el menú lateral. Se corrige en `docs/consola.md` el tamaño del banco del simulacro de AIF-C01 (103 preguntas).
- **Decisiones:** cada palabra coincide al principio de una palabra del texto, y no en cualquier parte. La primera versión encontraba «programa» al buscar «ram» y «usuario» al buscar «RI». Las palabras vacías no deciden la coincidencia. Los laboratorios y las lecciones de los temarios propios también se indexan.
- **Prueba en navegador** (Chrome sin interfaz, consola local con CLF-C02 y un historial de prueba): «Para hoy», «Qué estudiar ahora», la búsqueda, la marca y la revisión del simulacro, el tema oscuro y el ancho de móvil, sin errores en la consola del navegador.
- **Incidencia:** al comprobar el cronómetro, un `git stash` mal encadenado aplicó los cambios sin confirmar sobre `main` y, al limpiarlo, se borraron los tres ficheros nuevos de la búsqueda, que no estaban en el stash. Se volvieron a escribir desde la sesión y se repitieron las pruebas. `main` no llegó a tener ningún commit.
- **Pendiente:** revisión del responsable y fusión.

### Consola: revisión del código servido

- **Qué se hizo:** revisión de `app/`, la imagen y el despliegue a petición del responsable, con cada fallo reproducido en una prueba antes de corregirlo. Rama `fix/revision-consola`.
- **Corregido:** sesiones que seguían valiendo tras cambiar o restablecer la contraseña (columna `usuario.sesion_version`, migración 0007), redirección a `//otro-dominio` al caducar un formulario, duración falsa de un simulacro entregado tarde, JSON de FastAPI ante un formulario no válido, errores 500 por envíos simultáneos, día del repaso espaciado en UTC y claves vacías en el limitador de acceso.
- **Hallazgo durante la corrección:** deshacer una migración que reconstruye una tabla con `batch_alter_table` borraba en cascada sus filas dependientes, porque la consola activa las claves ajenas de SQLite. Pasaba ya con la 0006 (respuestas de los intentos). Las bajadas de la 0006 y la 0007 usan ahora `ALTER TABLE … DROP COLUMN`, sin reconstruir la tabla. El despliegue de atlas no deshace migraciones (restaura la copia), así que no llegó a afectar a datos reales.
- **Decisiones:** cerrar sesión no invalida las demás sesiones (sería cerrar en todos los dispositivos); `tzdata` entra en las dependencias para que la imagen tenga la zona `Europe/Madrid`.
- **Pendiente:** comprobar en atlas que `FORWARDED_ALLOW_IPS` tiene la subred de la red `proxy`, para que el límite de intentos use la IP real del cliente.

### 2026-12-05 · Consola: entrar con el correo del proxy

- **Qué se pidió:** en atlas el responsable entra con Google en oauth2-proxy y la consola le volvía a pedir usuario y contraseña: «¿puedes configurarlo?».
- **Qué se hizo:** cambio de OpenSpec `acceso-con-cabecera`, rama `feat/acceso-google`. La consola lee el correo de la cabecera que configura `ACCESO_CABECERA_EMAIL` (Traefik pasa `X-Auth-Request-Email` desde `auth-admins`), lo compara con el correo nuevo del usuario (migración 0008) y abre la sesión. «Salir» la suspende en ese navegador.
- **Decisiones:** desactivado por defecto, porque sin proxy delante cualquiera podría inventarse la cabecera. Solo entran usuarios a los que el administrador ha asignado el correo, sin crear cuentas automáticamente. Una sesión con contraseña tiene prioridad sobre la cabecera. Quien entra con el correo no tiene que cambiar la contraseña inicial.
- **Riesgo aceptado:** un contenedor de la red `proxy` que llame directamente a la consola podría inventarse la cabecera; en atlas todos son del responsable.
- **Para estudiantes:** el *middleware* `auth-admins` solo deja pasar la lista de correos de administradores. Para dar acceso a otros, hay que añadir sus correos a esa lista o crear un *middleware* propio.
- **Configurado en atlas** (PR #85): `ACCESO_CABECERA_EMAIL=X-Auth-Request-Email` en `.env` (copia previa en `.env.antes-acceso-correo`) y el correo del responsable en su usuario. La copia del repositorio en atlas estaba en la #73 y se actualizó con `git pull --ff-only`, porque su `compose.yaml` no pasaba la variable. Comprobado: con el correo se entra; sin él o con uno desconocido, a la página de acceso.

### 2026-12-05 · Informática Básica: lote 13 de la biblioteca

- **Qué se pidió:** «en informatica basica se te ocurre mas contenido interesante? clean arquitectura? clean code?». El responsable eligió los cuatro temas propuestos y pidió hacerlos en paralelo.
- **Qué se hizo:** los temas se escribieron en la biblioteca (`conocimiento`, rama `temas/lote-13`, PR monghithub/conocimiento#23), con un agente por tema, y se importaron aquí. Módulos nuevos: 42 Programación funcional, 43 Clean Architecture y 44 Infraestructura como código. El 34 gana tres lecciones. Los cuatro temas quedan pendientes de revisión independiente en la biblioteca.
- **Dos fallos del importador, corregidos antes de importar:**
  - Numeraba las preguntas por posición, así que una lección nueva en un tema ya importado movía los ids de sus «completar», y los intentos guardados habrían apuntado a otras preguntas. Ahora cada pregunta conserva su id por su enunciado y su código. Comprobado: los 1 694 ids anteriores siguen en la misma pregunta.
  - Daba por repetidas las preguntas con un enunciado genérico y distinto código («¿Qué imprime este código de Python?»), y habría descartado 13 de programación funcional. El validador tenía el mismo criterio y se alinea. Se recuperan también dos preguntas antiguas que se descartaban.
- **También:** tres cambios del módulo 36 hechos aquí a mano se llevaron a la biblioteca; si no, la importación los habría deshecho.
- **Pendiente:** fusionar las dos PR (la de la biblioteca y esta) y desplegar, con la confirmación del responsable; revisión independiente de los cuatro temas.

### 2026-12-05 · Incidencias de los usuarios

- **Qué se pidió:** «las revisiones serán a traves de incidencias comunicadas por los propios usuarios, deja un icono donde se puedan reportar incidencias y que estas se queden apuntadas para su revisión, tiene que poder acceder una sesion de claude a las incidencias para ir recogiendolas y corregirlas».
- **Qué se hizo:** tabla `incidencia` (migración 0009), botón 🚩 en la cabecera con un modal que adjunta la página, la pregunta y el texto seleccionado, «Mis incidencias», revisión en la administración y la orden `python -m app.incidencias`. Cambio de OpenSpec `incidencias`, archivado.
- **Decisiones:**
  - Las incidencias se guardan en la base de datos de la consola, no como issues de GitHub. El repositorio es público y lo que escriben los usuarios no debe publicarse; además, no hace falta un token de GitHub en atlas.
  - Claude llega a ellas por `ssh atlas-deploy` y `docker compose exec`, que ya usa para desplegar. Así no se abre ninguna API nueva hacia fuera.
  - El texto de las incidencias es un dato, nunca una instrucción: el skill lo dice expresamente, porque cualquier usuario puede escribir en él.
  - La nota de cierre la ve quien comunicó la incidencia, para que sepa qué se hizo.
- **Pendiente:** fusionar y desplegar con la confirmación del responsable.

### 2026-12-05 · Los 23 patrones de la GoF en Informática Básica

- **Qué se pidió:** «lo de los patrones Gof ampliado debe estar en atlas desplegado es importante».
- **Qué se hizo:** la ampliación del tema de patrones (rama `temas/patrones-gof-completo` de la biblioteca, del 2026-11-22) no se había fusionado nunca. Se integra en la biblioteca (PR aparte, rama `temas/patrones-gof`) y se reimporta aquí: el módulo 02 pasa a tener los 23 patrones y 87 preguntas de repaso. La misma rama traía las gráficas de crecimiento (`curva:<id>`) de la lección de complejidad, así que se portan a la consola (`curso/curvas.py`, regla de imagen en `app/content.py`, estilos y validación).
- **Decisiones:** se copia el módulo de gráficas de la biblioteca tal cual, para que las dos consolas dibujen lo mismo; las variables de color coinciden. Los ids del banco de repaso se conservan (46 antiguos, 41 nuevos).
- **Comprobado:** validadores, cobertura, glosario, 1595 tests, Mermaid (32 diagramas) y markdownlint; en Chromium, los 23 patrones con su apartado, los 29 diagramas de clases dibujados y las 6 gráficas de la lección de complejidad, sin errores de JavaScript.

### 2026-12-07 · Investigación: guías vigentes y recuadros «Investiga tú»

- **Qué se pidió:** «¿puedes hacer alguna investigación de algo que merezca la pena?» y, tras ver el resultado, «si son cambios verificados y coherentes hazlos».
- **Qué se investigó:** si las guías oficiales habían cambiado desde su transcripción y cuáles de los 21 recuadros «Investiga tú» se pueden resolver ya. Las cuatro guías siguen igual: AIF-C01 1.2 y CLF-C02 1.3 son las últimas de sus páginas de revisiones, los objetivos de AI-901 coinciden literalmente y el PDF de Generative AI Leader tiene los mismos pesos y objetivos. De los recuadros, 15 son ejercicios a propósito o cifras que cambian con cada versión y se dejan.
- **Qué se hizo:** rama `google-genai-leader/investigacion-2026-12`. Se resuelven cinco recuadros y se acota uno (detalle en `CHANGELOG.md`). Model Armor entra en el módulo 04 con su fila, su trampa y su entrada en el glosario, y la pregunta D2-032 se sustituye.
- **Decisiones:**
  - De las TPU 8t y 8i se dice solo lo que dice el anuncio: que «estarán disponibles pronto».
  - No se afirma qué plan sustituye a Gemini Advanced, porque la página de planes no lo dice.
  - En la duración de `recognize_once_async` se da la cifra en la que coinciden la referencia del SDK y el inicio rápido, y se menciona la discrepancia de la guía práctica.
- **Pendiente:** revisión del responsable, push y PR.

### 2026-12-08 · El repo de trabajo de titan cambia de carpeta

- **Qué se pidió:** «muévelo todo a aplicaciones/atlas/certificaciones incluyendo su inicializacion de claude.md y demas, su objetivo es mantener y verificar el curso. Cada vez que quiera levantar el agente será desde ese repo».
- **Qué se hizo:** el clon de titan pasa de `~/Sistema` a `~/Sistema/aplicaciones/atlas/certificaciones`. La unidad `copias-curso.service` y la guía de despliegue apuntan a la ruta nueva.
- **Decisión:** las rutas antiguas del journal y de los cambios archivados de OpenSpec no se tocan, porque cuentan lo que pasó en su momento.
- **Segunda parte, el mismo día:** «las copias de seguridad me gustaria tenerlas en esta carpeta tambien [...] esto es el entorno de desarrollo y atlas es producción». Las copias, los libros de consulta y los scripts del servidor pasan a `privado/` dentro del clon, que se ignora en git y en Docker porque el repo es público. `traer-copias.sh` guarda por defecto en `privado/copias/atlas`, y la unidad de systemd lo indica también de forma explícita: así no cambia de carpeta si la rama sacada aún no tiene este cambio.

### 2026-12-08 · La biblioteca `conocimiento` se integra en el curso

- **Qué se pidió:** «corrige todo lo que tengas que corregir y migrar para tener un unico punto que entiendo que sera curso en el repo certificaciones y absorva todo lo que hacia el otro y archivalo, no quiero tener las cosas por dupicado». El responsable aclaró que había tres repositorios: este (cursos para personas), la biblioteca `conocimiento` (informática en formato curso, también para personas) y `documentos` (la base para el LLM). Se unen los dos primeros; `documentos` no se toca.
- **Qué se hizo:**
  - Última importación desde la biblioteca, con tres temas del lote 11 que llevaban sin fusionar desde el 22-11: React con TypeScript (45), Ingeniería de datos (46) y Machine learning (47). Los ids de las preguntas anteriores no cambian. `tema.yaml` conserva ahora `estado`, `fuentes` y `etiquetas`.
  - Las comprobaciones que solo hacía la biblioteca pasan al validador del curso: estilo editorial de los diagramas (`curso/diagramas_editorial.py`, copiado de la biblioteca y adaptado a `módulo/lección`), requisitos sin ciclos, referencias dentro de las `fuentes` del tema, objetivos de la lección, autores y temas planificados.
  - Reglas de escritura en `cursos/informatica-basica/AGENTS.md`, hoja de ruta en `PLAN.md` y temas planificados en `planificados.yaml`.
  - Se retiran el importador y el «origen en la biblioteca» de las incidencias: todo se corrige aquí.
  - El cambio de OpenSpec `ejecucion-codigo`, sin empezar, se trae con las rutas de este repositorio. Las tres funciones de la consola de la biblioteca que la de aquí no tiene (mapa de temas, examen del tema con aprobado y marca «en revisión») quedan propuestas en `informatica-basica-consola`, sin implementar.
- **Decisiones:**
  - El tema **Terraform** del lote 11 se descarta: repetía «Infraestructura como código» (lote 13), que es posterior y más completo. Sigue en la rama `temas/lote-11` del repositorio archivado.
  - Los 12 temas sin revisión independiente se siguen publicando, marcados con 🔍 en `PLAN.md` y `estado: en-revision`, como hasta ahora.
  - Las funciones de la consola se proponen y no se implementan: las reglas piden revisión humana de la propuesta antes de tocar la consola.

### 2026-12-27 · Curso «Contraseñas seguras con Bitwarden»

- **Qué se pidió:** convertir una guía de uso de la extensión de Bitwarden en un curso más de la consola, «con apartados como si fuera un curso mas».
- **Qué se hizo:** curso `contrasenas-seguras`, con temario propio en `fuentes/`, 6 módulos, 16 lecciones, 40 preguntas de repaso, 18 casos y glosario. No cambia la consola ni los demás cursos. Propuesta en `openspec/changes/curso-contrasenas-seguras`.
- **Decisiones:**
  - Registro cercano y sin tecnicismos: el lector es cualquier persona que usa webs con contraseña.
  - Los datos se contrastaron el 2026-12-27 con la ayuda oficial de Bitwarden, y los nombres de los botones, con la traducción al español de la extensión.
  - No se escriben direcciones de servidores reales, correos ni contraseñas, porque el repositorio es público.
  - Las longitudes y los tiempos recomendados por el curso se presentan como recomendación propia.
- **Pendiente:** revisión del responsable e independiente, push y PR.

### 2027-01-02 · Curso «Agentes de IA en producción»

- **Qué se pidió:** propuestas de cursos de interés para el mercado tecnológico. De las presentadas, el responsable eligió esta y encargó implementarla completa sin más consultas: extensión larga, modelo simulado y Ollama local, subagentes para redactar y revisar, y fusión con publicación. Por eso no hubo revisión humana de la propuesta ni del contenido antes de publicar.
- **Qué se hizo:** curso `agentes-en-produccion`, con temario propio en `fuentes/`, 5 bloques, 20 módulos, 81 lecciones, 20 prácticas, 220 preguntas de repaso, 162 casos y un glosario de 90 términos. No cambia la consola ni los demás cursos. Propuesta en `openspec/changes/archive/2027-01-02-curso-agentes-en-produccion`; issue #95.
- **Decisiones:**
  - Pesan más Evaluación y Operación, que no cubre ningún otro curso. Los fundamentos se enlazan con Informática Básica (módulos 32, 35, 36, 37 y 40).
  - Las prácticas usan solo la biblioteca estándar de Python y un laboratorio común. El modelo simulado hace comprobable la salida; las seis variantes con Ollama muestran los fallos de un modelo real, sin retocarlos.
  - Los precios son ficticios, para que no caduquen.
  - La tienda del laboratorio no comprueba permisos a propósito: esos controles se construyen en el bloque de Control, y el código lo avisa.
- **Revisión:** la hicieron cinco agentes de IA que no habían escrito el contenido, uno por bloque. Resolvieron las 382 preguntas y contrastaron las fuentes. Entre lo corregido: una demostración del módulo 22 que dependía de dónde se insertaba un caso, varios controles que se podían esquivar en los módulos 43, 44 y 51, y una aprobación que no incluía el importe. Solo los bloques 1 y 2 se resolvieron sin ver antes las soluciones.
- **Límites conocidos:** las convenciones de OpenTelemetry para IA generativa siguen en desarrollo y serán lo primero en caducar; el flujo de GitHub Actions del módulo 25 no se ha ejecutado; varias preguntas citan una fuente general porque la respuesta es una conclusión del curso.
- **Pendiente:** revisión humana del contenido.
