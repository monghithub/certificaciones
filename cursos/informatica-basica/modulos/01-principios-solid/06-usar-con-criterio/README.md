# Usar SOLID con criterio

## Objetivos de aprendizaje

- **6.1** Reconocer la sobreingeniería que provoca aplicar SOLID por adelantado.
- **6.2** Usar los principios como respuesta a problemas concretos (code smells).
- **6.3** Relacionar SOLID con la programación funcional y con la arquitectura.

## SOLID no es una lista de comprobación

Los principios describen **cómo** estructurar el código cuando aparece un problema de cambio; no dicen que haya que crear interfaces y fábricas para todo desde el primer día. Aplicados sin necesidad, producen el problema contrario:

| Exceso | Síntoma |
|---|---|
| Una interfaz por clase, con una sola implementación que no va a cambiar | Saltos de navegación constantes, sin beneficio |
| Puntos de extensión para variaciones que nunca llegan | Código «flexible» que nadie extiende |
| Clases diminutas por un SRP mal entendido | Un cambio pequeño toca diez ficheros |
| Jerarquías profundas para «reutilizar» | Liskov se rompe en cuanto llega un caso especial |

El contrapeso es **YAGNI** (*You Aren't Gonna Need It*): no añadir flexibilidad hasta que haga falta. Martin Fowler insiste en que YAGNI no significa descuidar el diseño, sino mantener el código **fácil de cambiar** para poder añadir la flexibilidad cuando llegue la necesidad real.

## Del síntoma al principio

Una forma práctica de aplicar SOLID es partir del *code smell*:

| Síntoma en el código | Principio que ayuda |
|---|---|
| Una clase cambia por peticiones de áreas distintas | Responsabilidad única |
| El mismo `switch` sobre un tipo aparece en varios sitios | Abierto/cerrado |
| `instanceof` en los clientes o métodos que lanzan «no soportado» | Sustitución de Liskov |
| Implementaciones con métodos vacíos | Segregación de interfaces |
| No se pueden probar las reglas sin base de datos o red | Inversión de dependencias |

## ¿Sigue vigente?

Martin defendió en 2020 (*Solid Relevance*) que los principios siguen siendo útiles aunque hayan cambiado los lenguajes y las modas, porque tratan de **cómo gestionar las dependencias**, no de una tecnología. En lenguajes con funciones de primera clase se aplican igual con otras herramientas:

- Abierto/cerrado y la inversión de dependencias, con funciones pasadas como parámetro (una lambda `Descuento`).
- Segregación de interfaces, con tipos de función pequeños o protocolos.

A escala de sistema, las mismas ideas reaparecen: la inversión de dependencias es la base de la arquitectura hexagonal, y la responsabilidad única ayuda a trazar los límites entre módulos y servicios.

## Puntos clave

- SOLID responde a problemas de cambio; aplicarlo por adelantado lleva a la sobreingeniería.
- YAGNI equilibra: flexibilidad cuando haga falta, con código fácil de cambiar mientras tanto.
- Partir del *code smell* indica qué principio aplicar.
- Los principios tratan de dependencias y siguen vigentes en lenguajes con funciones de primera clase.
- A escala de arquitectura, la inversión de dependencias sostiene la arquitectura hexagonal.

## Referencias

- Martin Fowler, [Yagni](https://martinfowler.com/bliki/Yagni.html).
- Martin Fowler, [Code Smell](https://martinfowler.com/bliki/CodeSmell.html).
- Robert C. Martin, [Solid Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html) (2020).
