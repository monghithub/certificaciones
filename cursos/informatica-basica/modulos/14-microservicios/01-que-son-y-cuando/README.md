# Qué son y cuándo compensan

## Objetivos de aprendizaje

- **1.1** Definir la arquitectura de microservicios.
- **1.2** Valorar sus ventajas y sus costes.
- **1.3** Decidir entre monolito modular y microservicios.

## Definición

Según el artículo de James Lewis y Martin Fowler, el estilo de microservicios desarrolla **una aplicación como un conjunto de servicios pequeños**, cada uno:

- en **su propio proceso**, comunicándose por mecanismos ligeros (a menudo HTTP);
- organizado alrededor de una **capacidad de negocio**;
- **desplegable de forma independiente**, con despliegue automatizado;
- con una gestión centralizada mínima, así que puede usar su propio lenguaje y su propio almacenamiento.

La palabra clave es **independiente**: un equipo cambia, prueba y despliega su servicio sin coordinarse con los demás.

## Ventajas y costes

| Ventaja | A cambio de |
|---|---|
| Despliegue independiente por equipo | Contratos entre servicios que no se pueden romper |
| Escalar cada servicio según su carga | Red: latencia, fallos parciales, *timeouts* (lección 3) |
| Aislar fallos | Consistencia eventual entre servicios (lección 4) |
| Libertad tecnológica por servicio | Operación: despliegues, observabilidad, seguridad entre servicios |

Fowler llama **prima de los microservicios** a ese coste extra, que solo compensa con sistemas y organizaciones lo bastante grandes. Antes de plantearlos, enumera unos **requisitos previos**: poder crear entornos en horas, monitorización básica y despliegue rápido y automatizado.

## Monolito primero

La recomendación de Fowler, **monolito primero**: casi todos los casos de éxito con microservicios empezaron como un monolito que creció y se partió; y empezar con microservicios suele acabar mal, porque los límites correctos aún no se conocen.

Un buen punto de partida es el **monolito modular**: un solo despliegue, con módulos por contexto delimitado (tema de DDD) y límites comprobados (tema de estilos de arquitectura). Cuando un módulo tiene un motivo concreto para separarse (escala distinta, equipo independiente, ritmo de despliegue), se extrae.

Lo peor de ambos mundos es el **monolito distribuido**: servicios tan acoplados que hay que desplegarlos juntos. Tiene la complejidad de la red sin la independencia.

## Puntos clave

- Microservicios: servicios pequeños, por capacidad de negocio, desplegables de forma independiente.
- La independencia se paga con red, consistencia eventual y operación: la prima de los microservicios.
- Requisitos previos: entornos rápidos, monitorización y despliegue automatizado.
- Monolito primero, mejor modular; extrae servicios con motivos concretos.
- Evita el monolito distribuido: si hay que desplegar todo junto, no son microservicios.

## Referencias

- James Lewis y Martin Fowler, [Microservices](https://martinfowler.com/articles/microservices.html).
- Martin Fowler, [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html).
- Martin Fowler, [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html).
- Martin Fowler, [Microservice Prerequisites](https://martinfowler.com/bliki/MicroservicePrerequisites.html).
