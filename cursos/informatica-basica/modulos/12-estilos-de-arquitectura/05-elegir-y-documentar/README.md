# Elegir y documentar

## Objetivos de aprendizaje

- **5.1** Comparar los estilos según la situación.
- **5.2** Combinar estilos de estructura y de despliegue.
- **5.3** Documentar las decisiones con registros de decisión de arquitectura (ADR).

## Comparación

| Estilo | Encaja cuando | Cuidado con |
|---|---|---|
| Capas | Aplicaciones sencillas, CRUD, equipos pequeños | Negocio acoplado a la persistencia |
| Hexagonal, cebolla, limpia | Lógica de negocio rica que probar y proteger | Estructura excesiva en un CRUD |
| Monolito modular | Varios equipos o contextos, un despliegue manejable | Límites sin comprobar que se erosionan |
| Microservicios | Equipos independientes, escala muy distinta, despliegue autónomo | Red, consistencia eventual, operación |
| Dirigida por eventos | Reacciones desacopladas en el tiempo, integración entre contextos | Flujos difíciles de seguir, duplicados |

Preguntas que ayudan:

- ¿Cuánta **lógica de negocio** hay? Poca: capas. Mucha: hexagonal o limpia.
- ¿Cuántos **equipos**, y necesitan desplegar por separado? Uno: monolito. Varios coordinados: monolito modular. Varios autónomos con motivos: microservicios.
- ¿Qué **atributos de calidad** importan más? Mantenibilidad, escala, disponibilidad, rapidez de entrega.
- ¿Qué sabe operar el equipo **hoy**?

## Combinar

Los estilos de estructura y de despliegue se combinan (lección 1). Una combinación frecuente y sensata:

- Un **monolito modular** con módulos por contexto delimitado.
- Dentro de los módulos con lógica rica, **hexagonal**; los módulos sencillos, en **capas**.
- **Eventos** entre módulos para las reacciones que no necesitan respuesta inmediata.
- Y, si un módulo lo justifica, extraerlo como **servicio**: sus límites, su API y sus eventos ya existen.

No hace falta usar el mismo estilo en todas partes.

## Registros de decisión de arquitectura

Dentro de dos años nadie recordará **por qué** se eligió un monolito modular o Kafka. Un **ADR** (*Architecture Decision Record*), propuesto por Michael Nygard en 2011, es un documento breve por decisión, guardado en el repositorio junto al código (`docs/adr/0007-monolito-modular.md`), con estas partes:

```markdown
# 7. Monolito modular con Spring Modulith

## Estado
Aceptada (2026-11-19)

## Contexto
Tres equipos, cuatro contextos (pedidos, inventario, pagos, envíos), un solo
entorno de producción y poca experiencia operando sistemas distribuidos.

## Decisión
Un único despliegue con un módulo por contexto, verificado con Spring Modulith
en la CI. Eventos entre módulos para envíos y facturación.

## Consecuencias
Un despliegue y transacciones locales. Escala conjunta. Si pagos necesita
escalar aparte, se podrá extraer: sus límites y eventos ya existen.
```

- Se escribe **cuando se decide**, con el contexto de ese momento.
- No se borra: si cambia la decisión, se escribe otro ADR que la **sustituye**, y el anterior queda con ese estado.
- Explica también lo **descartado** y por qué.

Una decisión documentada y una regla comprobada en la CI (funciones de aptitud) son la diferencia entre una arquitectura que se mantiene y una que solo existe en un diagrama.

## Puntos clave

- Elige por la lógica de negocio, los equipos, los atributos de calidad y lo que se sabe operar.
- Combina estilos: monolito modular, hexagonal donde hay lógica, eventos entre módulos.
- No hace falta el mismo estilo en todos los módulos.
- Documenta cada decisión en un ADR con contexto, decisión, estado y consecuencias, junto al código.
- Las decisiones documentadas y comprobadas en la CI son las que perduran.

## Referencias

- Michael Nygard, [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions).
- [Architectural Decision Records](https://adr.github.io/).
- Thoughtworks, [Architectural fitness function](https://www.thoughtworks.com/radar/techniques/architectural-fitness-function).
- Martin Fowler, [Software Architecture Guide](https://martinfowler.com/architecture/).
