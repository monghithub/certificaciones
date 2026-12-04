# Simulacro del examen

Este módulo es un **examen de prueba completo** con el formato del CLF-C02: 65 preguntas para hacer en 90 minutos, repartidas según los pesos oficiales de los cuatro dominios. Las preguntas salen de un **banco rotatorio de 126**: cada intento extrae 65, así que dos intentos seguidos no son iguales. Todas son de elaboración propia e **inéditas**: usan escenarios y decisiones distintos de los de los bancos de los módulos, aunque algunas tratan el mismo concepto desde otro planteamiento. El validador del repositorio comprueba que no se repite ningún enunciado y avisa de las preguntas muy parecidas a las de los bancos. Hazlo cuando hayas terminado los módulos 01 a 04.

## Qué se sabe del examen real

| Dato | Valor | Fuente |
|---|---|---|
| Duración | 90 minutos | [Página de la certificación](https://aws.amazon.com/certification/certified-cloud-practitioner/) |
| Preguntas | 65: 50 puntúan y 15 no puntúan (no se sabe cuáles) | [Guía del examen](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) |
| Tipos de pregunta | Opción múltiple (una correcta de cuatro) y respuesta múltiple (dos o más correctas de cinco o más) | Ídem |
| Puntuación | Escala de 100 a 1 000; se aprueba con 700. Modelo compensatorio: no hace falta aprobar cada dominio | Ídem |
| Precio | 100 USD | [Página de la certificación](https://aws.amazon.com/certification/certified-cloud-practitioner/) |

Las preguntas sin responder cuentan como incorrectas y no hay penalización por fallar. La consulta es del 4 de diciembre de 2026.

## Cómo hacerlo

1. En la consola, entra en **Tests** y elige **Empezar simulacro**. El cronómetro marca 90 minutos: algo menos de minuto y medio por pregunta.
2. Responde todas las preguntas: **no dejes ninguna en blanco**.
3. Lee cada enunciado buscando la **restricción que decide** («con el MENOR esfuerzo», «sin pasar por internet», «sin compromiso», «solo con el plan Basic»): suele ser lo que descarta las opciones plausibles.
4. En las de **respuesta múltiple**, el enunciado dice cuántas opciones elegir y hay que acertarlas **todas**.
5. Al terminar, revisa la explicación de cada pregunta, también de las que aciertes.

Sin la consola, puedes hacerlo en la terminal: `python scripts/quiz.py --curso clf-c02 --simulacro` (con `--semilla N` para repetir la misma extracción). No reproduce las condiciones del examen: no tiene cronómetro y corrige cada pregunta al responderla.

## Qué contiene

Cada intento tiene siempre el mismo reparto, el del examen: por dominio según los pesos oficiales y por tipo según `examen.distribucion` de `curso.yaml` (80 % de opción múltiple y 20 % de respuesta múltiple).

| Dominio | Peso oficial | Por intento (opción múltiple + respuesta múltiple) | En el banco | Módulo para repasar |
|---|---|---|---|---|
| D1. Conceptos de la nube | 24 % | 16 (13 + 3) | 29 (22 + 7) | [01](../01-conceptos-nube/README.md) |
| D2. Seguridad y cumplimiento | 30 % | 19 (15 + 4) | 32 (27 + 5) | [02](../02-seguridad-cumplimiento/README.md) |
| D3. Tecnología y servicios de la nube | 34 % | 22 (18 + 4) | 44 (36 + 8) | [03](../03-tecnologia-servicios/README.md) |
| D4. Facturación, precios y soporte | 12 % | 8 (6 + 2) | 21 (16 + 5) | [04](../04-facturacion-soporte/README.md) |
| **Total** | 100 % | **65 (52 + 13)** | **126 (101 + 25)** | |

- **Tipos de pregunta:** opción múltiple y respuesta múltiple, los dos que enumera la guía del examen. La ordenación y el emparejamiento se practican en los bancos de los módulos.
- **Cobertura:** el banco cubre las 19 tareas y los **88 objetivos oficiales**, cada uno con al menos una pregunta. Dentro de cada dominio, un intento no repite objetivo salvo cuando no hay más remedio: el Dominio 1 tiene 12 objetivos para 16 preguntas, así que repite 4.
- **Rotación:** la consola prefiere las preguntas que no salieron en tu intento anterior; el resto se elige al azar y el orden también es aleatorio. El banco tiene 61 preguntas más que un intento.
- **Dificultad del banco:** 94 media y 32 alta.

## Cómo interpretar el resultado

- **El porcentaje es orientativo.** El examen real puntúa en una escala de 100 a 1 000 y 15 de sus preguntas no cuentan. Un porcentaje alto en el simulacro no asegura el aprobado; uno bajo indica que hace falta repasar.
- **Analiza los fallos por dominio** en **Mis estadísticas** y vuelve al módulo con peor resultado, a sus **trampas** y a su banco de preguntas.
- **Busca el patrón de tus errores.** Si confundes servicios vecinos (CloudTrail frente a Config, Budgets frente a Cost Explorer, Site-to-Site VPN frente a Direct Connect, Athena frente a Redshift), repasa las tablas «escenario → servicio» de la teoría. Si fallas por no ver la restricción, subráyala antes de mirar las opciones.
- **Repite el simulacro** solo después de repasar: si lo repites enseguida medirás tu memoria más que tu preparación.

## Antes de reservar el examen

Como control final, haz el *AWS Certification Official Practice Question Set* y el *Official Pretest* que AWS recomienda en la [página de la certificación](https://aws.amazon.com/certification/certified-cloud-practitioner/). Las preguntas de este curso son propias y no reproducen las oficiales.

## Referencias

- Guía oficial del examen CLF-C02: <https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html>
- Página de la certificación: <https://aws.amazon.com/certification/certified-cloud-practitioner/>
