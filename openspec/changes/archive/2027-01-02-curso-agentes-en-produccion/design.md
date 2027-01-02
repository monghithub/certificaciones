## Context

Curso técnico sin certificación detrás. Reutiliza la estructura de `orientacion-a-objetos`: bloques como dominios, temario propio en `fuentes/`, lecciones por módulo y prácticas cuya salida se comprueba.

## Decisiones

- **Bloques y pesos:** Diseño (20 %), Evaluación (25 %), Operación (25 %), Control (20 %) y Proyecto final (10 %). Pesan más los dos bloques que no cubre ningún otro curso.
- **Solo Python:** es el lenguaje de IA del repositorio. Las prácticas usan la biblioteca estándar, para que el mecanismo quede a la vista y no dependan de un *framework* que cambia.
- **Modelo simulado y modelo real:** el simulado hace repetibles las prácticas y permite comprobar su salida. Algunas traen `real.py`, con Ollama, cuya salida varía y se muestra como ejemplo de una ejecución.
- **Sin repetir Informática Básica:** los módulos 32, 35, 36, 37 y 40 de ese curso se enlazan y no se vuelven a explicar.
- **Precios:** no se citan tarifas reales, que caducan; los cálculos usan precios ficticios y lo dicen.
- **Sin simulacro:** no hay examen oficial.
- **Autoría y revisión:** lo redactan agentes de IA y lo revisan otros agentes que no lo han escrito. El journal lo registra así; no equivale a una revisión humana.

## Riesgos

- El campo cambia deprisa: cada lección cita fuentes con fecha de consulta y avisa de lo que está en desarrollo.
- Un modelo simulado puede dar una idea demasiado limpia de un LLM. Lo compensan las variantes con Ollama y los avisos en las lecciones.
