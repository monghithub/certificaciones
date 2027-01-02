# Certificaciones

Repositorio con **todos los cursos de preparación de certificaciones** que se vayan estudiando, de cualquier proveedor (AWS, Microsoft, Google Cloud, Kubernetes, etc.), en español de España. Incluye una consola web común para estudiarlos, hacer cuestionarios y simulacros y seguir el progreso de cada estudiante.

Cada curso es autocontenido en `cursos/<curso>/`, con su manifiesto, sus fuentes oficiales y, si las necesita, sus propias reglas. Las herramientas de calidad, las reglas comunes ([AGENTS.md](AGENTS.md)) y la consola son compartidas.

## Cursos

| Proveedor | Curso | Estado | Contenido |
|---|---|---|---|
| AWS | [AWS Certified AI Practitioner (AIF-C01)](cursos/aif-c01/README.md) | Contenido completo: módulos 00 a 05 (445 preguntas de examen y 355 de repaso), simulacro rotatorio (intentos de 65 sobre un banco de 103), laboratorios, chuleta y glosario de 299 términos; sin marcadores pendientes. Versión `aif-c01-v1.0.1` | [cursos/aif-c01/](cursos/aif-c01/) |
| AWS | [AWS Certified Cloud Practitioner (CLF-C02)](cursos/clf-c02/) | Contenido completo: 4 módulos revisados (354 preguntas de examen y 352 de repaso), simulacro rotatorio (intentos de 65 sobre un banco de 126), laboratorios de los módulos 02 a 04 y glosario de 198 términos. Versión `clf-c02-v1.0.0` | [cursos/clf-c02/](cursos/clf-c02/) |
| Microsoft | [Azure AI Fundamentals (AI-901)](cursos/azure-ai-901/) | Completo: 2 módulos revisados (117 preguntas de examen y 116 de repaso), simulacro rotatorio (intentos de 50 sobre un banco de 85), laboratorio y glosario de 39 términos | [cursos/azure-ai-901/](cursos/azure-ai-901/) |
| Google Cloud | [Generative AI Leader](cursos/google-genai-leader/) | Completo: 4 módulos revisados (244 preguntas de examen y 244 de repaso), simulacro rotatorio (intentos de 55 sobre un banco de 89), laboratorio y glosario de 77 términos | [cursos/google-genai-leader/](cursos/google-genai-leader/) |
| Temario propio | [Informática Básica](cursos/informatica-basica/) | 48 temas (246 lecciones y 2 100 preguntas de repaso), 12 de ellos pendientes de revisión independiente. Antes en la biblioteca `conocimiento`, archivada; hoja de ruta en [PLAN.md](cursos/informatica-basica/PLAN.md) | [cursos/informatica-basica/](cursos/informatica-basica/) |
| Temario propio | [Programación orientada a objetos](cursos/orientacion-a-objetos/) | Cuatro niveles (Iniciación, Básico, Medio y Experto), 24 módulos, 99 lecciones, 24 prácticas en Java y Python y 388 preguntas; revisión independiente hecha | [cursos/orientacion-a-objetos/](cursos/orientacion-a-objetos/) |
| Temario propio | [Programación con objetos para niños](cursos/objetos-para-ninos/) | Versión infantil (unos 10 años) de la iniciación y el nivel básico: dos niveles (Empezamos y Básico), 10 módulos, 41 lecciones, 10 prácticas en Java y Python y 174 preguntas; sin probar con niños | [cursos/objetos-para-ninos/](cursos/objetos-para-ninos/) |
| Temario propio | [Contraseñas seguras con Bitwarden](cursos/contrasenas-seguras/) | Curso práctico para cualquier usuario: tres bloques (Empezar, Uso diario, y Seguridad y mantenimiento), 6 módulos, 16 lecciones y 58 preguntas; pendiente de revisión independiente | [cursos/contrasenas-seguras/](cursos/contrasenas-seguras/) |
| Temario propio | [Agentes de IA en producción](cursos/agentes-en-produccion/) | Cinco bloques (Diseño, Evaluación, Operación, Control y Proyecto final), 20 módulos, 81 lecciones, 20 prácticas en Python y 382 preguntas; redactado y revisado por agentes de IA, pendiente de revisión humana | [cursos/agentes-en-produccion/](cursos/agentes-en-produccion/) |

## Estructura

```text
cursos/<curso>/
├── curso.yaml        Manifiesto: título, proveedor, fuentes oficiales, dominios y pesos, simulacro y mínimos del banco
├── fuentes/          Guía oficial del examen transcrita
├── modulos/NN-*/     README.md, servicios.md, trampas.md, preguntas.yaml, laboratorio.md
├── glosario.yaml     Glosario del curso
├── AGENTS.md         Reglas propias del curso (opcional)
├── promt.md          Especificación del curso (opcional)
└── README.md         Presentación y plan de estudio del curso
schemas/              JSON Schema de preguntas y de manifiestos de curso
scripts/              Validador de preguntas y quiz de terminal
app/, curso/          Consola web y lógica de corrección compartida
docs/consola.md       Puesta en marcha, usuarios, matrículas y copias de seguridad
docs/journal.md       Diario de trabajo: qué se hizo, qué se decidió y por qué
openspec/             Propuestas, diseños y specs de cada etapa (OpenSpec)
```

## Añadir un curso

1. Propón el curso como un cambio de OpenSpec (`/opsx:propose`); el procedimiento completo está en [AGENTS.md](AGENTS.md#añadir-un-curso-nuevo).
2. Crea `cursos/<slug>/curso.yaml` (el `slug` debe coincidir con la carpeta; consulta [schemas/curso.schema.json](schemas/curso.schema.json) y el manifiesto de [AIF-C01](cursos/aif-c01/curso.yaml)). Declara `proveedor` y `fuentes_oficiales`: los hosts de la documentación oficial que podrán citar las preguntas.
3. Transcribe la guía oficial del examen en `fuentes/` y añade `modulos/NN-nombre/` con su `README.md` y, si procede, `preguntas.yaml`.
4. Valida con `python scripts/validar_preguntas.py --curso <slug>` y `python scripts/comprobar_cobertura.py --curso <slug> --preguntas`.
5. En la consola, pulsa «Recargar contenido» y matricula a los usuarios en el curso desde la administración.

## Consola web

Índice de cada curso, lectura de módulos, tests, simulacro cronometrado y estadísticas. El administrador da de alta a los usuarios (`admin` o `estudiante`) y los matricula en los cursos que correspondan; cada estudiante solo ve los suyos. Detalles en [docs/consola.md](docs/consola.md).

```bash
cp .env.example .env   # define SECRET_KEY
docker compose up -d --build
```

Para instalarla en otra máquina, publicarla en un servidor o mover los datos, sigue [docs/despliegue.md](docs/despliegue.md).

## Herramientas

```bash
pip install -r requirements-app.txt
python scripts/validar_preguntas.py     # valida todos los cursos
python scripts/quiz.py --curso aif-c01  # cuestionario interactivo
python -m pytest                        # tests
```

## Reglas de contenido

Reglas comunes para colaboradores y agentes en [AGENTS.md](AGENTS.md); las propias de cada curso, en `cursos/<curso>/AGENTS.md`. En todos los cursos, lo no verificable contra una fuente oficial se marca con `> ⚠️ PENDIENTE DE VERIFICAR:` y no se afirma, y las preguntas son de elaboración propia.

## Licencia

Código bajo MIT y contenido bajo CC BY 4.0. Consulta [LICENSE](LICENSE).
