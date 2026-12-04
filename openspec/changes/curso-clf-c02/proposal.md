## Why

El responsable pidió proponer cursos nuevos y, ante la lista, dijo «comienza por donde veas y sigue el formato de lo tenemos montado» (2026-12-04). Se empieza por **AWS Certified Cloud Practitioner (CLF-C02)**: es la base de nube de AWS que precede a AIF-C01, reutiliza el formato y las herramientas del repositorio y su guía oficial está vigente (versión 1.3, 29-10-2026; sin sustituto anunciado a 2026-12-04).

## What Changes

- **Curso nuevo `clf-c02`** con la guía oficial transcrita literalmente en `fuentes/` (4 dominios, 30 tareas, 88 objetivos, servicios dentro y fuera de alcance).
- **Cuatro módulos, uno por dominio**, con la plantilla del repositorio: objetivos, mapa de cobertura, teoría con las cuatro piezas por objetivo (definición, criterio de decisión, ejemplo de negocio y trampa), diagramas con cajas pulsables, puntos clave y referencias; más `servicios.md` y `trampas.md`.
- **Bancos:** al menos 4 preguntas de examen y 4 de repaso por objetivo (unas 350 de cada).
- **Simulacro rotatorio** con el formato oficial: 65 preguntas en 90 minutos, solo opción múltiple y respuesta múltiple, repartidas por los pesos 24/30/34/12.
- **Laboratorios solo documentados** (el alumno replica y valida los pasos), con coste, alerta de presupuesto y limpieza.
- **Glosario** del curso con cada servicio de `servicios.md` y cada concepto clave.
- **Por etapas**, una rama y un commit por etapa (push y PR cuando lo pida el responsable).

## Capabilities

### New Capabilities
- `curso-clf-c02`: el curso de preparación de CLF-C02, sus fuentes, módulos, bancos, simulacro y laboratorios.

## Impact

- `cursos/clf-c02/` (manifiesto, reglas, fuentes, módulos, bancos, glosario) y la tabla de cursos del `README.md`.
- `fuentes_oficiales`: `docs.aws.amazon.com` y `aws.amazon.com`.
- Sin cambios en la consola ni en los scripts: el curso usa el mismo formato que AIF-C01.
