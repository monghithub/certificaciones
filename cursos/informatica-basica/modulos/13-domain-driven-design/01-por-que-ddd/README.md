# Por qué DDD

## Objetivos de aprendizaje

- **1.1** Explicar el problema que aborda DDD y cuándo compensa.
- **1.2** Construir un lenguaje ubicuo con los expertos del negocio.
- **1.3** Distinguir el dominio central de los subdominios de soporte y genéricos.
- **1.4** Diferenciar el diseño estratégico del táctico.

## El problema

En muchos sistemas, la dificultad no está en la tecnología sino en el **negocio**: reglas de precios con excepciones, plazos legales, estados que dependen unos de otros. Cuando el código no refleja esas reglas con claridad, cada cambio es arriesgado y cada conversación con negocio necesita traducción.

**Domain-Driven Design** (DDD), propuesto por Eric Evans en su libro de 2004, pone el **modelo del dominio** en el centro: un modelo construido **con** los expertos del negocio, que vive en el código y evoluciona con lo que se aprende.

DDD **no compensa** en todo: un CRUD de datos maestros, una integración simple o un prototipo no lo necesitan. Encaja cuando el dominio es **complejo** y es lo que diferencia al producto.

## Lenguaje ubicuo

El **lenguaje ubicuo** es el vocabulario común, preciso, que usan **igual** los expertos y los desarrolladores: en las conversaciones, en los documentos y en el código.

| Sin lenguaje ubicuo | Con lenguaje ubicuo |
|---|---|
| `procesarRegistro(datos)`, `estado = 3` | `pedido.confirmar()`, `Estado.CONFIRMADO` |
| «El flag de bloqueo del maestro de terceros» | «El cliente está suspendido» |

Si negocio dice «confirmar un pedido» y el código dice `updateStatus`, alguien traduce, y en la traducción se pierden reglas. Cuando una palabra resulta ambigua en una conversación, se **precisa** y se refleja en el código.

## Subdominios

No todo el negocio merece el mismo esfuerzo:

| Subdominio | Qué es | Cómo tratarlo |
|---|---|---|
| **Central** (*core*) | Lo que diferencia a la empresa: el motor de precios de una aerolínea | El mejor equipo y el modelado más cuidadoso |
| **De soporte** | Necesario y propio, pero no diferencia: la gestión de devoluciones | Diseño correcto y sencillo |
| **Genérico** | Igual en todas las empresas: autenticación, facturación electrónica | Comprar o usar algo existente (Keycloak, un servicio de pagos) |

Aplicar DDD táctico en profundidad al subdominio genérico es desperdicio; no aplicarlo al central es perder la ventaja.

## Estratégico y táctico

- **Diseño estratégico**: cómo se reparte el sistema en **contextos delimitados** y cómo se relacionan (lecciones 2 y 5). Es lo que más impacto tiene.
- **Diseño táctico**: los bloques para modelar **dentro** de un contexto: entidades, objetos valor (tema de hexagonal), agregados, eventos de dominio, repositorios y servicios (lecciones 3 y 4).

Empezar por el táctico (poner *Aggregate* y *Repository* en los nombres) sin el estratégico es el error más común.

## Puntos clave

- DDD centra el diseño en un modelo del dominio construido con los expertos; compensa en dominios complejos.
- El lenguaje ubicuo es el mismo en las conversaciones y en el código.
- Dominio central, de soporte y genérico: el esfuerzo se concentra en el central.
- Diseño estratégico (contextos) antes que táctico (agregados, eventos).

## Referencias

- Eric Evans, [DDD Reference](https://www.domainlanguage.com/ddd/reference/).
- Martin Fowler, [Domain Driven Design](https://martinfowler.com/bliki/DomainDrivenDesign.html).
- Martin Fowler, [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html).
