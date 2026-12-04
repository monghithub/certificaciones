# Simulacro del examen

Este módulo es un **examen de prueba completo** de AI-901: 50 preguntas para hacer en 45 minutos, repartidas según los pesos oficiales de los dos dominios. Las preguntas salen de un **banco rotatorio de 85**: cada intento extrae 50, así que dos intentos seguidos no son iguales. Todas son de elaboración propia e **inéditas**: usan escenarios distintos de los bancos de los módulos, aunque algunas tratan el mismo concepto desde otro planteamiento. Hazlo cuando hayas terminado los módulos 01 y 02.

## Qué se sabe del examen real

| Dato | Valor | Fuente |
|---|---|---|
| Duración | 45 minutos de examen (65 de asiento) | [Duración y experiencia del examen](https://learn.microsoft.com/en-us/credentials/support/exam-duration-exam-experience) |
| Número de preguntas | **No se publica**; Microsoft indica que la mayoría de sus exámenes tienen entre 40 y 60 | Ídem |
| Tipos de pregunta | **No se anuncian**; los ejemplos de Microsoft incluyen opción múltiple, construir una lista y arrastrar y soltar | Ídem |
| Aprobado | 700 | [Guía de estudio](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901) |

Por eso este simulacro usa **50 preguntas** (el punto medio de la horquilla) y los cuatro tipos de pregunta de la consola: opción múltiple, respuesta múltiple, ordenación (equivale a «construir una lista») y emparejamiento (equivale a «arrastrar y soltar»). La consulta es del 4 de diciembre de 2026.

## Cómo hacerlo

1. En la consola, entra en **Tests** y elige **Empezar simulacro**. El cronómetro marca 45 minutos: menos de un minuto por pregunta.
2. Responde todas las preguntas: no dejes ninguna en blanco.
3. Lee cada enunciado buscando la **restricción que decide** («con el MENOR esfuerzo», «sin que los datos salgan de la UE», «en un proyecto nuevo»): suele ser lo que descarta las opciones plausibles.
4. En las de respuesta múltiple, el enunciado dice cuántas opciones son correctas y hay que acertarlas **todas**.
5. Al terminar, revisa la explicación de cada pregunta, también de las que aciertes.

Sin la consola: `python scripts/quiz.py --curso azure-ai-901 --simulacro` (con `--semilla N` para repetir la misma extracción). No tiene cronómetro y corrige cada pregunta al responderla.

## Qué contiene

| Dominio | Peso oficial | Por intento | En el banco | Módulo para repasar |
|---|---|---|---|---|
| D1. Conceptos y capacidades de la IA | 40–45 % | 21 (15 de opción múltiple, 3 de respuesta múltiple, 1 de ordenación y 2 de emparejamiento) | 37 | [01](../01-conceptos-y-capacidades/README.md) |
| D2. Soluciones de IA con Microsoft Foundry | 55–60 % | 29 (20, 5, 1 y 3) | 48 | [02](../02-soluciones-con-foundry/README.md) |
| **Total** | 100 % | **50** | **85** | |

- **Cobertura:** el banco cubre los **29 objetivos oficiales**, cada uno con al menos una pregunta.
- **Rotación:** la consola prefiere las preguntas que no salieron en tu intento anterior; el resto se elige al azar.
- **Dificultad del banco:** 59 media y 26 alta.

## Cómo interpretar el resultado

- **El porcentaje es orientativo.** El examen real puntúa en su propia escala y se aprueba con 700; un buen resultado aquí no garantiza el aprobado, pero uno bajo indica que hace falta repasar.
- **Analiza los fallos por dominio** en **Mis estadísticas** y vuelve al módulo con peor resultado, a sus **trampas** y a su banco de preguntas.
- **Busca el patrón de tus errores.** Si confundes opciones vecinas (Voice Live frente a la API Realtime, Content Understanding frente a un modelo con visión, Data Zone frente a Global), repasa las tablas «escenario → opción» de la teoría.
- **Repite el simulacro** solo después de repasar: con 85 preguntas para intentos de 50, si lo repites enseguida medirás tu memoria más que tu preparación.

## Antes de reservar el examen

Haz la ***Practice Assessment*** oficial y gratuita de Microsoft y prueba la demostración del examen (*exam sandbox*); los enlaces están en la [guía de estudio](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901). Las preguntas de este curso son propias y no reproducen las oficiales.

## Referencias

- Guía de estudio de AI-901: <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901>
- Página de la certificación: <https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/>
