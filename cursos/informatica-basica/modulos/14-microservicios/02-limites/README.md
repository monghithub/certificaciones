# Límites

## Objetivos de aprendizaje

- **2.1** Trazar los límites de los servicios por capacidades de negocio.
- **2.2** Reconocer los síntomas de unos límites equivocados.
- **2.3** Alinear servicios y equipos.

## Por capacidades, no por capas

La forma más habitual de equivocarse es partir por **capas técnicas**: un servicio de «base de datos», otro de «lógica» y otro de «API». Cualquier funcionalidad atraviesa los tres, y cualquier cambio obliga a tocarlos y desplegarlos juntos.

Los límites buenos siguen **capacidades de negocio**, que suelen coincidir con los **contextos delimitados** de DDD: Catálogo, Pedidos, Pagos, Envíos. Cada uno contiene sus datos, sus reglas y su API, de punta a punta.

Ni demasiado grandes ni demasiado pequeños: un servicio por entidad (`servicio-cliente`, `servicio-direccion`) multiplica las llamadas y el acoplamiento. El tamaño adecuado es el que un equipo puede **entender y evolucionar** por sí solo.

## Síntomas de límites equivocados

- Casi todos los cambios tocan **varios servicios** a la vez.
- Una petición del usuario provoca **cadenas largas** de llamadas síncronas (A → B → C → D).
- Dos servicios **leen o escriben las mismas tablas**.
- Hay que **desplegar juntos** varios servicios (monolito distribuido).
- Un servicio necesita conocer el modelo interno de otro para funcionar.

Cuando aparecen, lo que se mezcla en un servicio o se reparte entre varios suele ser un único contexto. Corregirlo es caro: por eso conviene descubrir los límites dentro de un monolito modular.

## Servicios y equipos

La **ley de Conway**: las organizaciones diseñan sistemas que copian su estructura de comunicación. Fowler la explica con un ejemplo: si un solo equipo escribe un compilador, saldrá de una pasada; si el equipo se divide en dos, de dos pasadas. Aplicado a los microservicios:

- Un servicio debe tener **un equipo dueño** que lo desarrolla y lo opera.
- Si un servicio lo cambian a la vez tres equipos, hay un problema de límites o de organización.
- La «maniobra inversa de Conway» consiste en organizar los equipos según la arquitectura que se quiere obtener.

## Puntos clave

- Límites por capacidades de negocio (contextos delimitados), no por capas técnicas.
- Ni un servicio por entidad ni uno enorme: el que un equipo puede entender y evolucionar solo.
- Síntomas de malos límites: cambios en varios servicios, cadenas largas de llamadas, tablas compartidas y despliegues conjuntos.
- Ley de Conway: alinea servicios y equipos; cada servicio con un equipo dueño.

## Referencias

- James Lewis y Martin Fowler, [Microservices](https://martinfowler.com/articles/microservices.html).
- Martin Fowler, [Conway's Law](https://martinfowler.com/bliki/ConwaysLaw.html).
- Microsoft, [Using domain analysis to model microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis).
