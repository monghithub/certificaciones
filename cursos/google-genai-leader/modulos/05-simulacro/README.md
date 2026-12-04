# Simulacro del examen

Este módulo es un **examen de prueba completo** de Generative AI Leader: 55 preguntas de opción múltiple para hacer en 90 minutos, repartidas según los pesos oficiales de los cuatro dominios. Las preguntas salen de un **banco rotatorio de 89**: cada intento extrae 55, así que dos intentos seguidos no son iguales. Todas son de elaboración propia e **inéditas**: usan escenarios distintos de los bancos de los módulos, aunque algunas tratan el mismo concepto desde otro planteamiento. Hazlo cuando hayas terminado los módulos 01 a 04.

## Qué se sabe del examen real

| Dato | Valor | Fuente |
|---|---|---|
| Duración | 90 minutos | [Página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader) |
| Número de preguntas | Entre 50 y 60 | Ídem |
| Tipo de pregunta | Opción múltiple | Ídem |
| Resultado | Aprobado o no aprobado; Google no publica la nota de corte | [Preguntas frecuentes de las certificaciones](https://support.google.com/cloud-certification/answer/9438208) |

Por eso este simulacro usa **55 preguntas** (el punto medio de la horquilla) y solo preguntas de opción múltiple con una respuesta correcta. Los bancos de los módulos usan además respuesta múltiple, ordenación y emparejamiento como práctica. La consulta es del 4 de diciembre de 2026.

## Cómo hacerlo

1. En la consola, entra en **Tests** y elige **Empezar simulacro**. El cronómetro marca 90 minutos: algo más de minuto y medio por pregunta.
2. Responde todas las preguntas: no dejes ninguna en blanco.
3. Lee cada enunciado buscando la **restricción que decide** («sin equipo técnico», «sin conexión», «sin pagar», «con datos de clientes»): suele ser lo que descarta las opciones plausibles.
4. Al terminar, revisa la explicación de cada pregunta, también de las que aciertes.

Sin la consola: `python scripts/quiz.py --curso google-genai-leader --simulacro` (con `--semilla N` para repetir la misma extracción). No tiene cronómetro y corrige cada pregunta al responderla.

## Qué contiene

| Dominio | Peso oficial | Por intento | En el banco | Módulo para repasar |
|---|---|---|---|---|
| D1. Fundamentos de la IA generativa | 30 % | 17 | 26 | [01](../01-fundamentos/README.md) |
| D2. Oferta de IA generativa de Google Cloud | 35 % | 19 | 33 | [02](../02-oferta-google-cloud/README.md) |
| D3. Técnicas para mejorar los resultados | 20 % | 11 | 17 | [03](../03-mejorar-resultados/README.md) |
| D4. Estrategia de negocio | 15 % | 8 | 13 | [04](../04-estrategia-negocio/README.md) |
| **Total** | 100 % | **55** | **89** | |

- **Cobertura:** el banco cubre los **61 objetivos oficiales**, cada uno con al menos una pregunta.
- **Rotación:** la consola prefiere las preguntas que no salieron en tu intento anterior; el resto se elige al azar.
- **Dificultad del banco:** 65 media y 24 alta.

## Cómo interpretar el resultado

- **El porcentaje es orientativo.** Google no publica la nota de corte, así que no hay una cifra de aprobado con la que comparar. Un resultado bajo indica que hace falta repasar.
- **Analiza los fallos por dominio** en **Mis estadísticas** y vuelve al módulo con peor resultado, a sus **trampas** y a su banco de preguntas.
- **Busca el patrón de tus errores.** Si confundes productos vecinos (Gemini Enterprise frente a Agent Search, Agent Assist frente a Conversational Agents, RAG ya montado frente a RAG Engine), repasa las tablas «escenario → producto» de la teoría.
- **Repite el simulacro** solo después de repasar: con 89 preguntas para intentos de 55, si lo repites enseguida medirás tu memoria más que tu preparación.

## Antes de reservar el examen

Haz las preguntas de ejemplo oficiales de la [página de la certificación](https://cloud.google.com/learn/certification/generative-ai-leader). Google avisa de que el resultado en ellas no predice el del examen. Las preguntas de este curso son propias y no reproducen las oficiales.

## Referencias

- Guía del examen: <https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf>
- Guía de estudio: <https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf>
- Página de la certificación: <https://cloud.google.com/learn/certification/generative-ai-leader>
